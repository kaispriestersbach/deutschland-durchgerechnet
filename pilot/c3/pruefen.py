"""C3 · Statische Vergleichsdaten mit B1, B3 und unabhängigen Sollwerten abgleichen."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.a1.pruefen import eindeutig, gleich
from pilot.b1.pruefen import pruefe as muster
from pilot.c3.daten import REPO, bericht


DATEI = Path(__file__).with_name("daten.json")


def lade():
    return json.loads(DATEI.read_text(encoding="utf-8"), object_pairs_hook=eindeutig)


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"C3 · {grund}")


def pruefe(daten):
    fordere(gleich(daten, bericht()), "Anzeige weicht von der Neuberechnung ab")
    b1 = muster()
    fordere(daten["kontext"]["monat"] == b1["L1"]["monat"]
            and daten["kontext"]["woche"] == b1["K1"]["montag"]
            and daten["kontext"]["stichtag"] == "2025-02-22",
            "Veränderte Bezugsperiode")
    lohn = {v["bezahlte_minuten"] // 60: v["brutto_cent"] for v in b1["L1"]["varianten"]}
    kita = {v["id"]: v for v in b1["K1"]["varianten"]}
    # Handwerte in Stunden. A mit Schließung ist eine zusätzliche C3-Variante.
    soll = {("Basis", False): (25, 25, 10), ("A", False): (35, 30, 5),
            ("A", True): (28, 24, 11), ("B", False): (35, 35, 0), ("B", True): (28, 28, 7)}
    anker = {("Basis", False): "basis", ("A", False): "frueher",
             ("B", False): "laenger", ("B", True): "schliessung"}
    erwartet = {(paket, std, zu) for paket in ("A", "B") for std in lohn for zu in (True, False)}
    varianten = daten["varianten"]
    fordere(len(varianten) == len(erwartet) == 20
            and {(z["paket"], z["stunden"], z["geschlossen"]) for z in varianten} == erwartet,
            "Unvollständige Varianten")
    for z in [daten["basis"], *varianten]:
        key = z["paket"], z["geschlossen"]
        cent = b1["L1"]["basis"]["brutto_cent"] if z["paket"] == "Basis" else lohn[z["stunden"]]
        fordere((z["brutto_cent"], z["differenz_cent"]) == (cent, cent - 135000), "Monatslohn")
        stunden = soll[key]
        werte = tuple(z[k + "_minuten"] for k in ("offen", "passend", "luecke"))
        fordere(werte == tuple(60 * t for t in stunden), "Zeitbilanz")
        if key in anker:
            zeile = kita[anker[key]]
            fordere(werte == (zeile["offen"], zeile["passend"], zeile["luecke"]), "B1-Zuordnung")
        fordere(z["hilfe_minuten"] == werte[2] and
                z["entlastung_minuten"] == z["gewinn_minuten"] == 600 - werte[2],
                "Doppelte oder fehlende Entlastung")
    for k in daten["kennzahlen"] + daten["luecken"]:
        fordere(k["url"].startswith(REPO), "Fundstelle ohne Versionsbindung")
        pfad, ort = k["url"][len(REPO):].split("?plain=1#L")
        start, ende = map(int, ort.split("-L"))
        zeilen = (ROOT / pfad).read_text(encoding="utf-8").splitlines()
        fordere(0 < start <= ende <= len(zeilen), "Unbekannte Zeilenangabe")
    fordere(all(k["wert"] is None and k["grund"] and k["naechster_schritt"]
                for k in daten["luecken"]), "Offener Wert ohne Prüfschritt")
    return daten


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="Geprüfte daten.json neu erzeugen")
    args = parser.parse_args()
    if args.schreiben:
        neu = pruefe(bericht())
        DATEI.write_text(json.dumps(neu, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                         encoding="utf-8")
    pruefe(lade())
    print("C3 · Basis und 20 Varianten geprüft. Studien bleiben getrennt vom Modellhaushalt.")
