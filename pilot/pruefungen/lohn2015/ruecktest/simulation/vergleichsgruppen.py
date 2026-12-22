"""Prüfung zusätzlicher Vergleichsmärkte an künstlichen Branchenkontrasten in Cent."""
import argparse
from collections import Counter
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
from random import Random

from . import kausaltest as k
from .blindverfahren import DRIFT, UEBERTRAGUNG

SEED = 215317
METHODEN = ("block", "mittel")
TOLERANZ = 2000
GRENZEN = {"eng": (-2000, 2000), "weit": DRIFT}
# Korrelation der Branchenkomponente in Prozent, dem Auswahlverfahren unbekannt.
KOPPLUNG = {"A": 99, "B": 90, "C": 80, "D": 100}


@dataclass(frozen=True)
class Nachweise:
    messung: bool = False
    alle_zellen: bool = False
    ohne_eigene_reformwirkung: bool = False
    gemeinsame_einfluesse: bool = False
    schocks_begrenzt: bool = False

    def offen(self):
        return [feld for feld, wert in asdict(self).items() if wert is not True]


AKTEN = {name: Nachweise(True, True, name != "D", True, True) for name in KOPPLUNG}


def auswahl(akten, vor):
    """Erst Eignung, dann Rang über drei Vorfenster. Kein Zugriff auf Placebo oder Ziel."""
    if len(vor) != len(k.VOR) or any(set(werte) != set(akten) for _, werte in vor):
        raise ValueError("Für alle registrierten Märkte genau drei Fenster vorlegen")
    sperren = {name: akte.offen() for name, akte in akten.items() if akte.offen()}
    kosten = {m: {} for m in METHODEN}
    for name in sorted(akten.keys() - sperren.keys()):
        paare = [(a, werte[name]) for a, werte in vor]
        messen = [k.messen(paar)[1] for paar in paare]
        kosten["block"][name] = sqrt(sum((x-y)**2 for a, b in paare
                                         for x, y in zip(a, b))/(len(vor)*k.BLOECKE))
        kosten["mittel"][name] = sqrt(sum(v.mittel**2 for v in messen)/len(vor))
    # Alphabetische Reihenfolge bei Gleichstand, auch ohne geeigneten Markt definiert.
    wahl = {m: min(kost, key=kost.get, default=None) for m, kost in kosten.items()}
    return dict(sperren=sperren, abstand_cent=kosten, wahl=wahl)


def placebo(paar):
    """Nur ein vorab gewählter Markt. Das gesamte Intervall muss in der Toleranz liegen."""
    wert = k.messen(paar)[1]
    return abs(wert.mittel) + k.T[7]*wert.fehler < TOLERANZ


def bereich(paar, drift):
    if drift is None:
        return None
    wert = k.messen(paar)[1]
    halb = k.T[7]*wert.fehler
    return k.grenzen((wert.mittel-halb, wert.mittel+halb), drift, UEBERTRAGUNG)


def ziehen(rng, d=0, p=0):
    a = [rng.gauss(0, 2400) for _ in range(k.BLOECKE)]
    maerkte = {}
    for name, prozent in KOPPLUNG.items():
        rho = prozent/100
        maerkte[name] = [p+rho*x+sqrt(1-rho*rho)*rng.gauss(0, 2400)+rng.gauss(0, 800)
                         for x in a]
    return [x+d for x in a], maerkte


def festlegen(n):
    if type(n) is not int or n < 1:
        raise ValueError("Positive Laufzahl erforderlich")
    vor, probe = [Random(f"gruppen/{SEED}/{g}") for g in ("vor", "probe")]
    protokoll = []
    for _ in range(n):
        wahl = auswahl(AKTEN, [ziehen(vor, d, p) for d, p in k.VOR])["wahl"]
        a, maerkte = ziehen(probe)
        lauf = {}
        for m, name in wahl.items():
            befunde = {w: name is not None and placebo(k.beobachtung((a, maerkte[name]), *werte))
                       for w, werte in k.PLACEBOS.items()}
            lauf[m] = dict(markt=name, **befunde)
        protokoll.append(lauf)
    return protokoll


def bilanz(buch, n):
    b = buch.bericht() if buch.n else None
    return dict(alle=n, gesperrt=n-buch.n, richtig=buch.positiv+buch.negativ-buch.falsch,
                falsch=buch.falsch, offen_trotz_wahl=buch.n-buch.positiv-buch.negativ,
                unter_zugelassenen=b)


def pruefen(protokoll):
    """Das ruhige Placebo steuert die Zielauswertung. Der Bruch ist eine Gegenprobe."""
    ziel = Random(f"gruppen/{SEED}/ziel")
    ergebnisse = {m: {g: {w: k.Bilanz() for w in k.ZIELE} for g in GRENZEN} for m in METHODEN}
    for lauf in protokoll:
        a, maerkte = ziehen(ziel)
        for m, einstufung in lauf.items():
            if not einstufung["ruhig"]:
                continue
            paar = a, maerkte[einstufung["markt"]]
            daten = {w: k.beobachtung(paar, *werte) for w, werte in k.ZIELE.items()}
            if daten["plus"] != daten["zwilling"]:
                raise ValueError("Beobachtungsgleiche Fälle erwartet")
            for g, drift in GRENZEN.items():
                for w, beobachtet in daten.items():
                    ergebnisse[m][g][w].addieren(bereich(beobachtet, drift), k.ZIELE[w][0])
    bericht = {}
    for m in METHODEN:
        reihen = [lauf[m] for lauf in protokoll]
        bericht[m] = dict(wahl=dict(Counter(r["markt"] or "keine" for r in reihen)),
                          zugelassen={w: sum(r[w] for r in reihen) for w in k.PLACEBOS},
                          ziel={g: {w: bilanz(b, len(reihen)) for w, b in werte.items()}
                                for g, werte in ergebnisse[m].items()})
    return bericht


def laufen(ordner, kurz=False):
    ordner.mkdir(parents=True, exist_ok=True)
    n = 20 if kurz else 10000
    plan = dict(kausaltest=k.plan(kurz), code=sha256(Path(__file__).read_bytes()).hexdigest(),
                seed_gruppen=SEED, n=n, kopplung=KOPPLUNG, methoden=METHODEN,
                akten={i: asdict(a) for i, a in AKTEN.items()}, placebo_fuer_ziel="ruhig",
                toleranz_cent=TOLERANZ, drift_cent=GRENZEN, uebertragung_cent=UEBERTRAGUNG)
    signatur = k.sichern(ordner/"plan.json", k.kodieren(plan))
    protokoll = festlegen(n)
    wahl = k.sichern(ordner/"auswahl.json", k.kodieren(protokoll))
    ergebnis = dict(plan_sha256=signatur, auswahl_sha256=wahl, n=n, freigabe=False,
                    empirisch=None, unabhaengig_verblindet=False, methoden=pruefen(protokoll))
    k.sichern(ordner/"ergebnis.json", (json.dumps(ergebnis, indent=2, allow_nan=False)+"\n").encode())
    return ergebnis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true")
    args = parser.parse_args()
    laufen(args.ausgabe, args.kurz)
