"""Tarif und Beiträge mit den Vorgaben aus dem endgültigen Wahlprogramm."""
from dataclasses import dataclass, replace
from math import fsum

from ....programmauftrag.r2.abgleich.tarife import ecken, zonentarif
from ..regeln import PROGRAMM, Fall, Paket, Person, anteil, fordere, sozial, veranlagen


@dataclass(frozen=True)
class Linke(Paket):
    partei: str = "linke"
    leseart: str = PROGRAMM
    knick: int = 2397             # Basispunkte bei 22.147 Euro, 0 für eine Gerade
    kv: int = 635                 # Versichertenanteil bei Lohn und Rente
    kontrolle: str = ""

    def __post_init__(self):
        super().__post_init__()
        fordere(self.partei == "linke" and self.leseart == PROGRAMM
                and (self.knick == 0 or 1400 <= self.knick <= 5300) and 0 < self.kv < 1330
                and self.kontrolle in ("", "ohne_kapital", "rv_gewinn"), "Variante der Linken")

    def steuer(self, x):
        eck, stufen = ecken("linke", PROGRAMM)
        zonen = (eck[0], (22147, self.knick), eck[1]) if self.knick else eck
        return zonentarif(max(0, x//100), zonen, stufen)

    def beitraege(self, a, k):
        person = replace(a, kapital=0) if self.kontrolle == "ohne_kapital" else a
        an, vorsorge, ag, mini = sozial(person, k, "linke", "linke", linke_kv=self.kv)
        if self.kontrolle == "rv_gewinn":
            # Oberer Belastungstest. Sämtliche Gewinne gelten als noch nicht
            # versichertes Erwerbseinkommen, voller Eigenbeitrag ohne Zuschuss.
            extra = anteil(min(a.gewinn, 19320000), 1860)
            an += extra
            vorsorge += extra
        return an, vorsorge, ag, mini


def aufteilung(daten):
    """Gleiche Summen für Versicherte und Gegenpart bei erweitertem Beitragskreis."""
    def gesamt(f):
        return fsum(h.w*sum(f(a) for a in h.fall.erw) for h in daten)/100000
    # In der Linken-Reform ohne Mini- oder Midijobausnahmen und ohne KV-Deckel.
    # Bei Renten steht die Rentenkasse an der Stelle des Arbeitgebers.
    basis = gesamt(lambda a: a.lohn+a.rente)
    kapital = gesamt(lambda a: a.kapital if not a.gewinn else 0)
    selbst = gesamt(lambda a: a.gewinn+a.kapital if a.gewinn else 0)
    fordere(basis > 0 and kapital >= 0, "Beitragsbasen")
    gleich = round(1330*basis/(2*basis+kapital))
    for name, kv in (("geteilt", 635), ("halb", 665), ("ausgleich", gleich)):
        versicherte = (basis+kapital)*kv/10000
        andere = basis*(1330-kv)/10000
        yield dict(aufteilung=name, kv_bp=kv, gegenpart_bp=1330-kv, lohn_rente_mrd=basis,
                   kapital_mrd=kapital, selbst_mrd=selbst, versicherte_mrd=versicherte,
                   gegenpart_mrd=andere, differenz_mrd=versicherte-andere,
                   selbst_kv_mrd=selbst*.133)


# Erstes Beispiel zur Kalibrierung, zweites und Faustregel nur zur Kontrolle.
PAAR = Fall((Person(lohn=7591*600),)*2, (6, 10), True)
EINELTERN = Fall((Person(lohn=3689*1200),), (4, 4))
SINGLE = Fall((Person(lohn=7000*1200),))


def entlastung(f, m):
    vorher, _ = veranlagen(f, Paket())
    nachher, _ = veranlagen(f, m)
    def delta(k):
        return (nachher[k]-vorher[k])/100
    return delta("est")+delta("gutschrift"), delta("sv")


def zwischenpunkt():
    """Nur die ESt des gleich verdienenden Paares, ohne Soli und Transfers."""
    def fehler(bp):
        est, _ = entlastung(PAAR, Linke(knick=bp, kv=665))
        return abs(est-3438)
    # Grenze zwischen Eingangssteuersatz und der bisherigen Zwischenstufe.
    return min(range(1400, 2398), key=fehler)


def beispiele(varianten):
    for v in varianten:
        if v.art == "probe":
            continue
        for name, f, est, kv in (("Paar", PAAR, 3438, 1728),
                                  ("Eineltern", EINELTERN, 1478, 840),
                                  ("Single", SINGLE, None, None)):
            steuer, sv = entlastung(f, v.paket)
            yield dict(szenario=v.code, fall=name, brutto=f.brutto/100, knick_bp=v.paket.knick,
                       kv_bp=v.paket.kv, steuer=steuer, steuer_beispiel=est,
                       steuer_differenz=steuer-est if est is not None else None,
                       sv=sv, kv_beispiel=kv, sv_differenz=sv-kv if kv is not None else None)
