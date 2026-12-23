"""Rechentest der Fallstudie und getrennte Kontrolle der öffentlichen Orientierung."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ORT = Path(__file__).resolve().parent
ROOT = ORT.parents[1]
if not __package__:
    sys.path.insert(0, str(ORT.parent))

from machbarkeit.evs2023.pruefen import pruefen as pruefe_evs
from machbarkeit.studie import kunstfaelle, probe, verteilung
from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes


def pruefen():
    pruefe_evs()
    pfad = ORT.parent / "programmauftrag/r2/ergebnisse/quellen.csv"
    with pfad.open(encoding="utf-8") as quelle:
        regeln = [z for z in csv.DictReader(quelle, delimiter=";") if z["Regel"] == "spd-29.4"]
    fordere(len(regeln) == 1 and regeln[0]["Textteil"] == "spd-024-013" and
            regeln[0]["Wert"] == "5" and regeln[0]["Einheit"] == "Prozent",
            "Auslegung erneut prüfen")
    evs = json.loads((ORT / "evs.json").read_text(encoding="utf-8"))
    fordere(len(evs["dezile"]) == 10 and abs(sum(evs["dezile"])/10-evs["insgesamt"]) <= 1
            and evs["begünstigter_teil"] is None, "Warengruppe oder Rundung prüfen")
    faelle = kunstfaelle()
    for achsen in [("dezil",), ("typ",), ("dezil", "typ")]:
        zellen = dict(verteilung(faelle, achsen))
        fordere(sum(z["gewicht"] for z in zellen.values()) == 4, "Fallgewicht fehlt")
    zeilen = [z for q in (0, 5000, 10000) for z in probe(faelle, q)]
    fordere(csv_bytes(zeilen) == (ORT / "kunstfaelle.csv").read_bytes(), "Fallrechnung weicht ab")
    print("0.3.1 · Neun synthetische Rechnungen geprüft. EVS-Sammelposten separat. Hochrechnung gesperrt.")


def fehlende_daten(root=ROOT):
    fehler = []
    for zeile in (ORT / "M1.sha256").read_text(encoding="utf-8").splitlines():
        soll, name = zeile.split("  ", 1)
        pfad = root / name
        if not pfad.is_file() or pfad.resolve() != pfad or sha256(pfad.read_bytes()).hexdigest() != soll:
            fehler.append(name)
    return fehler


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mit-m1", action="store_true", help="Zusätzlich den lokalen M.1-Stand verlangen")
    args = parser.parse_args()
    pruefen()
    if args.mit_m1:
        fehlt = fehlende_daten()
        if fehlt:
            sys.exit("M.1 unvollständig oder abweichend. Lauf- und Referenztests in pilot.test_mobilitaet gesperrt.\n" + "\n".join(fehlt))
        subprocess.run([sys.executable, "-B", "-m", "unittest", "pilot.test_mobilitaet"],
                       cwd=ROOT, check=True)
    else:
        print("Kurzprüfung ohne M.1. Für den eingefrorenen Lohnstand zusätzlich --mit-m1 ausführen.")
