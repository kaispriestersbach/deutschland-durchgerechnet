"""Offline-Bericht und Sensitivität gegenüber der Höhe der Lohnerhöhung."""
import argparse
import json
from pathlib import Path

from . import budgetursachen as budget, vergleichsgruppen as gruppen

ABSTAENDE = (1, 2, 3, 5, 10)
REGELN = ("projekt", "kiz", "wg", "beide")


def abstaende(daten):
    """Alle überlappenden Paare innerhalb einer Reihe. Endpunkte jeweils auf Cent."""
    ergebnis = {}
    for n in ABSTAENDE:
        reihen = {k: [] for k in REGELN}
        for i, (f, a) in daten.items():
            lohn = f.jobs[0]+1000*n
            if lohn > 350000:
                continue
            g, b = daten[i+n]
            if f._replace(jobs=(lohn,)) != g:
                raise ValueError("Unzulässige Paarung über zwei Reihen")
            def delta(k):
                return budget.cent(b[k]["budget"])-budget.cent(a[k]["budget"])
            extern = delta("extern")
            for k in REGELN:
                reihen[k].append((i, delta(k), extern))
        bilanz = {}
        for k, paare in reihen.items():
            if len(paare) != 4*(265-n):
                raise ValueError("Unvollständige Reihen")
            gegen = [i for i, x, y in paare if x*y < 0]
            bilanz[k] = dict(n=len(paare), gegen=len(gegen), start=gegen,
                             deutlich=sum(x*y < 0 and min(abs(x), abs(y)) > 100 for _, x, y in paare),
                             einseitig_null=sum((x == 0) != (y == 0) for _, x, y in paare))
        ergebnis[10*n] = bilanz
    return ergebnis


def schreiben(ziel):
    daten = budget.raster()
    b = budget.bilanz(daten)
    schritte = abstaende(daten)
    if (b["gegenlaeufig"] != 23 or schritte[10]["projekt"]["start"] != [f["von"] for f in b["faelle"]]
            or b["einzeln"] != dict(wg=2, kiz=17, keine=4)):
        raise ValueError("Ausgangsfälle haben sich geändert")
    # Prüft Plan, Wahl und Ergebnisse auch bei vorhandenen Dateien durch Neuberechnung.
    v = gruppen.laufen(ziel/"vergleich")
    if v["freigabe"] is not False or v["empirisch"] is not None or v["n"] != 10000:
        raise ValueError("Vollständiger Kunstversuch nötig")
    inhalt = dict(faelle=b["faelle"], schritte=schritte, methoden=v["methoden"])
    vorlage = Path(__file__).with_name("gegenproben.html").read_text(encoding="utf-8")
    wert = json.dumps(inhalt, separators=(",", ":"), allow_nan=False).replace("<", r"\u003c")
    (ziel/"Gegenproben.html").write_text(vorlage.replace("/*DATEN*/null", wert), encoding="utf-8")
    (ziel/"lohnschritte.json").write_text(json.dumps(schritte, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ziel", type=Path)
    schreiben(parser.parse_args().ziel)
