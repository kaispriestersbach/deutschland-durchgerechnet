"""Bestandsabgabe nur für die Folgerechnung. Kein Bestandteil des ifo-Vergleichs."""
from functools import lru_cache
from math import fsum

from ....programmauftrag.r2.tarife import vermoegen
from ...bestand import tarifwerte
from ..regeln import fordere
from ..vergleich import PARTEIEN
from .kontrolle import spitze
from .modell import MASSE, PHF23, RASTER


@lru_cache(None)
def betrag(partei, punkt, modell="mittel"):
    if partei not in ("bsw", "linke") or punkt.gruppe < 5:
        return 0.
    # Wie im alten Anschlusslauf ein Eigentümer je PHF-Haushalt. Nur das
    # oberste Band kann die im Modell aktiven Freibeträge überschreiten.
    r = PHF23[punkt.gruppe]
    p = r["Betriebsquote"]/100
    v = punkt.netto
    if modell == "flach":
        # Oberstes Prozent zusammenlegen. Volumen und untere 99 % bleiben gleich.
        if punkt in RASTER[-3:]:
            v = fsum(t.netto*t.masse for t in RASTER[-3:])/.01
    elif modell == "geteilt":
        v /= 2
    else:
        fordere(modell == "mittel", "Unbekannte Vermögensvariante")
    cent = round(v*100)
    firma = round(cent*r["Betriebswert"]/r["Vermögen"])
    def last(b):
        return vermoegen(cent-b, b, partei, tarifwerte())/100
    return (p*last(firma)+(1-p)*last(0))*(2 if modell == "geteilt" else 1)


def abgaben(daten, modell="mittel"):
    # Norm auf die unveränderte Zahl der Haushalte im Anschlusslauf.
    return {p: {h.id: betrag(p, RASTER[h.rang], modell)*40.683/MASSE for h in daten}
            for p in PARTEIEN}


def verteilung(daten):
    top = dict(spitze(daten, False))
    for name in ("mittel", "flach", "geteilt"):
        kosten = abgaben(daten, name)
        for p in ("bsw", "linke"):
            def mrd(sub):
                return fsum(kosten[p][h.id]*w for h, w in sub)/1000
            gesamt = mrd((h, h.w) for h in daten)
            ziel = fsum(t.masse*betrag(p, t, name) for t in RASTER)*40.683/1000
            fordere(abs(gesamt-ziel) < 1e-6, "Vermögenssumme")
            yield dict(partei=p, variante=name, mrd=gesamt,
                       **{k: mrd(v) for k, v in top.items()})
