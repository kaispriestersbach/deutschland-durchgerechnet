"""Q.2 – reguläre Monatsübergänge für den Zustand aus Q.1, ohne Reform."""
from bisect import bisect_right
from dataclasses import dataclass
from itertools import accumulate
import json
from pathlib import Path
from statistics import mean

from . import kernlauf as q
from .kern import Stelle, Zustand

ORT = Path(__file__).parent
PLAN = json.loads((ORT / "basis.json").read_bytes())
FORMEN = ("voll", "teil", "kurz", "selbst", "ausbildung", "arbeitslos", "ohne_alg", "sonstige")
B = q.pfade.b


def anteile(row):
    if not row or min(row) < 0 or sum(row) <= 0:
        raise ValueError("Ungültige Häufigkeiten")
    return [x/sum(row) for x in row]


def monatlich(ziele):
    m = B.monatlich([[100*x for x in row] for row in ziele], 12)
    ist = B.potenz(m, 12)
    if max(abs(x-y) for a,b in zip(ist, ziele) for x,y in zip(a,b)) > 1e-8:
        raise ValueError("Keine passende Monatsmatrix")
    return m


def kalibrieren():
    # Nur die Einjahrestabellen. Die Zweijahreswerte werden erst im Vergleich gelesen.
    s = json.loads((ORT / "normal.json").read_bytes())
    l = json.loads(B.DATEN.read_bytes())["bonin"]["ein_jahr"]
    if tuple(s["folge"]) != FORMEN or sum(map(sum, s["t21"])) != 3756:
        raise ValueError("SOEP-Abgrenzung prüfen")
    n = s["t21"] + s["t15"][3:]
    form = list(map(anteile, n))
    lohn = [anteile(row[1:]) for row in l]
    w = PLAN["wechsel"]
    rate = 1 - (1 - w["wechsel"]/w["gesamt"])**(1/12)
    return dict(n=n, form=form, form_monat=monatlich(form), lohn=lohn[1:],
                lohn_monat=monatlich(lohn[1:]), eintritt=lohn[0], wechsel_monat=rate)


def ziehen(cdf, los):
    return bisect_right(cdf, los)


def cdf(row):
    return tuple(accumulate(row))[:-1]


@dataclass(frozen=True)
class Verlauf:
    job: Zustand
    status: int
    stundenkorrektur: float = 0.
    formkonflikt: bool = False

    def __post_init__(self):
        if not 0 <= self.status < 8 or (self.status < 3) != bool(self.job.stelle):
            raise ValueError("Status und Stelle widersprechen sich")


class Basis:
    def __init__(self, jahr, stellen, parameter, breite=None):
        self.politik = q.WELTEN[jahr]["basis"]
        self.grenzen = PLAN["lohn"]["grenzen"][str(jahr)]
        self.form = list(map(cdf, parameter["form_monat"]))
        self.lohn = list(map(cdf, parameter["lohn_monat"]))
        self.eintritt = cdf(parameter["eintritt"])
        self.wechsel = parameter["wechsel_monat"]
        self.zeiten = [[], [], []]
        self.loehne = [[], [], range(self.grenzen[1], self.grenzen[1] +
                                      (breite or PLAN["lohn"]["breite_cent"]))]
        for job in stellen.values():
            self.zeiten[self.status(job)].append(job.stunden)
            self.loehne[self.band(job.lohn)].append(job.lohn)
        self.faktoren = [h*PLAN["wochen"]/mean(self.zeiten[i])
                         for i,h in enumerate(PLAN["form"]["minijob_stunden"])]

    def status(self, stelle):
        return FORMEN.index(stelle.form(self.politik))

    def band(self, lohn):
        return bisect_right(self.grenzen, lohn)

    def stunden(self, alt, neu, lohn, vor, extern, los):
        if alt == neu and not extern:
            h = vor.stunden
        else:
            pool = self.zeiten[neu]
            h = pool[int(los*len(pool))]
            if alt == 2 and neu < 2:
                h *= self.faktoren[neu]
        # Q.1 ordnet nach Brutto zu. Bei sehr niedrigem Lohn kann eine
        # Teilzeitstelle unter 130 Stunden die Grenze nicht überschreiten.
        grenze = self.politik.grenze
        if neu == 2:
            return h, min(h, grenze/lohn)
        roh = h
        h = max(h, (grenze+1)/lohn)
        return roh, min(h, 129.99) if neu == 1 else max(h, 130)

    def monat(self, z, e, monat, *, lohn_cdf=None):
        """Optionale Lohnverteilung für Beschäftigte, Eintritt separat wie in Q.2."""
        alt, vor = z.status, z.job.stelle
        neu = ziehen(self.form[alt], e.abgang)
        if neu >= 3:
            return Verlauf(Zustand(None, 1 if vor else z.job.dauer+1), neu)

        extern = vor is None or e.kontakt < self.wechsel
        if vor is None:
            band = ziehen(self.eintritt, e.plus)
        else:
            regel = self.lohn[self.band(vor.lohn)] if lohn_cdf is None else lohn_cdf
            band = ziehen(regel, e.plus)
        if vor and band == self.band(vor.lohn):
            lohn = vor.lohn
        else:
            pool = self.loehne[band]
            lohn = pool[int(e.freigabe*len(pool))]
        roh, h = self.stunden(alt, neu, lohn, vor, extern, e.deckel)
        betrieb = f"neu/{monat}/{e.angebot.betrieb}" if extern else vor.betrieb
        stelle = Stelle(betrieb, lohn, h)
        # Die tatsächlich erreichbare Form geht in den nächsten Übergang ein.
        form = self.status(stelle)
        return Verlauf(Zustand(stelle, 1 if extern else z.job.dauer+1), form, h-roh, form != neu)

    def pfad(self, start, band):
        z = Verlauf(Zustand(start), self.status(start))
        for t, e in enumerate(band, 1):
            z = self.monat(z, e, t)
            yield z
