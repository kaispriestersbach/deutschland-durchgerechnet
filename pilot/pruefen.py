"""Gemeinsamer Abgleich der öffentlichen Vorarbeiten mit dem Auftrag in Phase 0."""
import argparse
from datetime import date
import json
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PFADE = {
    "auftrag": "forschung/p01/register.json",
    "katalog": "forschung/p03/katalog.json",
    "entscheidung": "forschung/p12/entscheidung.json",
    "plan": "pilot/a1/plan.json",
    "soll": "pilot/a1/referenzen.json",
    "register": "pilot/a2/register.json",
    "felderplan": "pilot/a3/felder.json",
}
PROGRAMME = {"AfD": "afd", "BSW": "bsw", "CDU/CSU": "union", "FDP": "fdp",
             "Grüne": "gruene", "Die Linke": "linke", "SPD": "spd"}
THEMEN = {"L1": "arbeit", "K1": "familie"}


def unterlagen():
    return {key: json.loads((ROOT / path).read_text(encoding="utf-8"))
            for key, path in PFADE.items()}


def kontext(auftrag, katalog, entscheidung, plan, soll, register, felderplan):
    stichtag = auftrag["historischer_stichtag"]
    if not (stichtag == katalog["historischer_stichtag"] == register["informationsschluss"]
            == plan["zeitstaende"]["wahl"]["schluss"] == felderplan["stichtag"] == "2025-02-22"):
        raise ValueError("Unterschiedliche Informationsstände in einem Wahlvergleich")
    if (entscheidung["startbeschluss"] is not None or entscheidung["pilotfreigabe"] is not False
            or plan["startbeschluss"] is not None or plan["pilotfreigabe"] is not False
            or any(t["freigabe"] is not False for t in entscheidung["aussagen"])):
        raise ValueError("Veränderte Entscheidung erfordert eine neue Zuordnung der Aussagen")
    ziele = {(PROGRAMME[name], thema.lower()) for name in auftrag["programme"]
             for thema in auftrag["themen"]}
    felder = register["felder"]
    if not (len(ziele) == len(felder) == 21 and
            {(f["programm"], f["thema"]) for f in felder} == ziele):
        raise ValueError("Auswahl weicht vom Forschungsauftrag ab")
    if (soll["L1"]["monat"] != plan["protokolle"]["L1"]["ziel"]
            or soll["K1"]["montag"] != plan["protokolle"]["K1"]["ziel"][0]):
        raise ValueError("Handrechnung und Protokoll verwenden verschiedene Zeiträume")
    daten = felderplan["felder"]
    if {f["id"] for f in katalog["felder"]} != set(daten):
        raise ValueError("Zuordnung zu den Feldern aus P03 unvollständig")
    for quelle in katalog["quellen"].values():
        datum = quelle["verfuegbar_ab"]
        vorher = datum is not None and date.fromisoformat(datum) <= date.fromisoformat(stichtag)
        if vorher != (quelle["historisch"] == "vorher"):
            raise ValueError(f'Zeitbezug der Quelle prüfen · {quelle["welle"]}')
    return {"informationsschluss": stichtag, "pilotfreigabe": False,
            "zuordnung": {ziel: {
                "messzeit": plan["protokolle"][ziel]["ziel"],
                "programmfelder": sorted(f["id"] for f in felder if f["thema"] == thema),
                "datenbedarf": {
                    f["id"]: {
                        "quelle": f["quelle"],
                        "welle": daten[f["id"]]["welle"],
                        "verfuegbar_ab": katalog["quellen"][f["quelle"]]["verfuegbar_ab"],
                        "zeitbezug": katalog["quellen"][f["quelle"]]["historisch"],
                        "bezugsjahr": daten[f["id"]]["bezugsjahr"],
                        "eingaben": daten[f["id"]]["eingaben"],
                        "grenze": daten[f["id"]]["grenze"],
                        "ersatz": daten[f["id"]]["ersatz"],
                    } for f in katalog["felder"] if f["indikator"] == ziel
                },
                "empirischer_wert": None,
                "naechster_schritt": "Zugang, Auslegung und unabhängige Prüfung klären"
            } for ziel, thema in THEMEN.items()},
            "wohnen": "Erfasst, kein eigener Haupttest in A1"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Prüfstand maschinenlesbar ausgeben")
    args = parser.parse_args()
    for paket in ("a1", "a2", "a3", "b1", "b2", "b3", "b4", "c1", "c2", "c3", "c4",
                  "d1", "d2", "dp",
                  "d3", "e1", "e2",
                  "e3", "e4", "f1",
                  "f2", "f3", "f6",
                  "f4", "f5", "g1",
                  "g2", "g3", "g4",
                  "g5", "g6", "g7",
                  "h1", "h2", "h3",
                  "pruefungen/lohn2015", "pruefungen/lohn2022", "pruefungen/messvergleich",
                  "pruefungen/vorlauf", "pruefungen/lohn2015/ruecktest"):
        subprocess.run([sys.executable, ROOT / "pilot" / paket / "pruefen.py"],
                       check=True, stdout=sys.stderr if args.json else None)
    subprocess.run([sys.executable, "-B", "-m", "pilot.pruefungen.lohn2015.ruecktest.simulation",
                    "--pruefen"], cwd=ROOT, check=True, stdout=sys.stderr if args.json else None)
    subprocess.run([sys.executable, ROOT / "pilot" / "kopplung.py"],
                   check=True, stdout=sys.stderr if args.json else None)
    subprocess.run([sys.executable, ROOT / "pilot" / "pruefungen" / "minijobs.py"],
                   check=True, stdout=sys.stderr if args.json else None)
    bericht = kontext(**unterlagen())
    if args.json:
        bericht["sha256_zuordnung"] = {p: sha256((ROOT / p).read_bytes()).hexdigest()
                                      for p in PFADE.values()}
        print(json.dumps(bericht, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print("Zwei Musterfragen, sieben Programme je Thema. Pilotentscheidung ausstehend.")


if __name__ == "__main__":
    main()
