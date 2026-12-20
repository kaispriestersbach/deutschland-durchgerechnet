"""Präzision für P07. Nur Planungsrechnung, keine Freigabe oder Stichprobenempfehlung."""

import argparse
import json
from math import ceil, isfinite, sqrt
from pathlib import Path
from statistics import NormalDist


# Zahl der geplanten Anteilsintervalle je Verteilung. E2 und P4 brauchen Klassengrenzen.
STUFEN = {
    "L3": 4, "S1": 11, "S3": 25, "S4": 12, "S5": 5, "A3": 11, "A4": 11,
    "E1": 3, "E2": None, "E3": 5, "E4": 8, "E5": 11, "E6": 11, "K10": 25,
    "P4": None, "G1": 5, "G2": 1, "G3": 3 * 29, "G4": 8, "G5": 11,
    "G6": 11, "V1": 11, "V2": 11,
}


def positiv(x, name):
    if type(x) not in (int, float) or not isfinite(x) or x <= 0:
        raise ValueError(f"{name} muss positiv und endlich sein")


def anzahl_intervalle(blatt, klassen=None):
    kennung = blatt["id"]
    if blatt["planung"] != "Verteilung":
        if klassen is not None:
            raise ValueError("Keine Klassen bei diesem Blatt")
        return 2 if kennung in {"K3", "S6"} else 1
    anzahl = STUFEN[kennung]
    if anzahl is None:
        if type(klassen) is not int or klassen < 2:
            raise ValueError("Klassenzahl und Grenzen vorab festlegen")
        return klassen
    if klassen is not None:
        raise ValueError("Die Stufenzahl ist bereits festgelegt")
    return anzahl


def plan(blatt, *, halbbreite, designeffekt, ruecklauf, streuung=None, delta=None,
         anteil=None, klassen=None, nenner_mittel=None, mittel_halbbreite=None):
    """Eingaben pro Gruppe, unter P04 pro Arm. Anteile sind Bruchteile, keine Prozentpunkte."""
    positiv(halbbreite, "Halbbreite")
    positiv(designeffekt, "Designeffekt")
    positiv(ruecklauf, "Auswertbarer Anteil")
    if ruecklauf > 1:
        raise ValueError("Auswertbarer Anteil höchstens eins")
    typ = blatt["planung"]
    k = anzahl_intervalle(blatt, klassen)
    if typ != "Haupttest" and delta is not None:
        raise ValueError("Delta nur in den beiden Hauptfragen")
    if typ != "Verhältnis" and nenner_mittel is not None:
        raise ValueError("Nenner nur bei Verhältnis")
    if typ != "Anteil" and anteil is not None:
        raise ValueError("Anteil nur bei einer einzelnen Anteilsplanung")
    if blatt["id"] == "S1":
        # Der Mittelwert und alle 11 Antwortanteile sollen gemeinsam erscheinen.
        positiv(mittel_halbbreite, "Halbbreite des S1-Mittels in Punkten")
        k += 1
    elif mittel_halbbreite is not None:
        raise ValueError("Zusätzliche Mittelwertausgabe nur für S1")
    norm = NormalDist()
    z = norm.inv_cdf(1 - 0.05 / (2 * k))
    if typ in {"Anteil", "Verteilung"}:
        if streuung is not None or halbbreite >= 1:
            raise ValueError("Anteilshalbbreite als Bruchteil, keine eigene Streuung")
        p = 0.5 if anteil is None else anteil
        positiv(p, "Anteil")
        if p >= 1 or (k > 1 and p != 0.5):
            raise ValueError("Anteil unter eins, bei mehreren Anteilen maximale Varianz verwenden")
        sigma = sqrt(p * (1 - p))
    elif typ in {"Mittel", "Haupttest", "Verhältnis"}:
        positiv(streuung, "Streuung")
        sigma = streuung
        if typ == "Verhältnis":
            positiv(nenner_mittel, "Mittlerer Nenner")
            sigma = streuung / nenner_mittel
    else:
        raise ValueError("Unbekannte Planungsregel")

    if typ == "Haupttest":
        positiv(delta, "Praktisch relevante Änderung")
        if halbbreite > delta:
            raise ValueError("P04 verlangt eine Halbbreite höchstens gleich Delta")
        z = norm.inv_cdf(1 - 0.025 / 2)
        ziel_se = min(halbbreite / z, delta / (z + norm.inv_cdf(0.80)))
        # Unabhängige, gleich große Arme. Streuung der Veränderung innerhalb eines Arms.
        n = 2 * (sigma / ziel_se) ** 2
    else:
        n = (z * sigma / halbbreite) ** 2
    if blatt["id"] == "S1":
        # Für eine Skala zwischen 0 und 10 liegt die Standardabweichung bei höchstens 5.
        n = max(n, (z * 5 / mittel_halbbreite) ** 2)
    positiv(n, "Rechnerische Fallzahl")
    netto = ceil(n * designeffekt)
    if netto == 0:
        raise ValueError("Fallzahl außerhalb des darstellbaren Bereichs")
    return {
        "id": blatt["id"], "planung": typ, "intervalle": k,
        "arme": 2 if typ == "Haupttest" else 1,
        "niveau_je_intervall": 0.975 if typ == "Haupttest" else 1 - 0.05 / k,
        "standardabweichung": sigma,
        "unabhaengig_je_gruppe": ceil(n), "auswertbar_je_gruppe": netto,
        "start_je_gruppe": ceil(netto / ruecklauf),
        "status": "Näherung, keine Mindestfallzahl freigegeben",
    }


def beispiel(blatt):
    """Einheitenfreie Sensitivitätsproben. Jeder Eingang ist hypothetisch."""
    typ = blatt["planung"]
    eingaben = {"designeffekt": 1, "ruecklauf": 1}
    if typ in {"Mittel", "Verhältnis", "Haupttest"}:
        einheit = "in Einheiten der Streuung"
        eingaben.update(halbbreite=0.1, streuung=1)
        if typ == "Haupttest":
            eingaben.update(delta=0.2, halbbreite=0.2)
            einheit = "in Einheiten der Streuung der Änderung"
        if typ == "Verhältnis":
            eingaben.update(nenner_mittel=1)
            einheit = "in Einheiten der Residualstreuung geteilt durch den mittleren Nenner"
    else:
        einheit = "Anteil je Stufe, 0,05 entspricht fünf Prozentpunkten"
        eingaben.update(halbbreite=0.05)
        if blatt["id"] == "S1":
            eingaben["mittel_halbbreite"] = 0.5
        if blatt["id"] in {"E2", "P4"}:
            eingaben["klassen"] = 5
    return {"beispiel": eingaben, "einheit": einheit, **plan(blatt, **eingaben)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--indikator", help="Kennung aus dem Messkatalog")
    parser.add_argument("--parameter", help="Planungseingaben als JSON-Objekt")
    args = parser.parse_args()
    datei = Path(__file__).with_name("messblaetter.json")
    blaetter = json.loads(datei.read_text(encoding="utf-8"))["messblaetter"]
    if args.indikator:
        blaetter = [x for x in blaetter if x["id"] == args.indikator]
        if not blaetter:
            parser.error("Unbekannte Kennung")
    if args.parameter is not None:
        try:
            args.parameter = json.loads(args.parameter)
        except ValueError as exc:
            parser.error(str(exc))
        if not args.indikator or not isinstance(args.parameter, dict):
            parser.error("Parameter als Objekt mit genau einem Indikator angeben")
        try:
            ausgabe = [{"eingaben": args.parameter, **plan(blaetter[0], **args.parameter)}]
        except (ValueError, TypeError, OverflowError) as exc:
            parser.error(str(exc))
    else:
        ausgabe = [beispiel(x) for x in blaetter]
    print(json.dumps(ausgabe, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
