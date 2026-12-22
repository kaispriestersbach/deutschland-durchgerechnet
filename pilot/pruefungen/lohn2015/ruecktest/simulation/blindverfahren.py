"""Vorabprognose und Auswertung ohne Generator, Szenarionamen oder Gegenwelten."""
from math import sqrt
from statistics import mean, stdev

from . import modell as m
from .unsicherheit import T, grenzen
from .vergleich import regional, schichten

DRIFT = (-8000, 8000)
UEBERTRAGUNG = (0, 3000)


def vorbereiten(basis):
    if len(basis) != 120:
        raise ValueError("Erwartet werden 120 Kunstpersonen")
    personen = []
    for i, row in enumerate(basis):
        if (set(row) != {"region", "satz", "stunden"} or type(row["region"]) is not int
                or row["region"] != i//5 or type(row["satz"]) is not int
                or not 1 <= row["satz"] <= 2000 or len(row["stunden"]) != 12
                or any(type(h) is not int or not 1 <= h <= 200 for h in row["stunden"])):
            raise ValueError("Nur vollständige Vorläufe mit festem Feldsatz zulässig")
        r = row["region"]
        vor = tuple((m.Job("H", str(r), "teil", row["satz"], h),) for h in row["stunden"])
        personen.append(m.Person(str(i), r, str(r//3), vor))
    return personen


def prognose(basis, ziehungen):
    """M und feste Referenzen stehen schon vor der ersten Zielziehung fest."""
    personen = vorbereiten(basis)
    gruppe = [p for p in personen if m.zuteilung(p)[0] == "betroffen"]
    if len(gruppe) != 48 or type(ziehungen) is not int or ziehungen < 2:
        raise ValueError("Plan der Vorabprognose prüfen")

    def fest(reform):
        return mean(m.brutto(m.referenz(p, m.ZIEL, reform)) for p in gruppe)

    werte = []
    for k in range(ziehungen):
        start = f"abgabe/{k}"
        umfeld = m.schocks(start, 24)
        paar = []
        for regel in (m.OHNE, m.REAKTION):
            paar.append(mean(m.brutto(tuple(m.verlauf(p, start, regel, umfeld))[-1])
                             for p in gruppe))
        werte.append((paar[1], paar[1]-paar[0]))
    brutto, wirkung = zip(*werte)
    basiswert = fest(False)
    reformwert = fest(True)
    return dict(n=len(gruppe), ziel=m.ZIEL, ziehungen=ziehungen,
                r0_cent=basiswert, r1_cent=reformwert, r1_wirkung_cent=reformwert-basiswert,
                m_cent=mean(brutto), m_wirkung_cent=mean(wirkung),
                mcse_m_cent=stdev(brutto)/sqrt(ziehungen),
                mcse_m_wirkung_cent=stdev(wirkung)/sqrt(ziehungen))


class Auswertung:
    """Nur Ausgangsdaten und jeweils ein anonymes Paar Monatsvektoren."""

    def __init__(self, basis):
        personen = vorbereiten(basis)
        self.zellen = {band: schichten(personen, band) for band in ("nah", "fern")}
        for zellen in self.zellen.values():
            if len(zellen) != 24 or any(len(a) != 2 or not b for a, b in zellen.values()):
                raise ValueError("Unvollständige oder ungleich gewichtete Schichten")
        self.ids = [i for a, _ in self.zellen["nah"].values() for i in a]
        self.b = {p.id: m.brutto(p.vor[-1]) for p in personen}

    def messen(self, daten):
        if set(daten) != {"2014-12", "2016-01"}:
            raise ValueError("Unerlaubtes Feld im Zielauszug")

        def lesen(werte):
            if (not isinstance(werte, list) or len(werte) != len(self.b)
                    or any(v is not None and (type(v) is not int or v < 0) for v in werte)):
                raise ValueError("Ungültige Personenbeträge")
            return dict(zip(self.b, werte))

        ziel = lesen(daten["2016-01"])
        vor = lesen(daten["2014-12"])

        def kontrast(band, monat):
            teile = regional(self.zellen[band], self.b, monat)
            if teile is None:
                return None
            # 3 gleich gewichtete Regionen je Branche, 8 Branchen wie in unsicherheit.py.
            bloecke = [float(sum(s for s, _ in teile[k:k+3])/6) for k in range(0, 24, 3)]
            c = mean(bloecke)
            h = T[7]*stdev(bloecke)/sqrt(8)
            return dict(c=c, lo=c-h, hi=c+h)

        fehlt = sum(ziel[i] is None for i in self.ids)
        haupt = kontrast("nah", ziel)
        huelle = None
        if haupt:
            huelle = grenzen((haupt["lo"], haupt["hi"]), DRIFT, UEBERTRAGUNG)
        return dict(brutto_cent=None if fehlt else mean(ziel[i] for i in self.ids),
                    null=sum(ziel[i] == 0 for i in self.ids), fehlt=fehlt,
                    haupt=haupt, fern=kontrast("fern", ziel), vorlauf=kontrast("nah", vor),
                    huelle=huelle, kausale_richtung=None)
