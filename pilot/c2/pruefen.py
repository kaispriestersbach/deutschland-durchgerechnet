"""C2 · Technische Abdeckung der 21 Entwürfe. Kein Pfad erteilt Freigaben."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PFADE = {
    "pilot/c2/varianten.json": "61650709685425f36ac2977e412d9147239de70d94abb82d926613d90e4b12b3",
    "pilot/a2/register.json": "d6c71880f62ac3097ba8d7c0c4c7fb4060e9c98b305db62b9e36cc93d49c2a32",
    "forschung/p12/entscheidung.json": "6773e50ee45ad71197c3a4f2f0b50d7fd7bb39f32416266f9b169e3c8fad61b0",
}
KLASSEN = ("berechenbar", "teilweise berechenbar", "offen")
THEMEN = ("arbeit", "familie", "wohnen")


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"C2 · {grund}")


def eindeutig(paare):
    daten = dict(paare)
    fordere(len(paare) == len(daten), "Doppelter Schlüssel")
    return daten


def lesen(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"), object_pairs_hook=eindeutig)


def lade():
    return lesen(HERE / "varianten.json")


def register():
    return lesen(HERE.parent / "a2/register.json")


def einstufung(regel, name=None):
    """Nur die Regelmerkmale entscheiden. Kein Name ist ein Eingangsmerkmal."""
    wert = regel["cent_pro_stunde"]
    teil = regel["teilwerte"]
    if wert is not None:
        fordere(regel["code"] in ("bestimmt", "auslegungsbedürftig") and regel["thema"] == "arbeit"
                and type(wert) is int and wert > 0, "Verfahrensziel oder unzulässiger Betrag")
    if teil:
        fordere(regel["code"] == "bestimmt" and
                ((regel["thema"] == "familie" and set(teil) == {"unter_drei", "ab_drei"})
                 or (regel["thema"] == "wohnen" and set(teil) == {"monate"})),
                "Unzulässige Teilregel")
    # Keine der vorliegenden Regeln erfüllt sämtliche Voraussetzungen einer Rechnung.
    klasse = "teilweise berechenbar" if wert is not None or teil else "offen"
    return {"code": regel["code"], "abdeckung": klasse, "cent_pro_stunde": wert,
            "teilwerte": teil, "freigabe": False}


def gegenprobe(regel, namen, bewerte=einstufung):
    anonym = bewerte(regel, None)
    for name in namen:
        fordere(bewerte(regel, name) == anonym, "Parteiname beeinflusst Einstufung")
    return anonym


def pruefe(daten):
    a2 = register()
    p12 = lesen(ROOT / "forschung/p12/entscheidung.json")
    fordere(a2["stimmen"] == [] and a2["pilotbeschluss"] is p12["pilotfreigabe"] is False
            and p12["startbeschluss"] is None, "A2 oder P12 neu bewerten")
    fordere(daten["informationsschluss"] == a2["informationsschluss"] == "2025-02-22",
            "Historischer Informationsstand")
    namen = [p["name"] for p in a2["programme"].values()]
    offen = {f"{p}-{thema}" for p in a2["programme"] for thema in THEMEN}
    fordere(len(offen) == 21 and set(daten["felder"]) == offen, "21 eindeutige Programmfelder erforderlich")
    ergebnis = {}
    for feld in a2["felder"]:
        key = feld["id"]
        fordere(key in offen, "Unbekanntes oder doppeltes Feld")
        offen.remove(key)
        eintrag = daten["felder"][key]
        fordere(eintrag["finanzierung"] == "offen" and eintrag["dissens"] == "ungeprüft"
                and eintrag["freigabe"] is False, f"{key} · offener Prüfstand")
        varianten = eintrag["varianten"]
        fordere([v["art"] for v in varianten] == ["programmbefund", "prüfannahme"]
                and all(v["beschreibung"].strip() for v in varianten), f"{key} · Varianten trennen")
        quelle, annahme = varianten
        fordere(annahme["cent_pro_stunde"] is None and not annahme["teilwerte"],
                f"{key} · keine erfundenen Zahlen")
        regel = {"thema": feld["thema"], "code": eintrag["code"],
                 "cent_pro_stunde": quelle["cent_pro_stunde"], "teilwerte": quelle["teilwerte"]}
        ergebnis[key] = gegenprobe(regel, namen)
        teil = {k: v for k, v in feld.get("teilregel", {}).items() if k in ("unter_drei", "ab_drei", "monate")}
        soll = None if feld["betrag"] is None else feld["betrag"] * 100
        fordere(regel["code"] == feld["status"] and teil == regel["teilwerte"]
                and regel["cent_pro_stunde"] == soll, f"{key} · Abweichung vom Programmregister")
    fordere(not offen, "A2 unvollständig")
    fordere(json.dumps(daten, sort_keys=True) == json.dumps(lade(), sort_keys=True),
            "Änderung separat datieren")
    for datei, erwartet in PFADE.items():
        fordere(sha256((ROOT / datei).read_bytes()).hexdigest() == erwartet, f"Fassung prüfen · {datei}")
    return ergebnis


def abdeckung(daten):
    ergebnis = pruefe(daten)
    programme = {name: dict.fromkeys(KLASSEN, 0) for name in register()["programme"]}
    themen = {name: dict.fromkeys(KLASSEN, 0) for name in THEMEN}
    gesamt = dict.fromkeys(KLASSEN, 0)
    for key, regel in ergebnis.items():
        p, t = key.split("-")
        for zeile in (programme[p], themen[t], gesamt):
            zeile[regel["abdeckung"]] += 1
    return {"programme": programme, "themen": themen, "gesamt": gesamt}


def freigabe(daten, feld, zweck="regel"):
    fordere(feld in daten["felder"], "Unbekanntes Programmfeld")
    fordere(zweck in ("regel", "historisch", "saldo"), "Unbekannter Zweck")
    if daten["felder"][feld]["dissens"] == "ungeklärt":
        raise ValueError("C2 · ungeklärter Widerspruch sperrt die Regel")
    pruefe(daten)
    if zweck == "saldo":
        raise ValueError("C2 · wesentliche Finanzierung offen, Saldovergleich gesperrt")
    if zweck == "historisch":
        raise ValueError("C2 · Erstverfügbarkeit der PDF-Fassung nicht belegt")
    raise ValueError("C2 · unabhängige Bewertungen und Freigabe fehlen")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modus = parser.add_mutually_exclusive_group()
    modus.add_argument("--bogen", choices=("A", "B"))
    modus.add_argument("--vergleich", type=Path, nargs=2, metavar=("A", "B"))
    modus.add_argument("--felder", action="store_true")
    args = parser.parse_args()
    daten = lade()
    ausgabe = pruefe(daten)
    if args.bogen or args.vergleich:
        if __package__:
            from .bogen import bogen, vergleich
        else:
            sys.path.insert(0, str(HERE.parent))
            from c2.bogen import bogen, vergleich
        ausgabe = bogen(args.bogen) if args.bogen else vergleich(*map(lesen, args.vergleich))
    elif not args.felder:
        ausgabe = {"entwurf": abdeckung(daten), "menschliche_voten": 0,
                   "freigegebene_felder": 0, "saldovergleich": False}
    print(json.dumps(ausgabe, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
