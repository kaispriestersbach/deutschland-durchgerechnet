"""Überleitung der 13 oberen Steuerklassen. Keine Reformen in der Gewichtung."""
from functools import lru_cache
from math import fsum

from ..bestand import FAMILIEN, KG, KINDER, lesen, referenz
from ..regeln import fordere
from ..spitze.modell import (einkommen, untere_ertraege, vorbereiten,
                             verbinden, zuweisen)
from ..spitze.steuerfall import (INDEX, STEUER, UNTEN, aufteilen, basis, kapital, klasse,
                                 mit_kapital)

# Eurostat, nasa_10_nf_tr, DE, S14, RECV, CP_MEUR. Bestände und Steuern
# sind keine VGR-Größen. Hier dienen nur Veränderungsraten als Näherung.
GEWINN = 372864/354040                         # B3G, 2025/2022
ERTRAG = (66890+364907)/(25352+356224)        # D41 + D42
REST = 2590077/2252679                        # B6N
NETTO = (2590077/83522129)/(2518518/83516593)  # B6N je Einwohner, 2025/2024
DATEN = {r["klasse"]: {k: int(v) for k, v in r.items() if k != "klasse"}
         for r in lesen("simulation/steuer/ueberleitung/einkuenfte.csv")}


def kinderanteile(r):
    """Grundtarif über § 24b, Splitting über Zahl und Volumen der Freibeträge."""
    x = DATEN[klasse(r)]
    if r["Faktor"] == 1:
        mit = x["entlastung_faelle"]/r["Fälle"]
        grund = [v for (n, k, _), v in FAMILIEN.items() if n == 1 and k > 0]
        zwei = mit*(1-FAMILIEN[1, 1, False]/fsum(grund))
        return 1-mit, mit-zwei, zwei
    mit = x["freibetrag_faelle"]/r["Fälle"]
    zwei = x["freibetrag_euro"]/8548/r["Fälle"]-mit
    fordere(0 < zwei < mit < 1, "Kinderfreibetrag außerhalb des Rasters")
    # Pro Anspruch derselbe Anteil Minderjähriger wie in der Kindergeldstatistik.
    p = KINDER/KG
    return (1-mit+(mit-zwei)*(1-p)+zwei*(1-p)**2,
            (mit-zwei)*p+2*zwei*p*(1-p), zwei*p*p)


def faktoren(r, einheitlich=False):
    x = DATEN[klasse(r)]
    l = r["Lohn"]
    g = x["land"]+x["gewerbe"]+x["frei"]
    k = x["tarifkapital"]
    rest = x["miete"]+x["sonstige"]
    fordere(l+g+k+rest == r["Summe"], "Einkunftsarten "+klasse(r))
    if einheitlich:
        return INDEX, l/r["Summe"]
    hoch = l*INDEX+g*GEWINN+k*ERTRAG+rest*REST
    return hoch/r["Summe"], l*INDEX/hoch


@lru_cache(None)
def roh(einheitlich=False, pauschal=False):
    """Gewichte der oberen Steuerfälle vorgeben. Darunter dieselbe Kapitalmasse wie zuvor."""
    grenzen = {}
    spitze = []
    for r in STEUER:
        n = r["Faktor"]
        faktor, lohn = faktoren(r, einheitlich)
        if r["Ab"] == UNTEN[n]:
            grenzen[n] = round(100*faktor*r["Ab"])
        kinder = (.95, .03, .02) if n == 1 else (.56, .20, .24)
        if not pauschal:
            kinder = kinderanteile(r)
        spitze.extend(aufteilen(r, faktor, False, lohn, kinder))
    unten = [h for h in vorbereiten(spitze, grenzen) if not h.spitze]
    z = fsum(h.w*kapital(h.fall)/1e5 for h in einkommen() if not h.spitze)
    teile = list(zuweisen(unten+spitze))
    frei = untere_ertraege([h for h in teile if not h.spitze], True)
    fest = mit_kapital([h for h in teile if h.spitze], INDEX if einheitlich else ERTRAG)
    return tuple(frei)+tuple(fest), z


@lru_cache(None)
def bestand(einheitlich=False, pauschal=False):
    return verbinden(*roh(einheitlich, pauschal))


def steuerklassen(daten, einheitlich=False):
    for r in STEUER:
        i = klasse(r)
        gruppe = [h for h in daten if h.spitze and h.zelle == i]
        faktor, lohn = faktoren(r, einheitlich)
        def summe(wert):
            return fsum(h.w*wert(h.fall) for h in gruppe)*1e6
        anzahl = summe(lambda f: 1)
        betrag = summe(basis)/100
        anteil = summe(lambda f: sum(a.lohn for a in f.erw))/summe(lambda f: f.brutto-kapital(f))
        zahl = summe(lambda f: bool(kapital(f)))
        steuer = -summe(lambda f: referenz(f)[0][1])/100
        fordere(abs(anzahl-r["Fälle"]) < 1e-6 and abs(zahl-r["Kapitalfälle"]) < 1e-6, "Steuerfallzahl")
        fordere(abs(betrag-r["ZVE"]*faktor) < anzahl*.006, "Klassenbetrag")
        fordere(abs(anteil-lohn) < 1e-9, "Lohnanteil")
        fordere(abs(steuer-r["Steuer32d"]*(INDEX if einheitlich else ERTRAG)) < zahl*.007, "§ 32d")
        yield dict(klasse=i, faelle=anzahl, zve_2022_mrd=r["ZVE"]/1e9, alt_mrd=r["ZVE"]*INDEX/1e9,
                   faktor=faktor, neu_mrd=betrag/1e9, lohn_prozent=100*anteil,
                   kapitalfaelle=zahl, steuer32d_mio=steuer/1e6,
                   kinder_prozent=100*summe(lambda f: bool(f.alter))/anzahl,
                   minderjaehrige=summe(lambda f: len(f.alter)))
