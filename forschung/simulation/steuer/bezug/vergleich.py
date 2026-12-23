"""Vergleich alter und neuer Ergebnisse auf derselben 2025er Bezugsbasis."""
from collections import defaultdict
from dataclasses import replace
from functools import partial
from math import fsum

from ..bestand import GRENZE, bestand, lesen
from ..regeln import HILFEN, PROGRAMM, Paket, fordere
from ..vergleich import (ALLE, PARTEIEN, lauf, raenge, referenzzeilen, summen)
from .antrag import VOLL, weiterleiten
from .familien import antragsmodell, population


def gruppenlauf(daten, modell):
    """Einen Satz von 119 Ergebnissen rechnen. Die Rangfolge gilt immer vor der Reform."""
    zeilen = list(raenge(list(referenzzeilen(daten, modell))))
    for p in PARTEIEN:
        werte = list(lauf(zeilen, Paket(p, PROGRAMM), bezugsmodell=modell))
        resultate = summen(zeilen, werte)
        for g in ALLE:
            yield dict(partei=p, gruppe=g, **resultate[g])


def index(tabelle):
    return {(r["partei"], r["gruppe"]): r for r in tabelle}


def veraenderung(neu, daten, modell):
    """Vier Eckpunkte. Mittel der beiden möglichen Reihenfolgen je Beitrag."""
    alt = index(lesen("simulation/steuer/ergebnisse/vergleich.csv"))
    ursprung = bestand()
    original = index(gruppenlauf(ursprung, None))
    nur_bezug = index(gruppenlauf(ursprung, modell))
    nur_bestand = index(gruppenlauf(daten, None))
    for r in neu:
        i = r["partei"], r["gruppe"]
        a, b = original[i], alt[i]
        for k in ("netto", "saldo", "staat", *HILFEN):
            fordere(abs(a[k]-float(b[k])) < 1e-6, "Erstlauf nicht reproduziert "+str((i, k)))
        fordere(float(b["ifo"]) == r["ifo"], "Vergleichswert geändert")
        p, g = i
        d, w = nur_bezug[i]["saldo"], nur_bestand[i]["saldo"]
        vor, nach = a["saldo"], r["saldo"]
        bezug = (d-vor+nach-w)/2
        bestandsteil = (w-vor+nach-d)/2
        fordere(abs(vor+bezug+bestandsteil-nach) < 1e-7, "Reihenfolgezerlegung")
        hilfen = {k: r[k]-a[k] for k in HILFEN}
        yield dict(partei=p, gruppe=g, vorher=vor, neu=nach, ifo=r["ifo"],
                   abstand_alt=vor-r["ifo"], abstand_neu=r["unterschied"],
                   aenderung=nach-vor, naeher=abs(vor-r["ifo"])-abs(r["unterschied"]),
                   nur_bezug=d, nur_bestand=w, bezug=bezug, bestand=bestandsteil,
                   **hilfen, uebrig=nach-vor-sum(hilfen.values()),
                   netto_alt=a["netto"], netto_neu=r["netto"], nachbau_alt=float(b["nachbau"]),
                   nachbau_neu=r["nachbau"], staat_alt=a["staat"]*a["gewicht"]/1000,
                   staat_neu=r["staat"]*r["gewicht"]/1000)


def arme_familien(einzel, daten):
    """Mittel je Familie unter der festen Schwelle vor Reform, plus Kinder und Anteile."""
    profile = {h.id: h for h in daten}
    for p in PARTEIEN:
        zellen = defaultdict(lambda: defaultdict(float))
        for r in einzel:
            if r["partei"] != p or r["typ"] in ("Single", "Paar"):
                continue
            f = profile[r["id"]].fall
            if round(r["netto"]*100) >= round(GRENZE*100*f.skala):
                continue
            for g in ("Alle", "Eineltern" if len(f.erw) == 1 else "Paare"):
                t = zellen[g]
                t["gewicht"] += r["mio"]
                t["kinder"] += r["mio"]*len(f.alter)
                for k in ("saldo", "plus", "minus", *HILFEN):
                    t[k] += r["mio"]*r[k]
        for g, t in zellen.items():
            yield dict(partei=p, gruppe=g, **{k: v if k in ("gewicht", "kinder") else v/t["gewicht"]
                                             for k, v in t.items()})


def varianten(daten, modell):
    """Zuerst ein Mechanismus bei festen Fällen, dann erneute Kalibrierung."""
    yield "weiterleitung", daten, partial(weiterleiten, modell)
    yield "voll", daten, VOLL
    for name, schalter in (("tiefe", dict(tiefe=True)), ("ohne_rand", dict(rand=False)),
                           ("ohne_streuung", dict(streuung=False))):
        q = antragsmodell(**schalter)
        yield name, population(q, **schalter), q
    for name, delta in (("weniger", -.10), ("mehr", .10)):
        q = replace(modell, verschiebung=delta)
        yield name+"_fest", daten, q
        yield name, population(q), q
    for name, anteil in (("getrennt", 0.), ("gemeinsam", 1.)):
        q = replace(modell, bindung=anteil)
        yield name, population(q), q


def sensitivitaet(daten, modell, neu):
    basis = index(neu)
    for name, faelle, q in varianten(daten, modell):
        effektiv = fsum(h.w for h in faelle)**2/fsum(h.w*h.w for h in faelle)
        maximum = max(h.w for h in faelle)
        for r in gruppenlauf(faelle, q):
            p, g = r["partei"], r["gruppe"]
            z = basis[p, g]
            yield dict(partei=p, gruppe=g, variante=name, saldo=r["saldo"], abstand=r["saldo"]-z["ifo"],
                       aenderung=r["saldo"]-z["saldo"], staat=r["gewicht"]*r["staat"]/1000,
                       effektiv=effektiv, max_mio=maximum)



def einfluss(einzel):
    """Jeweils einen ursprünglichen Fall samt Miet-, Einkommens- und Bezugsteilen entfernen."""
    gruppen = defaultdict(lambda: defaultdict(lambda: [0., 0.]))
    for r in einzel:
        # Nur die in streuen() hinzugefügten Varianten tragen ein Suffix a oder b.
        profil = r["id"].rstrip("ab")
        menge = gruppen[r["partei"], r["typ"]][profil]
        menge[0] += r["mio"]
        menge[1] += r["mio"]*r["saldo"]
    for (p, g), faelle in sorted(gruppen.items()):
        gewicht = fsum(w for w, v in faelle.values())
        summe = fsum(v for w, v in faelle.values())
        anteile = sorted((w/gewicht for w, v in faelle.values()), reverse=True)
        ohne = [(summe-v)/(gewicht-w) for w, v in faelle.values()]
        yield dict(partei=p, gruppe=g, ursprung=len(faelle), effektiv=1/fsum(a*a for a in anteile),
                   max_prozent=100*anteile[0], top5_prozent=100*fsum(anteile[:5]), saldo=summe/gewicht,
                   minimum=min(ohne), maximum=max(ohne))
