"""Wie stark muss ein hypothetischer Kontrollmarkt dieselben Branchenschocks teilen?"""
import argparse
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
from random import Random

from . import kausaltest as k

# Prozentuale Korrelation der Branchenkomponenten vor zusätzlichem Messfehler.
RASTER = (0, 50, 80, 90, 95, 99, 100)
WELTEN = ("plus", "minus", "null", "falsche_kontrolle", "zwilling")
SEED = 211227
REGEL = "parallel_1"


def ziehen(rng):
    return tuple(tuple(rng.gauss(0, 1) for _ in range(k.BLOECKE)) for _ in range(3))


def kopplung(z, prozent):
    if type(prozent) is not int or not 0 <= prozent <= 100:
        raise ValueError("Korrelation in ganzen Prozent von 0 bis 100 erwartet")
    rho = prozent/100
    a, b, m = z
    rest = sqrt(1-rho*rho)
    # Marginale Streuungen bleiben in allen Zeilen gleich. Nur die Kopplung variiert.
    return ([2400*x for x in a],
            [2400*(rho*x+rest*y)+800*e for x,y,e in zip(a,b,m)])


def versuch(n):
    if type(n) is not int or n < 2:
        raise ValueError("Mindestens zwei Durchläufe")
    vor, ziel = [Random(f"markt/{SEED}/{g}") for g in ("vor", "ziel")]
    gruppen = {p: {w:k.Bilanz() for w in WELTEN} for p in RASTER}
    for _ in range(n):
        fenster = [ziehen(vor) for _ in k.VOR]
        neu = ziehen(ziel)
        for p, bilanz in gruppen.items():
            kal = k.kalibrieren([k.beobachtung(kopplung(z,p), 0,d,b,0)
                                 for z,(d,b) in zip(fenster,k.VOR)])
            paar = kopplung(neu,p)
            for w in WELTEN:
                werte = k.ZIELE[w]
                band = k.auswerten(k.beobachtung(paar,*werte),kal)[REGEL]
                bilanz[w].addieren(band,werte[0])
    ergebnis = []
    for p, bilanz in gruppen.items():
        if (bilanz["plus"].positiv, bilanz["plus"].negativ) != (
                bilanz["zwilling"].positiv, bilanz["zwilling"].negativ):
            raise ValueError("Beobachtungsgleiche Fälle unterschiedlich bewertet")
        ergebnis.append(dict(korrelation_prozent=p, sd_differenz_euro=sqrt(2*24**2*(1-p/100)+8**2),
                             welten={w:b.bericht() for w,b in bilanz.items()}))
    return ergebnis


def laufen(ziel, kurz=False):
    ziel.mkdir(parents=True, exist_ok=True)
    n = 20 if kurz else 10000
    plan = dict(kausaltest=k.plan(kurz), seed_markt=SEED, n_markt=n, regel=REGEL,
                raster=RASTER, welten=WELTEN, code_markt=sha256(Path(__file__).read_bytes()).hexdigest())
    signatur = k.sichern(ziel/"plan.json", k.kodieren(plan))
    ergebnis = dict(plan_sha256=signatur, n=n, freigabe=False, empirisch=None,
                    unabhaengig_verblindet=False, reihen=versuch(n))
    k.sichern(ziel/"ergebnis.json", (json.dumps(ergebnis, indent=2, allow_nan=False)+"\n").encode())
    return ergebnis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true")
    args = parser.parse_args()
    laufen(args.ausgabe, args.kurz)
