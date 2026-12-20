"""Könnte die Log-Identität für die gedruckten Werte rechnerisch aufgehen?"""
from decimal import Decimal as D
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pilot.f6.pruefen import pruefen


def luecke(werte, stellen, zeilen):
    stunde, monat, zeit = (D(str(x)) for x in werte)
    rest = monat - stunde - zeit
    grenze = 3 * zeilen * D(5).scaleb(-stellen-1)
    return {"rest": float(rest), "rundungsgrenze": float(grenze),
            "vereinbar": abs(rest) <= grenze, "parameter": None}


def bericht():
    studien = pruefen()["studien"]
    ergebnis = {"Q35_" + k: luecke(studien["Q35"][k][:3], 4, 2) for k in ("juli", "oktober")}
    ergebnis["Q36_anteilseinheit"] = luecke(studien["Q36"]["je_anteilseinheit"], 3, 1)
    return ergebnis


if __name__ == "__main__":
    print(json.dumps(bericht(), indent=2))
