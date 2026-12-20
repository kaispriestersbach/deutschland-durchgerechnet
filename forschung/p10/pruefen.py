"""P10 · Struktur und numerische Gegenproben, ohne empirische Freigaben."""

import json
from pathlib import Path
import sys

HIER = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HIER.parent))

from p04.messung import monatsbrutto, wochenluecke
from p09.modell import vergleich
from p09.vergleich import ausgabe
from p10.validierung import fordere, verfuegbar, zahl


TECHNIK = {"GELD", "ZEIT", "BILANZ", "BESTAND", "STICHTAG"}
FORSCHUNG = set(("STRUKTUR WOHNEN L15 L22J L22O KITA PLACEBO TREND SELEKTION "
                 "AUSSTRAHLUNG TRANSFER MAE BIAS DECKUNG BREITE KORRELATION "
                 "STRUKTURMODELL PRIOR SZENARIO").split())


def lade(pfad):
    return json.loads((HIER.parent / pfad).read_text(encoding="utf-8"))


def pruefe(matrix):
    fordere(matrix["fassung"] == 1 and matrix["freigabe"] is False
            and matrix["p05"] == "offen", "Design oder Evidenzstatus verändert")
    protokoll = lade("p04/versionen.json")["fassungen"][-1]
    vertrag = lade("p09/vertrag.json")
    fordere(protokoll["fassung"] == matrix["p04_fassung"] == 1 and
            matrix["p09_paar"] == vertrag["paar"] and
            matrix["p09_fassung"] == vertrag["fassung"] == 1, "Abhängige Fassung verändert")
    ids = {x["id"] for x in matrix["tests"]}
    fordere(ids == TECHNIK | FORSCHUNG and len(ids) == len(matrix["tests"]),
            "Fehlende oder doppelte Prüfung")
    for x in matrix["tests"]:
        key = x["id"]
        for feld in ("ziel", "informationsstand", "pruefdaten", "referenz",
                     "fehlermass", "einheit", "sperrregel"):
            fordere(isinstance(x.get(feld), str) and x[feld].strip(), f"{key} ohne {feld}")
        fordere(x["freigabe"] is False, f"{key} unerlaubte Freigabe")
        technisch = key in TECHNIK
        fordere(x["art"] == ("Rechenprobe" if technisch else "Forschungsplan"),
                f"{key} unzulässig umgedeutet")
        for feld in ("mindestdifferenz", "toleranz"):
            fordere(feld in x, f"{key} ohne {feld}")
            wert = x[feld]
            fordere((zahl(wert) and wert == 0) if technisch else wert is None,
                    f"{key} nicht belegte Grenze")
    p = matrix["prognose"]
    fordere(p["tabelle"] == "62361-0013" and p["abgegeben"] is False and
            p["gruppen"] == ["Vollzeit", "Teilzeit", "Geringfügige Beschäftigung"] and
            p["quartale"] == ["2029-Q1", "2029-Q2", "2029-Q3"] and p["niveau"] == 0.9,
            "Geänderte Prognosespezifikation")
    fordere([p[k] for k in ("informationsschluss", "abgabe", "pruefstichtag", "revision")]
            == ["2028-11-30", "2028-12-15", "2030-03-31", "2030-09-30"],
            "Termine weichen von Fassung 1 ab")


def gegenprobe(paar):
    soll = {"L1": (135000, 150000), "K1": (300, 120), "dritte": (0, 1200),
            "netto_plaetze": (0, 8), "offen": (20, 8), "zuschuss": (0, 120000),
            "restetat": (120000, 0), "staat": (-120000, -120000), "bilanz": (0, 0)}
    for modus in ("einfach", "bestand", "odd"):
        werte = paar["varianten"][modus]["ergebnisse"]
        for name, (a, b) in soll.items():
            x = werte[name]
            fordere((x["basis"], x["reform"], x["differenz"]) == (a, b, b - a),
                    f"Handwert {modus} {name} verfehlt")
    for modus in ("nachfrage", "gleichgewicht"):
        fordere(all(x is None for x in paar["varianten"][modus]["differenz"].values()),
                "Unbelegte Makrowirkung")
    markt = {(x["reserve"], x["annahme"]): x["werte"]["marktmenge"]["wert"]
             for x in paar["marktproben"]}
    fordere(markt == {(r, m): 0 if m == "statisch" else r for r in (4, 12)
                     for m in ("statisch", "nachfrage", "gleichgewicht")}, "Andere Marktstruktur")


def rechenproben():
    gegenprobe(ausgabe())
    v = lade("p09/vertrag.json")
    v["regeln"]["reform"] = v["regeln"]["basis"].copy()
    for modus in ("einfach", "bestand", "odd"):
        fordere(all(x == 0 for x in vergleich(v, modus).values()), "Leerer Eingriff nicht null")
    fordere(monatsbrutto([120000, 15000], vollstaendig=True) == 135000 and
            monatsbrutto([], vollstaendig=True, ohne_verdienst=True) == 0 and
            monatsbrutto([120000, None], vollstaendig=False) is None, "Belegstatus")
    bedarf = [[(480, 900)]] * 5 + [[], []]
    angebot = [[(420, 840)]] * 5 + [[], []]
    angebot[2] = None
    fordere(wochenluecke(bedarf, angebot) == (240, 660), "Unbekannter Mittwoch")
    fordere([verfuegbar(d, v["informationsschluss"]) for d in ("2025-02-22", "2025-02-23", None)]
            == [True, False, False], "Historischer Informationsstand")


if __name__ == "__main__":
    pruefe(lade("p10/matrix.json"))
    rechenproben()
    print(f"P10 · {len(TECHNIK)} technische Prüfungen bestanden, "
          f"{len(FORSCHUNG)} empirische Prüfaufträge ohne Freigabe.")
