"""H2 · Offener Echtstand, getrennte Archivvorlage und künstliche Verfahrensprobe."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.f5 import pruefen as f5
from pilot.f5.h2 import fordere, kennung
from pilot.h2 import archiv
from pilot.h2.auswertung import TESTS

STAND = {
    "forschung/p10/validierung.py": "71b72e5370fc72088854a2d64d186ed33d0599a27805204cf3edcaa30b6de8e6",
    "forschung/p10/matrix.json": "9b2eb53c5819dc4f7f2ed984430e3f0ab22c30489cbcad5dac6c78aea16cb08a",
    "pilot/f5/h2.py": "eb0ac1527fc04b2a212ee85273989787aa8a2ac5fedbd144dc232cc9e1f1fffb",
    "pilot/f5/pruefen.py": "a0b14aa998a5d1d9644c7c2aef411ed6fc3a98f50c08fe7fd6a70ff7fd7b1679",
    "pilot/f5/bestand.json": "5e51c1c14c69aa1836979dd2de24032fff00622efd893b9f9318ae04581107ff",
}


def nachtest(plan, quartale):
    fordere(len(quartale) == 3 and len(set(quartale)) == 3 and
            all(q > max(plan["quartale"]) for q in quartale) and
            quartale == ["2031-Q1", "2031-Q2", "2031-Q3"], "Unzulässige Wiederverwendung")
    return {"kennung": "NEU-1", "status": "Vorschlag, Nutzung und Eignung offen",
            "quartale": quartale, "vorbehalt": "Vor Einsicht gesondert schließen oder neue spätere Ziele wählen.",
            "unbenutzt_bestaetigt": False, "abgegeben": False}


def bericht(zweck="Prüfstand"):
    fordere(zweck == "Prüfstand", "Echte Datenübernahme, Prognoseabgabe und Bewertung sind gesperrt")
    for k, sha in STAND.items():
        f5.lesen(k, sha)
    f = f5.bericht()
    h = f["h2"]
    p = h["plan"]
    matrix = json.loads(f5.lesen("forschung/p10/matrix.json", STAND["forschung/p10/matrix.json"]))
    grenzen = {t["id"]: t for t in matrix["tests"] if t["id"] in TESTS}
    fordere(f["matrix"]["H2"]["freigabe"] is False and p == matrix["prognose"]
            and p["abgegeben"] is False and h["externer_zeitbeleg"] is None
            and set(grenzen) == set(TESTS) and all(t["freigabe"] is False and
            t["mindestdifferenz"] is t["toleranz"] is None for t in grenzen.values()),
            "F5 oder P10 neu prüfen")
    sha = {**STAND, **{f"pilot/h2/{k}.py": sha256((ROOT / "pilot/h2" / (k+".py")).read_bytes()).hexdigest()
                       for k in ("pruefen", "archiv", "auswertung")}}
    return {"fassung": "H2.1", "stand": "2026-12-20", "sha256": sha,
            "quelle": "https://genesis.destatis.de/datenbank/online/statistic/62361/table/62361-0013",
            "h2": h, "grenzen": grenzen, "stufen": {k: "ausstehend" for k in archiv.STUFEN},
            "nachtest": nachtest(p, ["2031-Q1", "2031-Q2", "2031-Q3"]),
            "sperren": ["Methodenwechsel 2022 und Indexbasis vor Einsatz prüfen.",
                        "Originalstand und unabhängige Zeitbestätigung fehlen.",
                        "P10-Grenzen, Nutzungsrecht, Fachprüfung und Beschluss offen.",
                        "Keine Erstbeobachtungen oder Revisionen für die Zielzellen."],
            "prognose_abgegeben": False, "reale_auswertung": None, "freigabe": False}


def pruefe(daten):
    fordere(kennung(daten) == kennung(bericht()), "Abweichung oder fremdes Ausgabefeld")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    option = parser.add_mutually_exclusive_group()
    option.add_argument("--json", action="store_true", help="Echtstand ohne Testwerte")
    option.add_argument("--vorlage", type=Path, help="Leere Formulare in einem neuen Verzeichnis")
    option.add_argument("--probe", type=Path, help="Ausschließlich künstliche Archivprobe")
    option.add_argument("--weiter", type=Path, help="Nur die Probe um eine Stufe ergänzen")
    option.add_argument("--vergleich", type=Path, help="Vorlage oder Probe exakt prüfen")
    parser.add_argument("--bis", choices=archiv.STUFEN, help="Letzte Stufe für --probe")
    parser.add_argument("--erwartet", help="Separat notierte letzte SHA-256 für --vergleich")
    args = parser.parse_args()
    if args.erwartet is not None and not args.vergleich:
        parser.error("--erwartet nur zusammen mit --vergleich")
    if args.bis and not args.probe:
        parser.error("--bis nur zusammen mit --probe")
    try:
        d = pruefe(bericht())
        if args.probe:
            d = archiv.anlegen(d, args.probe, "probe", args.bis or "revision")
        elif args.vorlage:
            d = archiv.anlegen(d, args.vorlage, "vorlage", "revision")
        elif args.weiter:
            d = archiv.weiter(d, args.weiter)
        elif args.vergleich:
            d = archiv.abgleich(d, args.vergleich, args.erwartet)
        elif not args.json:
            print("H2 · Neun Zielzellen offen. Keine Abgabe, keine Bewertung, keine Freigabe.")
            return
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    except (OSError, ValueError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
