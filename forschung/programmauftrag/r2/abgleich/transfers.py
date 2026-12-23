"""Bedingte Monatsansprüche, weder Antragsprognose noch Bescheid."""
from dataclasses import dataclass

from ...r1.konten import anteil, cent, fordere
from .tarife import PROGRAMM, ZEW

# BA, Juni 2023, über BMAS S. 117. Euro je Bedarfsgemeinschaft.
KDU = {(1, 0): 391, (2, 0): 516, (1, 1): 568, (1, 2): 664,
       (2, 1): 712, (2, 2): 820, (2, 3): 1013}


@dataclass(frozen=True)
class Haushalt:
    n: int
    alter: tuple
    wohnen: int
    rest: int = 0
    geld: int = 0
    karenz: bool = True

    def __post_init__(self):
        fordere(self.n in (1, 2) and all(0 <= j < 18 for j in self.alter)
                and min(self.wohnen, self.rest, self.geld) >= 0, "Ungültiger Haushalt")


def bedarf(h, p=""):
    k = len(h.alter)
    grund = 56300 if h.n == 1 else 101200
    grund += sum(35700 if a < 6 else 39000 if a < 14 else 47100 for a in h.alter)
    if h.n == 1 and k:
        jung = min(h.alter) < 7 or 2 <= sum(j < 16 for j in h.alter) <= 3
        grund += anteil(56300, min(6000, max(3600 if jung else 0, 1200*k)))
    if p == "linke":
        skala = 10+5*(h.n-1)+sum(3 if j < 14 else 5 for j in h.alter)
        return max(14000*skala, cent(grund*813, 563)+h.wohnen)
    return grund+h.wohnen


def frei(brutto, k, p="", quelle=PROGRAMM):
    """Erwerbsfreibetrag, monatliche Bruttobänder, ein erwachsener Erwerbstätiger."""
    ende = 150000 if k else 120000
    if quelle == ZEW and p == "fdp":
        return anteil(brutto, 2500)
    if quelle != ZEW and p == "union":
        band = [(52000, 25), (100000, 35), (ende, 15), (brutto, 5)]
    else:
        band = [(10000, 100), (52000, 20)]
        if (p == "fdp" and quelle != ZEW) or (p == "gruene" and quelle == ZEW):
            band += [(200000, 30), (brutto, 35)]
        else:
            band += [(100000, 30), (ende, 10)]
    unten = summe = 0
    for oben, satz in band:
        summe += max(0, min(oben, brutto)-unten)*satz
        unten = oben
    return cent(summe, 100)


def anspruch(h, lohn, kapital, konto, p="", quelle=PROGRAMM):
    k = len(h.alter)
    schon = (h.n+k)*1500000
    if h.karenz and not (p == "union" and quelle == PROGRAMM):
        schon += 2500000
    if h.geld > schon:
        return 0
    arbeit, sonst, kinder = anrechenbar(h, lohn, kapital, konto, p, quelle)
    return max(0, bedarf(h, p)-arbeit-sonst-kinder)


def anrechenbar(h, lohn, kapital, konto, p, quelle):
    k = len(h.alter)
    # Kapitalentnahme und Lohnsteuer sind ohne Einzeldaten nicht trennscharf.
    netto = cent(lohn+sum(konto[t] for t in ("Tarif", "Beiträge", "Soli", "Gutschrift")), 12)
    arbeit = max(0, netto-frei(cent(lohn, 12), k, p, quelle))
    kinder = 0 if p == "linke" and quelle == PROGRAMM else konto["Kindergeld"]//12
    sonst = h.rest+cent(kapital+konto["Kapitalsteuer"], 12)
    return arbeit, sonst, kinder
