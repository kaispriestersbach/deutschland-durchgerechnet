"""Wie viel geht beim Blick auf den ursprünglichen Hauptbetrieb verloren? Nur Kunstfälle."""
from collections import Counter

from .modell import B, ZIEL, brutto, panel, schocks, verlauf
from .vergleich import schichten
from .versuch import REGELN, betroffene


def messen(personen, ids, seed, regel, umfeld):
    """Erst die Ausgangsgruppe fixieren, dann Abrechnungen anderer Betriebe ausblenden."""
    ergebnis = Counter()
    for person in personen:
        if person.id not in ids:
            continue
        betrieb = person.vor[-1][0].betrieb
        jobs = tuple(verlauf(person, seed, regel, umfeld))[-1]
        sichtbar = tuple(j for j in jobs if j.betrieb == betrieb)
        ergebnis["gesamt_cent"] += brutto(jobs)
        if sichtbar:
            ergebnis["sichtbar"] += 1
            ergebnis["sichtbar_cent"] += brutto(sichtbar)
            ergebnis["unvollstaendig"] += int(len(sichtbar) < len(jobs))
            ergebnis["neben_cent"] += brutto(jobs) - brutto(sichtbar)
        elif jobs:
            ergebnis["andernorts"] += 1
            ergebnis["andernorts_cent"] += brutto(jobs)
        else:
            ergebnis["ohne_job"] += 1
    if sum(ergebnis[k] for k in ("sichtbar", "andernorts", "ohne_job")) != len(ids):
        raise ValueError("Ausgangsgruppe unvollständig")
    if sum(ergebnis[k] for k in ("sichtbar_cent", "neben_cent", "andernorts_cent")) != ergebnis["gesamt_cent"]:
        raise ValueError("Verdienst fehlt oder wurde doppelt gezählt")
    return ergebnis


def vergleich(seed=2015, regionen=24):
    personen = list(panel(seed, regionen))
    ids = set(betroffene(schichten(personen)))
    umfeld = schocks(seed, regionen)
    return {name: messen(personen, ids, seed, regel, umfeld) for name, regel in REGELN.items()}


if __name__ == "__main__":
    print(f"Nur Kunstfälle. Hauptbetrieb aus {B}, Zielmonat {ZIEL}.")
    for name, werte in vergleich().items():
        print(name, dict(werte))
