"""Programmrechnung und reine Gewichtswechsel bei unveränderten Konten."""
from collections import defaultdict
from dataclasses import replace
from math import fsum

from ..bestand import lesen
from ..bezug.vergleich import gruppenlauf, index
from ..regeln import FELDER, fordere
from ..spitze.modell import antragsmodell, gemeinsam
from ..vergleich import ALLE, DEZILE, PARTEIEN, TYPEN, raenge, referenzzeilen
from .abgleich import ANKER, modell, verteilung
from .sicht import gewichte
from .steuer import NETTO, bestand

PROBEN = {
    "ohne_einmal": dict(gewinn=0.),
    "doppelt": dict(gewinn=2.),
    "halb_32d": dict(verkauf=.5),
    "alles_32d": dict(verkauf=1.),
    "neutral": dict(neutral=True),
    "feiner": dict(stufen=12),
    "getrennt": dict(getrennt=True),
    "jahr_2024": dict(faktor=1.),
    "ohne_p98": dict(anker=(90, 95)),
    "ohne_grenzen": dict(anker=()),
}


def konten(einzel):
    """Pro Bezugszustand gleiches Konto auch bei Teilung an einer Dezilgrenze."""
    k = defaultdict(dict)
    for r in einzel:
        i = r["id"], r["u_von"]
        v = (r["saldo"], r["nachbau"])
        fordere(k[i].setdefault(r["partei"], v) == v, "Konten abhängig vom Rang")
    return k


def gruppen(daten, k, andere=None):
    """Reine Gewichtsänderungen. Alle Familienränge vor der Reform neu bilden."""
    basis = list(referenzzeilen(daten, antragsmodell()))
    if andere is not None:
        basis = [replace(z, w=andere[z.h.id, z.unten]) for z in basis]
    summen = defaultdict(lambda: [0., 0., 0., 0.])
    for z in raenge(basis):
        for p, (saldo, nachbau) in k[z.h.id, z.unten].items():
            for g in ("Gesamt", z.h.fall.typ, z.dezil):
                s = summen[p, g]
                s[0] += z.w
                s[1] += z.w*saldo
                s[2] += z.w*z.netto/100
                s[3] += z.w*nachbau
    for p in PARTEIEN:
        for g in ALLE:
            w, x, y, b = summen[p, g]
            yield dict(partei=p, gruppe=g, saldo=x/w, netto=y/w, gewicht=w, nachbau=b/w)


def haushaltsrang(hh, k):
    """Alternativer D10-Rang im gemeinsamen Haushalt. Euro weiterhin je enthaltene Kerneinheit."""
    oben = gewichte(hh, oben=True)
    total = fsum(oben.values())
    return {p: fsum(w*k[i][p][0] for i, w in oben.items())/total for p in PARTEIEN}


def aenderung(neu, daten, k, hh, erhebung):
    q = antragsmodell()
    vorher = index(lesen("simulation/steuer/spitze/ergebnisse/vergleich.csv"))
    alt = index(gruppenlauf(gemeinsam(), q))
    fort = index(gruppenlauf(bestand(False, True), q))
    kinder = index(gruppen(bestand(), k))
    kontrolle = index(gruppen(daten, k, gewichte(hh)))
    sicht = index(gruppen(daten, k, gewichte(erhebung)))
    rang = haushaltsrang(hh, k)
    for r in neu:
        i = p, g = r["partei"], r["gruppe"]
        b, a, t = vorher[i], alt[i], sicht[i]
        for feld in ("gewicht", "netto", "saldo", "staat", *FELDER):
            fordere(abs(a[feld]-float(b[feld])) < 1e-6, "Dritter Lauf verändert "+str(i))
        for feld in ("gewicht", "netto", "saldo", "nachbau"):
            fordere(abs(kontrolle[i][feld]-r[feld]) < 1e-6, "Kontenübertragung "+str(i))
        ifo = r["ifo"]
        fordere(float(b["ifo"]) == ifo and float(b["netto_ifo"]) == r["netto_ifo"], "ifo verändert")
        x, y = a["saldo"], r["saldo"]
        s, u = fort[i]["saldo"], kinder[i]["saldo"]
        delta = {f: r[f]-a[f] for f in FELDER}
        fordere(abs(fsum(delta.values())-(y-x)) < 1e-6, "Teilsalden")
        yield dict(partei=p, gruppe=g, vorher=x, neu=y, ifo=ifo,
                   abstand_alt=x-ifo, abstand_neu=y-ifo, naeher=abs(x-ifo)-abs(y-ifo),
                   aenderung=y-x, fortschreibung=s-x, kinder=u-s, anker=y-u,
                   netto_alt=a["netto"], netto_neu=r["netto"], netto_ifo=r["netto_ifo"],
                   nachbau_alt=float(b["nachbau"]), nachbau_neu=r["nachbau"],
                   auslegung=r["auslegung"], rest=r["rest_nachbau"],
                   erhebung=t["saldo"], abstand_erhebung=t["saldo"]-ifo, netto_erhebung=t["netto"],
                   haushaltsrang=rang[p] if g == "D10" else "", **delta)


def bilanz(wechsel):
    for name, auswahl in (("Gesamt", ("Gesamt",)), ("D10", ("D10",)), ("Zehntel", DEZILE),
                          ("Typen", TYPEN), ("Alle", ALLE), ("Ohne Linke", ("Gesamt",))):
        sub = [r for r in wechsel if r["gruppe"] in auswahl
               and not (name == "Ohne Linke" and r["partei"] == "linke")]
        def mae(k):
            return fsum(abs(r[k]-r["ifo"]) for r in sub)/len(sub)
        yield dict(gruppe=name, anzahl=len(sub), naeher=sum(r["naeher"] > 1e-7 for r in sub),
                   vorher=mae("vorher"), neu=mae("neu"), aenderung=mae("neu")-mae("vorher"),
                   erhebung=mae("erhebung"), nachbau=mae("nachbau_neu"))


def varianten(daten, neu, k):
    referenz = index(neu)
    for name, kwargs in PROBEN.items():
        d, hh, _, abzug = modell(**kwargs)
        fordere(all(h == replace(z, w=h.w) for h, z in zip(daten, d)) and len(daten) == len(d),
                "Profilwechsel in Gewichtsvariante")
        pruefung = list(verteilung(hh, name, kwargs.get("anker", ANKER), kwargs.get("faktor", NETTO)))
        betrag = fsum(h.w*abzug[h.id] for h in d if h.spitze)/1000
        for r in gruppen(d, k):
            i = r["partei"], r["gruppe"]
            z = referenz[i]
            yield dict(variante=name, **r, ifo=z["ifo"], abstand=r["saldo"]-z["ifo"],
                       aenderung=r["saldo"]-z["saldo"], anteil_10=pruefung[0]["anteil_modell"],
                       anteil_1=pruefung[-1]["anteil_modell"], p99=pruefung[-1]["grenze_modell"],
                       einmalig_mrd=betrag)
