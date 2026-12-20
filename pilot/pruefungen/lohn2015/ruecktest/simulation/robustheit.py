"""F1 · Separater Vergleich von fünf Schätzverfahren mit bekannten Kunstwirkungen."""
from dataclasses import dataclass, asdict
from math import sqrt
from random import Random
from statistics import mean, median, stdev

from .modell import GRENZE

WIRKUNGEN = (-2500, 0, 2500)
MITTELWERTE = ("monat", "mittel", "monat_gewichtet", "mittel_gewichtet")
METHODEN = MITTELWERTE + ("regionaler_median",)


@dataclass(frozen=True)
class Versuch:
    messung: str = "exakt"
    ausfall: str = "kein"
    krise: str = "keine"
    uebertragung: int = 0


FAELLE = {
    "parallel": Versuch(),
    "messfehler": Versuch(messung="zufall"),
    "dauerfehler": Versuch(messung="dauerhaft"),
    "auswahl": Versuch(ausfall="risiko"),
    "verborgen": Versuch(ausfall="verlust"),
    "krise": Versuch(krise="gemeinsam"),
    "bruch": Versuch(krise="ungleich"),
    "regional": Versuch(krise="regional"),
    "ausstrahlung": Versuch(uebertragung=1500),
    "kombiniert": Versuch("zufall", "risiko", "ungleich", 1500),
}


def fehler(los):
    return -24 if los < .2 else 24 if los >= .8 else 0


def region(plan, rng, nr=0):
    """Erzeugt nur Messwerte, Ausgangsrisiko und beobachtbare Änderungsbeträge.

    Die drei Beträge betreffen getrennte Versuche mit identischem Zufallsstart.
    Keine wahre Armkennung oder verdeckte Änderung verlässt den Generator.
    """
    schock = rng.randrange(-2000, 2001)
    for satz in (840, 860):
        tief = satz < GRENZE
        for risiko in (0, 1):
            for _ in range(12):
                # Immer alle Lose ziehen. Damit sind die neun Störungen gepaart.
                a, b, c = fehler(rng.random()), fehler(rng.random()), fehler(rng.random())
                innovation = rng.randrange(-8000, 8001)
                los = rng.random()
                if plan.messung == "exakt":
                    a = b = c = 0
                elif plan.messung == "dauerhaft":
                    a = b = c
                veraenderung = schock + innovation + (5000 if not risiko else -5000)
                if plan.krise != "keine":
                    veraenderung -= 10000
                if plan.krise == "ungleich" and tief:
                    veraenderung -= 3500
                if plan.krise == "regional" and nr % 8 == 0 and tief:
                    veraenderung -= 28000
                if plan.ausfall == "kein":
                    fehlt = False
                else:
                    auswahl = risiko if plan.ausfall == "risiko" else innovation < 0
                    fehlt = los < (.45 if tief and auswahl else .05)
                if fehlt:
                    y = None
                elif tief:
                    y = (veraenderung + WIRKUNGEN[0], veraenderung, veraenderung + WIRKUNGEN[2])
                else:
                    y = (veraenderung + plan.uebertragung,) * 3
                yield (satz + a, satz + b, satz + c), risiko, y


def zellen(zeilen):
    """Je Zuordnung vier Zellen. Bestand, Beobachtete, drei Summen in Cent."""
    monat = [[0] * 5 for _ in range(4)]
    mittel = [[0] * 5 for _ in range(4)]
    for (a, b, c), risiko, y in zeilen:
        for feld in (monat[risiko + 2 * (c >= GRENZE)],
                     mittel[risiko + 2 * (a + b + c >= 3 * GRENZE)]):
            feld[0] += 1
            if y is not None:
                feld[1] += 1
                feld[2] += y[0]
                feld[3] += y[1]
                feld[4] += y[2]
    return monat, mittel


def arm(x, y, gewichtet):
    """Ausfallgewicht n / n_beobachtet je belegter Risikoklasse innerhalb des Arms."""
    n = x[0] + y[0]
    beobachtet = x[1] + y[1]
    if not beobachtet:
        return None
    if gewichtet:
        if (x[0] and not x[1]) or (y[0] and not y[1]):
            return None
        a = x[0] / (x[1] or 1) / n
        b = y[0] / (y[1] or 1) / n
    else:
        a = b = 1 / beobachtet
    return tuple(a * x[k] + b * y[k] for k in (2, 3, 4))


def schaetzen(regionen):
    """Veränderungen je Region vergleichen. Gewicht ist die zugeordnete Ausgangszahl."""
    summen = {k: [0, 0., 0., 0.] for k in MITTELWERTE}
    abstaende = [[], [], []]
    for reg in regionen:
        paar = zellen(reg)
        for nr, name in enumerate(MITTELWERTE):
            z = paar[nr % 2]
            s = summen[name]
            n = z[0][0] + z[1][0]
            if s is None or n == 0:
                continue
            t = arm(z[0], z[1], nr >= 2)
            v = arm(z[2], z[3], nr >= 2)
            if t is None or v is None:
                summen[name] = None
                continue
            s[0] += n
            for j in range(3):
                s[j+1] += n * (t[j] - v[j])
                if name == "monat":
                    abstaende[j].append(t[j] - v[j])
    werte = {k: tuple(x / s[0] for x in s[1:]) if s and s[0] else None
             for k, s in summen.items()}
    # Gleiche Gewichte für Regionen. Bei heterogener Wirkung eine andere Zielgröße.
    werte["regionaler_median"] = (tuple(map(median, abstaende))
                                  if werte["monat"] is not None else None)
    return werte


def bilanz(paare, wahrheit):
    """Die Differenz zum Monatsvergleich nur auf beidseitig lösbaren Durchläufen."""
    werte = [x - wahrheit for x, _ in paare if x is not None]
    vorteil = [abs(m - wahrheit) - abs(x - wahrheit)
               for x, m in paare if x is not None and m is not None]
    n = len(werte)
    return dict(n=n, gesperrt=len(paare)-n, paare=len(vorteil),
                bias_cent=mean(werte) if n else None,
                mcse_bias_cent=stdev(werte)/sqrt(n) if n > 1 else None,
                rmse_cent=sqrt(mean(x*x for x in werte)) if n else None,
                mae_cent=mean(map(abs, werte)) if n else None,
                vorteil_cent=mean(vorteil) if vorteil else None,
                mcse_vorteil_cent=stdev(vorteil)/sqrt(len(vorteil)) if len(vorteil) > 1 else None,
                gegenrichtung=(sum((x+wahrheit)*wahrheit < 0 for x in werte)/n
                                if wahrheit and n else None))


def vergleich(seed=2015, regionen=24, laeufe=2000):
    if laeufe < 2 or regionen < 2:
        raise ValueError("Zu wenige Kunstregionen oder Wiederholungen")
    result = {}
    for name, plan in FAELLE.items():
        rng = Random(f"robustheit/{seed}")
        reihen = [schaetzen(region(plan, rng, r) for r in range(regionen)) for _ in range(laeufe)]
        result[name] = {"plan": asdict(plan)}
        for j, wert in enumerate(WIRKUNGEN):
            result[name][str(wert)] = {
                k: bilanz([(r[k][j] if r[k] else None,
                            r["monat"][j] if r["monat"] else None) for r in reihen], wert)
                for k in METHODEN}
    return dict(seed=seed, regionen=regionen, laeufe=laeufe, n=48*regionen,
                wirkungen_cent=WIRKUNGEN, versuche=result, empirisch=None, freigabe=False)


if __name__ == "__main__":
    import json
    print(json.dumps(vergleich(), ensure_ascii=False, indent=2))
