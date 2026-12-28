"""Den 2026-Ausschnitt der Startseite ohne erneute Simulation prüfen oder aktualisieren."""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TABELLE = ROOT / "forschung/simulation/gesamt/lauf7/ergebnisse/jahre.csv"
SEITE = ROOT / "index.html"
PARTEIEN = {"afd": "AfD", "bsw": "BSW", "union": "CDU/CSU", "fdp": "FDP",
            "gruene": "Grüne", "linke": "Die Linke", "spd": "SPD"}
WEGE = ("netto", "schutz", "est")
SPALTEN = ("kern", "ziele")      # vom Programm festgelegt; mit Zielen und Annahmen


def daten():
    ergebnis = {p: {w: {} for w in WEGE} for p in PARTEIEN.values()}
    with TABELLE.open(encoding="utf-8", newline="") as stream:
        for z in csv.DictReader(stream, delimiter=";"):
            weg = z["weg"]
            if z["jahr"] != "2026" or weg not in WEGE:
                continue
            partei = PARTEIEN[z["partei"]]
            werte, spalte = ergebnis[partei][weg], z["spalte"]
            if spalte in werte or float(z["ausfall"]) or abs(float(z["saldo"])) > 1e-6:
                raise ValueError(f"{partei} · {weg} · {spalte} ist doppelt oder unvollständig finanziert")
            werte[spalte] = {k: float(z[k]) for k in ("gewinn", "median")}
    if any(tuple(werte) != SPALTEN for wege in ergebnis.values() for werte in wege.values()):
        raise ValueError("Unvollständiger Vergleich")
    return json.dumps(ergebnis, indent=2, ensure_ascii=False, allow_nan=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    alt = SEITE.read_text(encoding="utf-8")
    marke = '<script type="application/json" id="jahresdaten">'
    if alt.count(marke) != 1:
        raise ValueError("Datenblock der Startseite fehlt oder ist mehrfach vorhanden")
    start = alt.index(marke) + len(marke)
    ende = alt.index("</script>", start)
    neu = alt[:start] + "\n" + daten() + "\n  " + alt[ende:]
    if args.schreiben:
        SEITE.write_text(neu, encoding="utf-8")
    elif alt != neu:
        raise SystemExit("Abweichende Zahlen in index.html. Mit --schreiben aktualisieren.")
    print("Startseite stimmt mit den 42 vollständigen Finanzierungen 2026 aus Lauf 7 überein.")


if __name__ == "__main__":
    main()
