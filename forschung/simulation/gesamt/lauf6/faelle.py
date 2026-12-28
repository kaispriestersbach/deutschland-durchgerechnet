"""Lauf 6 auf einen gemeinsamen Bestand für Umlagen und Gewinnerquoten bringen."""
from collections import defaultdict
from dataclasses import replace
from functools import lru_cache
from math import fsum

from ....programmauftrag.r2.tarife import vermoegen
from ...ausgaben.pruefen import ergaenzen
from ...bestand import tarifwerte
from ...finanzierung.faelle import VERMOEGEN
from ...finanzierung.rechnung import gruppen, nahe
from ...modell import summe
from ...nutzen.modell import merkmale
from ...steuer.bestand import GRENZE, lesen
from ...steuer.kopplung import haushalte
from ...steuer.regeln import Paket, fordere, rechnen
from ...steuer.spitze.abgabe import betrag
from ...steuer.spitze.modell import MASSE, PHF23, RASTER
from ...steuer.vergleich import ALLE, DEZILE, PARTEIEN, teilen
from ...steuer.versicherung.beitraege import PaketSV
from ...steuer.versicherung.modell import varianten
from ...steuer.versicherung.pruefen import basis, volle_raenge

# 2025, BMG, Gesamtausgaben je Versicherten in Euro. Quellen in Methode.md.
GKV = 4732.93
SPV = 73.82e9/74534773
ZUSATZ = ("Selbständige", "Kapitalerträge", "Privatversichert", "Mit Kindern")


def regeln(daten):
    haupt = [(p, v.paket) for p, v in varianten(daten) if v.art == "haupt"]
    fordere(len(haupt) == 7 and dict(haupt).keys() == PARTEIEN.keys(), "Hauptpakete")
    pakete = dict(haupt)
    gruen = pakete["gruene"]
    fordere(gruen.kapital_sv_frei == 100000 and not gruen.kapital_tarif, "Kapitalregel")
    pakete["angleichung"] = PaketSV(replace(gruen.modell, kapital_tarif=True), gruen.regel)
    return pakete


def schnitt(z, varianten):
    """Alle Wechsel des Leistungsbezugs treffen dieselbe Antragsneigung."""
    grenzen = {b for intervalle in varianten.values() for _, b, _, _ in intervalle}
    kanten = sorted({z.unten, z.oben, *(x for x in grenzen if z.unten < x < z.oben)})
    vorher = sum(z.konto)
    for a, b in zip(kanten, kanten[1:]):
        werte = {}
        for p, intervalle in varianten.items():
            konto = next(k for u, v, k, _ in intervalle if u <= a and b <= v)
            werte[p] = (sum(konto)-vorher)/100
        yield z.w*((b-a)/(z.oben-z.unten)), werte


@lru_cache(None)
def eigentum(rang):
    """Verteile die erwartete Abgabe aus dem Anschlusslauf auf ganze Zahlungen."""
    punkt = RASTER[rang]
    if punkt.gruppe < 5:
        return [(1., {})]
    phf = PHF23[punkt.gruppe]
    eigentuemer, betrieb = 40.683/MASSE, phf["Betriebsquote"]/100
    cent = round(punkt.netto*100)
    firma = round(cent*phf["Betriebswert"]/phf["Vermögen"])
    teile = [(1-eigentuemer, {})]
    for q, b in ((betrieb, firma), (1-betrieb, 0)):
        lasten = {p: -vermoegen(cent-b, b, p, tarifwerte())/100 for p in ("bsw", "linke")}
        teile.append((eigentuemer*q, lasten))
    for p in ("bsw", "linke"):
        nahe(-fsum(w*v.get(p, 0.) for w, v in teile), eigentuemer*betrag(p, punkt), p+" Eigentum")
    return teile if any(any(v.values()) for _, v in teile) else [(1., {})]


def gemeinsam(teil, q, pakete):
    nach_id = defaultdict(list)
    for z in volle_raenge(list(basis(teil, q))):
        nach_id[z.h.id].append(z)
    zeilen, extra = [], []
    netto = {p: [] for p in pakete}
    for h in teil:
        f = h.fall
        optionen = {p: list(teilen(h, m, rechnen(f, m), "standard", bezugsmodell=q))
                    for p, m in pakete.items()}
        gewicht = 0.
        fest = dict(skala=f.skala, kinder=len(f.alter), typ=f.typ,
                    band=VERMOEGEN[RASTER[h.rang].gruppe],
                    lohn_basis=sum(a.lohn for a in f.erw)/100,
                    anlage_basis=sum(a.kapital for a in f.erw)/100,
                    selbst=any(a.gewinn for a in f.erw),
                    privat=any(a.kv == "privat" for a in f.erw))
        for z in nach_id[h.id]:
            for w, saldo in schnitt(z, optionen):
                for anteil, lasten in eigentum(h.rang):
                    gewicht += w*anteil
                    zeilen.append(dict(id=h.id, mio=w*anteil, netto=z.netto/100, dezil=z.dezil))
                    extra.append(dict(**fest, bezug=any(z.konto[7:11]), d=z.dezil, lasten=lasten,
                                      est_basis=max(0., -sum(z.konto[:2])-z.konto[3])/100,
                                      frei=GRENZE*f.skala))
                    for p, v in saldo.items():
                        netto[p].append(v)
        fordere(abs(gewicht-h.w) < 1e-10, "Teilgewicht "+h.id)
    hh = haushalte(teil, zeilen)
    for h, e in zip(hh, extra):
        h.update(e)
    del extra, zeilen, nach_id
    hh = merkmale(ergaenzen(hh, teil), teil)
    ids = gruppen(hh)
    for name, feld in zip(ZUSATZ, ("selbst", "anlage_basis", "privat", "kinder")):
        ids[name] = [i for i, h in enumerate(hh) if h[feld]]
    nahe(fsum(h["w"] for h in hh), 49.108221, "Mio. Kernfamilien")
    for d in DEZILE:
        nahe(fsum(hh[i]["w"]*hh[i]["personen"] for i in ids[d]), 8.3513, "Personen "+d)
    return hh, ids, netto


def pruefe_steuer(hh, ids, netto):
    ziele = lesen("simulation/steuer/versicherung/ergebnisse/vergleich.csv")
    ziel = {(r["partei"], r["gruppe"]): r for r in ziele}
    fordere(len(ziel) == len(ziele) == 119, "Lauf 6")
    for p in PARTEIEN:
        for g in ALLE:
            z = ziel[p, g]
            ix = ids[g]
            masse = fsum(hh[i]["w"] for i in ix)
            nahe(masse, float(z["gewicht"]), "Masse "+g)
            def mittel(fn):
                return fsum(hh[i]["w"]*fn(i) for i in ix)/masse
            for k, wert in (("saldo", mittel(lambda i: netto[p][i])),
                            ("netto", mittel(lambda i: hh[i]["netto"])),
                            ("plus", mittel(lambda i: 100*(netto[p][i] > 0))),
                            ("minus", mittel(lambda i: 100*(netto[p][i] < 0)))):
                nahe(wert, float(z[k]), p+g+k)
    return {p: ziel[p, "Gesamt"] for p in PARTEIEN}


def versicherungen(teil, m):
    """Beiträge im Gegenkonto. Entfallene Prämien einschließlich Zuschüssen nur einmal."""
    vor = PaketSV(Paket())
    wechsel = m.partei in ("bsw", "linke") and m.regel.wechsel
    werk = m.partei in ("bsw", "linke") and m.regel.rente == "ziel"
    werte = defaultdict(list)
    for h in teil:
        f = h.fall
        k = len(f.alter)+f.volljaehrig
        for a in f.erw:
            alt, neu = vor.konto(a, k), m.konto(a, k)
            faktor = h.w/1e5
            werte["ag"].append(faktor*(neu.arbeit-alt.arbeit))
            werte["rv_eigen"].append(faktor*(neu.rv_selbst-alt.rv_selbst))
            if werk and a.rv == "werk":
                werte["werk"].append(faktor*alt.rv_selbst)
            if wechsel and a.kv == "privat":
                fordere(not neu.privat_eigen and not neu.privat_ag, "Doppelte Versicherung")
                werte["wechsel_mio"].append(h.w)
                werte["pkv_eigen"].append(faktor*alt.privat_eigen)
                werte["pkv_ag"].append(faktor*alt.privat_ag)
    konto = {k: fsum(werte[k]) for k in ("ag", "rv_eigen", "werk", "wechsel_mio",
                                         "pkv_eigen", "pkv_ag")}
    konto["rv_zugang"] = konto["rv_eigen"]+konto["werk"]
    konto["kosten"] = konto["wechsel_mio"]*(GKV+SPV)/1000
    return konto


def versicherungskonto(teil, hh, m, netto):
    k = versicherungen(teil, m)
    k["privat"] = k["pkv_eigen"]+k["pkv_ag"]+k["werk"]
    k["gegenkonto"] = k["ag"]-summe(hh, netto)
    k["steuer"] = k["gegenkonto"]+k["privat"]
    return k


def konten(teil, hh, pakete, netto, ziel):
    vorgabe = {r["partei"]: float(r["mrd"]) for r in
               lesen("simulation/steuer/spitze/ergebnisse/abgabe.csv") if r["variante"] == "mittel"}
    for p in PARTEIEN:
        k = versicherungskonto(teil, hh, pakete[p], netto[p])
        if ziel:
            for feld, ref in (("ag", "ag"), ("pkv_eigen", "privat_eigen"), ("pkv_ag", "privat_ag"),
                              ("gegenkonto", "gegenkonto"), ("rv_eigen", "rv_selbst")):
                vorzeichen = -1 if feld == "rv_eigen" else 1
                nahe(k[feld], vorzeichen*float(ziel[p][ref])*49.108221/1000, p+feld)
        last = [h["lasten"].get(p, 0.) for h in hh]
        nahe(-summe(hh, last), vorgabe.get(p, 0.), p+" Vermögen")
        yield p, k, last
