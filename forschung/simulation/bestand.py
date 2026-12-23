"""Beträge je Bruttorang aus der gemeinsamen PHF-Verteilung in R2."""
from collections import defaultdict
from functools import lru_cache

from ..programmauftrag.r2.kalibrierung.proben import bestand
from ..programmauftrag.r2.kalibrierung.verteilung import rechnen
from ..programmauftrag.r2.tarife import vermoegen
from .basis import lesen, population, pruefe


@lru_cache(None)
def tarifwerte():
    werte = {r["ID"]: r["Wert"] for r in lesen("../programmauftrag/r0/konsens/register.csv")}
    return {"N10": tuple(map(int, werte["N10"].split("/"))),
            **{i: int(werte[i]) for i in ("linke-9.1", "linke-9.2", "linke-9.4")}}


@lru_cache(None)
def abgabe(p, spitze, breite, kind):
    hh = population(15, breite, kind)
    return uebertragen(p, spitze, hh)


def uebertragen(p, spitze, hh):
    """Gleiche PHF-Norm auch bei anderer Anzahl von Kernfamilien."""
    if p not in ("bsw", "linke"):
        return (0.,)*len(hh)
    vermoegen_rand, brutto, matrix = rechnen(spitze)
    lasten = [sum(q*vermoegen(x, y, p, tarifwerte())/100 for q, x, y in bestand(z, True))
              for z in vermoegen_rand]
    euro = [sum(row[j]*v for row, v in zip(matrix, lasten))/e.masse for j, e in enumerate(brutto)]
    # Gleiche Bruttoränge zusammenhalten. PHF-Haushalte und Steuerfälle sind
    # verschieden. Nur den gewichteten Steuerbetrag je Rang übertragen.
    gruppen = defaultdict(list)
    for i, h in enumerate(hh):
        gruppen[round(h["brutto"], 5)].append(i)
    masse = sum(h["w"] for h in hh)
    a, last = 0., [0.]*len(hh)
    for _, ids in sorted(gruppen.items()):
        b = a + 100*sum(hh[i]["w"] for i in ids)/masse
        mw = sum(max(0, min(b, e.bis)-max(a, e.von))*v for e, v in zip(brutto, euro))/(b-a)
        for i in ids:
            last[i] = mw*40.683/masse  # EVS-Gesamtzahl in Mio., ein Eigentümer je Haushalt
        a = b
    ziel = 40.683*sum(z.masse*v for z, v in zip(vermoegen_rand, lasten))
    pruefe(abs(sum(h["w"]*v for h, v in zip(hh, last))-ziel) < 1e-4, "Vermögenssumme")
    return tuple(last)
