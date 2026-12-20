"""B1 · Eigenständige Rechnungen erst nach exaktem A1-Abgleich ausgeben."""
import argparse
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from pilot.a1.pruefen import abgleichen
from pilot.b1.faelle import bericht


def pruefe():
    daten = bericht()
    for key in ("L1", "K1"):
        abgleichen(key + "-Muster", daten[key])
    return daten


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    daten = pruefe()
    if args.json:
        print(json.dumps(daten, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    else:
        print("B1 · Beide A1-Handrechnungen exakt getroffen. Synthetische Fälle.")
        print("L1 · Änderung in Cent je Monat")
        for v in daten["L1"]["varianten"]:
            print(v["id"], v["differenz_cent"])
        print("K1 · Lücke in Minuten je Woche")
        for v in daten["K1"]["varianten"]:
            print(v["id"], v.get("luecke_grenzen", v["luecke"]))
        print("Mehrarbeit aus Betreuung, Netto und Zufriedenheit offen. Keine Pilotfreigabe.")
