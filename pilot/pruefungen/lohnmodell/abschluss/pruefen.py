"""Leseprüfung der eingefrorenen Fassung. Keine Modellimporte oder Neuberechnung."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

ORT = Path(__file__).resolve().parent
ROOT = ORT.parents[3]
ERG = ROOT / "output/forschung/lohnkern"


def check(ok, text):
    if not ok:
        raise ValueError(text)


def bestand(name):
    seen = set()
    for line in (ORT / name).read_text(encoding="utf-8").splitlines():
        soll, pfad = line.split("  ", 1)
        p = ROOT / pfad
        check(pfad not in seen and p.is_file() and not p.is_symlink(), pfad)
        check(sha256(p.read_bytes()).hexdigest() == soll, "Abweichung " + pfad)
        seen.add(pfad)
    check(seen, "Leere Prüfliste")
    print(name, len(seen), "Dateien unverändert")


def tabellen():
    d = json.loads((ERG / "Stufen.json").read_bytes())
    check(d["fassung"] == "Q.4" and d["starts"] == [11,23,37,53,67,79,97,109], "Plan")
    with (ERG / "Stufen.csv").open(encoding="utf-8-sig",newline="") as f:
        csv_werte = list(csv.DictReader(f, delimiter=";"))
    i = 0
    for jahr, soll in (("2015",[22.82,24.63,27.31,31.53]), ("2022",[17.17,17.22,17.29,17.43])):
        j = d["jahre"][jahr]
        b = j["beispiele"]
        check(j["n"] == 720 and b["placebo"]["alle"]["mittel"] == 0, jahr)
        reihen = list(b.items())
        for dauer, euro in zip(("1","3","6","12"),soll):
            bsp = b[dauer]
            check(round(bsp["alle"]["mittel"],2) == euro, "Berichtswert")
            check(bsp["ereignisse"]["unter"]["plan"]["mindestens_zwei"] == 0, "Doppelplan")
            check(len(bsp["monate"]) == 13 and abs(sum(x["euro"] for x in bsp["monate"][:12])
                  - bsp["erstes_jahr"]) < 1e-8, "Jahressumme")
            z = j["raster"][dauer]
            a = z["zellen"]
            check(len(a) == len({tuple(x["probe"].items()) for x in a}) == 64, "Raster")
            neg = [x for x in a if x["alle"]["mittel"] < 0]
            check(len(neg) == z["negativ"] and
                  sum(x["probe"]["ausfall"] == 0 for x in neg) == z["negativ_ohne"], "Vorzeichen")
            reihen.extend(("Raster",x) for x in a)
        for name, x in reihen:
            r = csv_werte[i]
            i += 1
            wert = x["alle"]["mittel"]
            check((r["Jahr"],r["Reihe"]) == (jahr,name), "Reihenfolge")
            check(abs(float(r["T+12 €"].replace(",","."))-wert) < 1e-6, "CSV")
            check(len(x["alle"]["starts"]) == 8 and abs(mean(x["alle"]["starts"])-wert)<1e-8,
                  "Zufallsfolgen")
            check(abs(x["reform"]-x["basis"]-wert)<1e-8, "Gegenwelt")
            check(abs(sum(x[k]["mittel"]*n for k,n in
                      zip(("voll","teil","mini"), (335,113,272)))/720-wert)<1e-8, "Gruppen")
    check(i == len(csv_werte) == 542, "Tabellenumfang")
    print(i, "Tabellenzeilen geprüft")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ergebnisse",action="store_true",help="Lokale Ergebnisdateien zusätzlich prüfen")
    args = parser.parse_args()
    bestand("Bericht.sha256")
    bestand("Stand.sha256")
    if args.ergebnisse:
        bestand("Ausgaben.sha256")
        tabellen()
