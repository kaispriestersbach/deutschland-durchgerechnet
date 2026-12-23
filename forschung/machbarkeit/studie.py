"""Lebensmittelsteuer bei festen Mengen. Geld in Cent, Anteile in Basispunkten."""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from typing import Optional

from programmauftrag.r1.konten import fordere, teile
from programmauftrag.r2.tarife import konsum


@dataclass(frozen=True)
class Haushalt:
    kennung: str
    dezil: int
    typ: str
    gewicht: int
    korb: int
    beguenstigt: Optional[int]

    def __post_init__(self):
        fordere(bool(self.kennung.strip()) and bool(self.typ.strip()), "Zuordnung fehlt")
        fordere(type(self.dezil) is int and 1 <= self.dezil <= 10, "Dezil fehlt")
        fordere(type(self.gewicht) is int and self.gewicht > 0, "Ungültiges Fallgewicht")
        fordere(type(self.korb) is int and self.korb >= 0, "Ungültiger Monatskorb")
        fordere(self.beguenstigt is None or
                type(self.beguenstigt) is int and 0 <= self.beguenstigt <= self.korb,
                "Ungültiger Teilkorb")


def verteilung(faelle, achsen):
    """Prüftabellen vor dem Eingriff. Keine Neusortierung nach der Reform."""
    gruppen = defaultdict(list)
    for h in faelle:
        gruppen[tuple(getattr(h, x) for x in achsen)].append(h)
    for gruppe, teil in sorted(gruppen.items()):
        gewicht = sum(h.gewicht for h in teil)
        yield gruppe, dict(faelle=len(teil), gewicht=gewicht,
                           groesster_anteil=Fraction(max(h.gewicht for h in teil), gewicht),
                           korb=Fraction(sum(h.korb*h.gewicht for h in teil), gewicht),
                           fehlt=sum(h.gewicht for h in teil if h.beguenstigt is None))


def wirkung(brutto, weitergabe):
    fordere(type(brutto) is int and brutto >= 0, "Teilkorb fehlt oder ist ungültig")
    fordere(type(weitergabe) is int and 0 <= weitergabe <= 10000, "Weitergabe")
    _, alt, erloes = konsum(brutto, 7, 7, 0)
    preis, neu, netto = konsum(brutto, 7, 5, weitergabe)
    fordere(brutto-preis + netto-erloes == alt-neu, "Konten stimmen nicht")
    return brutto-preis, netto-erloes, alt-neu


def probe(faelle, weitergabe):
    """Künstliche Stichprobe. Die letzte Spalte finanziert den Ausfall pro Haushalt."""
    faelle = tuple(faelle)
    fordere(faelle and len({h.kennung for h in faelle}) == len(faelle), "Leere oder doppelte Fälle")
    werte = {h.kennung: wirkung(h.beguenstigt, weitergabe) for h in faelle}
    ausfall = sum(werte[h.kennung][2]*h.gewicht for h in faelle)
    # Gesamtsummen je Fallgruppe, erst zur Anzeige pro Haushalt umrechnen.
    last = teile(ausfall, {h.kennung: h.gewicht for h in faelle})
    for h in faelle:
        plus, handel, steuer = werte[h.kennung]
        yield dict(id=h.kennung, weitergabe_bp=weitergabe, gewicht=h.gewicht,
                   beguenstigt_cent=h.beguenstigt, ersparnis_cent=plus,
                   mehrerloes_cent=handel, ausfall_cent=steuer,
                   umlage_gruppe_cent=last[h.kennung],
                   rest_gruppe_cent=plus*h.gewicht-last[h.kennung])


def kunstfaelle():
    return (Haushalt("A", 1, "Einpersonenhaushalt", 2, 20000, 10700),
            Haushalt("B", 5, "Paar", 1, 35000, 21400),
            Haushalt("C", 10, "Paar", 1, 53000, 42800))
