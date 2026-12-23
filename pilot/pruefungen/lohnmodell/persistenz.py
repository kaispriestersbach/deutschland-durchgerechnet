"""Q.3 – Lohnvorgeschichte in der reformfreien Basis, unveränderte Statusregel."""
from dataclasses import dataclass
import json
from typing import Optional

from . import basis as b
from .kern import Zustand

PLAN = json.loads((b.ORT / "persistenz.json").read_bytes())


def profil(i, jahr, zwei_diagonal):
    """P(t) = a**t I + (1-a**t) R, t in Jahren. Nur für festes Profil."""
    aus = 1 - jahr[i]
    if not 0 < aus <= 1:
        raise ValueError("Keine identifizierbare Abgangsrate")
    a = (1-zwei_diagonal)/aus - 1
    if not 0 <= a < 1 or a > jahr[i]:
        raise ValueError("Jahreswerte inkompatibel mit nichtnegativer Neubewertung")
    r = [(x-a*(j == i))/(1-a) for j,x in enumerate(jahr)]
    if min(r) < 0 or abs(sum(r)-1) > 1e-10:
        raise ValueError("Ungültige Zielverteilung")
    behalten = a**(1/12)
    matrix = [[behalten*(j == k) + (1-behalten)*x for j,x in enumerate(r)]
              for k in range(len(jahr))]
    return dict(jahr_behalten=a, ziel=r, monat=matrix)


def kalibrieren():
    p = b.kalibrieren()
    zwei = json.loads(b.B.DATEN.read_bytes())["bonin"]["vorher"]
    p["profile"] = [profil(i, p["lohn"][i], b.anteile(zwei[i+1][1:])[i])
                    for i in range(2)]
    return p


@dataclass(frozen=True)
class Geschichte:
    zustand: b.Verlauf
    anfang: int
    eintritt: Optional[int]

    def __post_init__(self):
        if (self.eintritt is None) != (self.zustand.job.stelle is None):
            raise ValueError("Eintrittsklasse ohne Stelle oder fehlende Eintrittsklasse")


class Persistenz(b.Basis):
    def __init__(self, jahr, stellen, parameter, gewicht=None, jahrestermin=False):
        super().__init__(jahr, stellen, parameter)
        w = PLAN["gewicht_eintritt"] if gewicht is None else gewicht
        if not 0 <= w <= 1:
            raise ValueError("Unzulässiges Gewicht")
        # Für die offene obere Klasse gibt es im Panel keine Ausgangspersonen.
        # Bei einem Eintritt dort dient die Q.2-Matrix als Vergleichsregel.
        matrizen = [p["monat"] for p in parameter["profile"]] + [parameter["lohn_monat"]]
        self.regeln = {}
        self.jahrestermin = jahrestermin
        self.unveraendert = [b.cdf([int(i == j) for j in range(3)]) for i in range(3)]
        for i, person in enumerate(matrizen):
            for j, eintritt in enumerate(matrizen):
                gemischt = [[(1-w)*x+w*y for x,y in zip(a,c)] for a,c in zip(person, eintritt)]
                for k, row in enumerate(gemischt):
                    self.regeln[i, j, k] = b.cdf(row)
                if jahrestermin:
                    for k, row in enumerate(b.B.potenz(gemischt, 12)):
                        self.regeln[i, j, k, "jahr"] = b.cdf(row)

    def start(self, stelle):
        band = self.band(stelle.lohn)
        return Geschichte(b.Verlauf(Zustand(stelle), self.status(stelle)), band, band)

    def schritt(self, g, e, t, termin=None):
        vorher = g.zustand.job.stelle
        regel = None
        if vorher:
            band = self.band(vorher.lohn)
            regel = self.regeln[g.anfang, g.eintritt, band]
            if self.jahrestermin and e.kontakt >= self.wechsel:
                if termin is None:
                    raise ValueError("Jahrestermin fehlt")
                regel = (self.regeln[g.anfang, g.eintritt, band, "jahr"]
                         if (t-1) % 12 == termin else self.unveraendert[band])
        z = self.monat(g.zustand, e, t, lohn_cdf=regel)
        neu = z.job.stelle
        eintritt = g.eintritt
        if neu is None:
            eintritt = None
        elif vorher is None or neu.betrieb != vorher.betrieb:
            eintritt = self.band(neu.lohn)
        return Geschichte(z, g.anfang, eintritt)

    def pfad(self, start, band):
        g = self.start(start)
        termin = None
        for t, e in enumerate(band, 1):
            if t == 1 and self.jahrestermin:
                termin = int(e.angebotsdeckel*12)  # bisher ungenutztes Los
            g = self.schritt(g, e, t, termin)
            yield g.zustand


def messlohn(stelle, stundenfehler):
    """Nur die Auswertung verändert den Stundennenner, keine Rückwirkung auf Löhne."""
    if stundenfehler <= -1:
        raise ValueError("Ungültige gemessene Stunden")
    return stelle.brutto / (stelle.stunden * (1+stundenfehler))
