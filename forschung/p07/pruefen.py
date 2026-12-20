"""Prüft die Messpläne und bestehende Sperren von P07 lokal."""

import argparse
import json
from pathlib import Path

if __package__:
    from .planung import STUFEN, beispiel
    from .diagnose import diagnose
else:
    from planung import STUFEN, beispiel
    from diagnose import diagnose


HIER = Path(__file__).resolve().parent
REIHEN = {"L": 4, "K": 10, "S": 7, "R": 7, "Z": 8, "A": 4,
          "P": 4, "E": 6, "G": 6, "V": 2}


def lade(pfad):
    return json.loads((HIER / pfad).read_text(encoding="utf-8"))


def fordere(ok, grund):
    if not ok:
        raise ValueError(grund)


def textfelder(eintrag, namen, kontext):
    for name in namen.split():
        wert = eintrag.get(name)
        fordere(isinstance(wert, str) and wert.strip(), f"{kontext} ohne {name}")


def pruefe(katalog, register, p03, p04):
    blaetter = katalog["messblaetter"]
    erwartet = {f"{gruppe}{i}" for gruppe, n in REIHEN.items() for i in range(1, n + 1)}
    ids = {x["id"] for x in blaetter}
    fordere(len(ids) == len(blaetter) and ids == erwartet, "Katalog unvollständig oder fremde Kennung")
    fordere(len({x["name"] for x in blaetter}) == len(ids), "Dimensionen getrennt benennen")
    start = {x["id"]: x for x in register["indikatoren"]}
    fordere(start.keys() <= ids, "Register erweitert, Messblätter nachführen")
    neu = p04["fassungen"][-1]
    fordere(neu["fassung"] == katalog["p04_fassung"], "Neue P04-Fassung abgleichen")
    textfelder(katalog["fallzahlregeln"], "Haupttest Mittel Anteil Verteilung Verhältnis", "Fallzahl")
    textfelder(katalog["ausfallcodes"], "A B S Z", "Ausfallcode")
    for profil in ("Beleg", "Zeit", "Item", "Skala"):
        textfelder(katalog["pruefprofile"].get(profil, {}), "gruppe sprache modus ausfall", profil)

    fordere({x["id"] for x in blaetter if x["planung"] == "Verteilung"} == STUFEN.keys(),
            "Klassierung und Katalog müssen dieselben Verteilungen abdecken")

    for x in blaetter:
        key = x["id"]
        textfelder(x, "name bereich profil grundgesamtheit nenner zeitraum messwert formel "
                   "richtung untergruppen messfehler referenz ausfall planung", key)
        fordere(x["profil"] in {"Beleg", "Zeit", "Item", "Skala"} and
                x["ausfall"] in {"A", "B", "S", "Z"} and
                x["planung"] in {"Haupttest", "Mittel", "Anteil", "Verteilung", "Verhältnis"}, f"{key} ohne passende Prüfregel")
        fordere(x.get("vergleich") == x.get("wirkung") == "gesperrt",
                f"{key} ohne Nachweis für Vergleich oder Wirkung")
        fordere("mindestfallzahl" in x and x["mindestfallzahl"] is None,
                f"{key} hat keine belegte Mindestfallzahl")
        verweise = {d["id"] for d in p03["felder"] if d["indikator"] == key}
        fordere(set(x["p03"]) == verweise and (key not in start or verweise),
                f"{key} mit abweichenden P03-Verweisen")
        if key in start:
            fordere(all(x.get(k) == start[key][k] for k in ("name", "einheit", "skala", "horizont")),
                    f"{key} weicht vom Register ab")
        fordere((key in {"L1", "K1"}) == (x["planung"] == "Haupttest"),
                f"{key} verletzt P04-Hauptfragen")
        if key in {"L1", "K1"}:
            protokoll = neu["protokolle"][key]
            fordere(x["skala"] == protokoll["einheit"] and
                    x["horizont"] == str(protokoll["horizont_monate"]) + " Monate" and
                    x["mindestfallzahl"] == protokoll["mindestfallzahl"], f"{key} weicht von P04 ab")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--indikator", help="Messblatt mit Prüfregeln ausgeben")
    args = parser.parse_args()
    katalog = lade("messblaetter.json")
    p03 = lade("../p03/katalog.json")
    pruefe(katalog, lade("../register.json"), p03, lade("../p04/versionen.json"))
    blaetter = katalog["messblaetter"]
    proben = {x["id"]: beispiel(x) for x in blaetter}
    diagnose(lade("beispiel.json"))
    if args.indikator:
        x = next((b for b in blaetter if b["id"] == args.indikator), None)
        if not x:
            parser.error("Unbekannte Kennung")
        bericht = dict(x, pruefung=katalog["pruefprofile"][x["profil"]],
                       kuenstliche_rechenprobe=proben[x["id"]],
                       ausfallregel={k: katalog["ausfallcodes"][k] for k in ("A", x["ausfall"])},
                       fallzahlregel=katalog["fallzahlregeln"][x["planung"]],
                       datenluecken=[d["luecke"] for d in p03["felder"] if d["id"] in x["p03"]])
        print(json.dumps(bericht, ensure_ascii=False, indent=2))
    else:
        print(f"P07 · {len(blaetter)} Messblätter geprüft. Vergleiche und Wirkungen gesperrt.")


if __name__ == "__main__":
    main()
