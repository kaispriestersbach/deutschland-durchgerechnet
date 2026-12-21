"""Offline-Bericht aus ausschließlich künstlichen Verläufen erzeugen."""
import argparse
import csv
import json
from pathlib import Path

from .gruppen import gruppenversuch
from .vergleich import praezision
from .robustheit import vergleich
from .versuch import versuch, wiederholen


def ausgeben(ziel, daten):
    ziel.write_text(json.dumps(daten, ensure_ascii=False, default=float, indent=2) + "\n",
                    encoding="utf-8")


def export(ordner, ergebnis, pfade, ids):
    ordner.mkdir(parents=True, exist_ok=True)
    ausgeben(ordner / "Bericht.json", ergebnis)
    with (ordner / "Kunstverlaeufe.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["kunst_id", "betroffen_B", "pfad", "monat", "brutto_cent",
                         "stunden", "jobs", "hauptbetrieb", "hauptform"])
        betroffen = set(ids)
        for k, pfad in pfade.items():
            for i, reihe in pfad.items():
                for m, zustand in zip(ergebnis["monate"], reihe):
                    writer.writerow([i, int(i in betroffen), k, m, *zustand])
    # Kleine, deterministische Auswahl für die lokale Ansicht.
    beispiele = []
    for ereignis, test in (
        ("Stundenreaktion", lambda x, y: x[-1][1] > y[-1][1] > 0),
        ("Austritt", lambda x, y: x[-1][2] and not y[-1][2]),
        ("Wiedereinstieg", lambda x, y: y[-1][2] and any(not z[2] for z in y)),
        ("Zweiter Job", lambda x, y: y[-1][2] == 2),
        ("Betriebswechsel", lambda x, y: y[-1][2] and y[-1][3] != y[11][3]),
    ):
        for i in ids:
            if (all(x["id"] != i for x in beispiele)
                    and test(pfade["ohne"][i], pfade["reaktion"][i])):
                beispiele.append(dict(titel=ereignis, id=i, reihen={k: v[i] for k, v in pfade.items()}))
                break
    html = Path(__file__).with_name("ansicht.html").read_text(encoding="utf-8")
    daten = json.dumps([ergebnis, beispiele], ensure_ascii=False, default=float)
    (ordner / "Simulation.html").write_text(html.replace("/*DATEN*/", daten), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=2015)
    parser.add_argument("--regionen", type=int, default=24)
    art = parser.add_mutually_exclusive_group()
    art.add_argument("--voll", action="store_true", help="Zusätzliche Monte-Carlo-Prüfungen")
    art.add_argument("--gruppen", action="store_true", help="Grundlauf und Gruppenwirkungen")
    art.add_argument("--haushalte", action="store_true", help="Grundlauf, Gruppen und Haushaltsbudgets")
    art.add_argument("--recht", action="store_true", help="Haushalte mit historischen Standardfällen")
    art.add_argument("--pruefen", action="store_true", help="Kleine Gegenprobe ohne Dateien")
    parser.add_argument("--ausgabe", type=Path, default=Path("output/forschung/lohnlabor"))
    args = parser.parse_args()
    if args.pruefen:
        g = gruppenversuch(2015, 2, 2, mit_haushalten=True, mit_recht=True)
        h = g["haushalte"]
        if g["recht"]["freigabe"] or h["freigabe"] or h["varianten"]["hoch_stunden"]["ein_elternteil"]["pfade"][
                "anhebung"]["weniger_prozent"]:
            raise ArithmeticError("Haushaltsrechnung oder Freigabesperre prüfen")
        if g["n"] != 96 or g["gruppen"]["alle_0"]["familien"]["abstand_cent"]["50-50"]["mittel"]:
            raise ArithmeticError("Gruppengröße oder Gleichheitsprobe verletzt")
        e, _, _ = versuch(2015, 3, 99)
        kontrolle = vergleich(2015, 3, 3)["versuche"]
        if kontrolle["bruch"]["2500"]["monat"]["bias_cent"] >= 0:
            raise ArithmeticError("Ungleiche Krise muss im festen Kunstfall sichtbar bleiben")
        if (e["freigabe"] or e["empirisch"] is not None or e["ausfall"]["kontrast_cent"] is not None
                or e["betroffen"] != 90 or e["gegenproben_cent"]["vorzeichenwechsel"]["kontrast"] != -1000):
            raise ArithmeticError("F1 · Kunstprobe oder Sperre prüfen")
        print("F1 · Erwerbsbiografien und sechs künstliche Gegenproben geprüft.")
        return
    e, pfade, ids = versuch(args.seed, args.regionen)
    if args.voll or args.gruppen or args.haushalte or args.recht:
        e["gruppenversuch"] = gruppenversuch(
            args.seed, args.regionen, mit_haushalten=args.voll or args.haushalte or args.recht,
            mit_recht=args.voll or args.recht)
    if args.voll:
        e["robustheit"] = vergleich(args.seed, args.regionen)
        e["wiederholung"] = wiederholen(args.seed, args.regionen)
        e["praezision"] = [praezision(args.seed, args.regionen, ziehungen=9999, gemeinsam=g)
                            for g in (0, 1200)]
    export(args.ausgabe, e, pfade, ids)
    print(f"Nur Kunstfälle · {e['n']} Personen · {len(ids)} betroffen · keine empirische Freigabe")
    print(args.ausgabe / "Simulation.html")


if __name__ == "__main__":
    main()
