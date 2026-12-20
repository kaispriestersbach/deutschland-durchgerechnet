"""Lokale Sichtung und getrennte Schlichtung zu A2 und C2."""
import argparse
import json
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pilot.programmpruefung.sichtung import (
    abgleich, extern, fordere, kennung, lesen, originaldateien, schreiben, unterlagen,
    vorlage, zeit,
)

SPRUCHE = ("urteil", "begruendung", "fundstelle", "gegenstimme", "folgen")


def schlichtung(differenzen, belege):
    return {"fassung": 1, "rolle": "D", "kuerzel": None, "abgegeben_am": None,
            "originale_sha256": belege, "faelle": {
                key: dict(fall, spruch=dict.fromkeys(SPRUCHE)) for key, fall in differenzen.items()}}


def pruefe_d(d, erwartet, a, b):
    fordere(erwartet["faelle"], "Kein Streitfall vorliegend")
    fordere(isinstance(d, dict) and set(d) == set(erwartet) and type(d["fassung"]) is int
            and d["fassung"] == 1 and d["rolle"] == "D" and d["originale_sha256"] == erwartet["originale_sha256"]
            and isinstance(d["faelle"], dict) and d["faelle"].keys() == erwartet["faelle"].keys(),
            "Schlichtung passt nicht zum Stand der beiden Sichtungen")
    fordere(kennung(d["kuerzel"]) not in {kennung(x["kuerzel"]) for x in (a, b)},
            "D muss von A und B verschieden sein")
    fordere(zeit(d["abgegeben_am"]) >= max(zeit(x["abgegeben_am"]) for x in (a, b)),
            "Schlichtung vor Abgabe")
    status = {}
    for key, fall in d["faelle"].items():
        fordere(isinstance(fall, dict) and "spruch" in fall, "Spruch fehlt")
        soll = dict(erwartet["faelle"][key], spruch=fall["spruch"])
        fordere(json.dumps(fall, ensure_ascii=False, sort_keys=True, allow_nan=False)
                == json.dumps(soll, ensure_ascii=False, sort_keys=True, allow_nan=False),
                "Ursprüngliche Lesarten verändert")
        s = fall["spruch"]
        fordere(isinstance(s, dict) and set(s) == set(SPRUCHE), "Befundfelder prüfen")
        if all(v is None for v in s.values()):
            continue
        fordere(all(isinstance(v, str) and v.strip() for v in s.values())
                and s["urteil"] in ("A", "B", "ungeklärt"), f"Unvollständige Schlichtung · {key}")
        status[key] = "ungeklärt" if s["urteil"] == "ungeklärt" else "Spruch vorgelegt"
    return status


def auswertung(teil, stimmen, zusatz=None, entscheid=None, auftrag=None, a2_spruch=None):
    belege = {}

    def paar_laden(art, pfade):
        daten = []
        for rolle, pfad in zip("AB", pfade):
            eintrag, belege[f"{art}-{rolle}"] = lesen(pfad)
            daten.append(eintrag)
        return daten

    erste = paar_laden(teil, stimmen)
    uebernommen = {}
    frueher = None
    if a2_spruch is not None:
        fordere(teil == "a2" and zusatz, "Früherer Spruch nur bei Erweiterung um Wohnen")
        x, y, alt = abgleich(*erste, teil)
        original, digest = lesen(a2_spruch)
        uebernommen = pruefe_d(original, schlichtung(alt, belege), x, y)
        frueher = zeit(original["abgegeben_am"])
        belege["D-a2"] = digest
    letzte = paar_laden("wohnen", zusatz) if zusatz else None
    a, b, delta = abgleich(*erste, teil, letzte)
    status = {k: "ungeklärt" if k in delta else "formal gleich" for k in a["felder"]}
    status.update(uebernommen)
    rest = {k: v for k, v in delta.items() if status[k] == "ungeklärt"}
    d = schlichtung(rest, belege)
    if auftrag is not None:
        fordere(rest and entscheid is None, "Kein offener Auftrag für D")
        schreiben(auftrag, d)
    if entscheid is not None:
        original, digest = lesen(entscheid)
        status.update(pruefe_d(original, d, a, b))
        fordere(frueher is None or zeit(original["abgegeben_am"]) >= frueher,
                "Neuer Spruch liegt vor dem früheren")
        belege["D"] = digest
    return {"stimmen_je_rolle": len(status), "noch_nicht_geprüft": 21 - len(status),
            "dateien_sha256": belege, "felder": status,
            "abweichungen": {k: v["abweichungen"] for k, v in delta.items()},
            "ungeklärt": [k for k, v in status.items() if v == "ungeklärt"],
            "unabhaengigkeit_bestaetigt": False, "freigegeben": [], "saldovergleich": False}


def exportieren(ziel):
    unterlagen()
    ziel = extern(ziel)
    ziel.mkdir(mode=0o700, exist_ok=False)
    for rolle in "AB":
        (ziel / rolle).mkdir(mode=0o700)
        for teil in ("a2", "wohnen"):
            schreiben(ziel / rolle / (teil + ".json"), vorlage(rolle, teil))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modus = parser.add_mutually_exclusive_group(required=True)
    modus.add_argument("--vorlagen", type=Path)
    modus.add_argument("--originale", type=Path)
    modus.add_argument("--a2", type=Path, nargs=2, metavar=("A", "B"))
    modus.add_argument("--gesamt", type=Path, nargs=2, metavar=("A", "B"))
    parser.add_argument("--wohnen", type=Path, nargs=2, metavar=("A", "B"))
    parser.add_argument("--spruch-a2", type=Path)
    wahl = parser.add_mutually_exclusive_group()
    wahl.add_argument("--auftrag-d", type=Path)
    wahl.add_argument("--spruch", type=Path)
    args = parser.parse_args()
    if args.wohnen and not args.a2:
        parser.error("--wohnen ergänzt nur --a2")
    if args.spruch_a2 and not args.wohnen:
        parser.error("--spruch-a2 setzt --a2 und --wohnen voraus")
    if (args.auftrag_d or args.spruch) and not (args.a2 or args.gesamt):
        parser.error("D setzt zwei Abgaben voraus")
    if args.vorlagen:
        exportieren(args.vorlagen)
        return
    if args.originale:
        bericht = {"originale_sha256": originaldateien(args.originale), "erstverfügbarkeit": None}
    else:
        bericht = auswertung("a2" if args.a2 else "gesamt", args.a2 or args.gesamt,
                            args.wohnen, args.spruch, args.auftrag_d, args.spruch_a2)
    print(json.dumps(bericht, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        # Keine Eingaben, Passagen oder Personenkürzel aus Fehlermeldungen ausgeben.
        fehler = str(exc) if isinstance(exc, ValueError) and str(exc).startswith("C2 · ") else "Datei oder Eingabe prüfen"
        sys.exit(fehler)
