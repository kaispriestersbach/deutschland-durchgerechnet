"""Zahlen und Verweise der öffentlichen Projektseite gegen die Tabellen von Lauf 7."""
import csv
import json
import re
import unittest
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
ERGEBNIS = WURZEL/"forschung/simulation/gesamt/lauf7/ergebnisse"
PARTEIEN = {"AfD": "afd", "BSW": "bsw", "CDU/CSU": "union", "FDP": "fdp",
            "Grüne": "gruene", "Die Linke": "linke", "SPD": "spd"}
WEGE = ("netto", "schutz", "est")
SPALTEN = ("kern", "ziele")


def lesen(name):
    with open(ERGEBNIS/(name+".csv"), encoding="utf-8", newline="") as f:
        return [z for z in csv.DictReader(f, delimiter=";") if z["jahr"] == "2026"]


class Projektseite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (WURZEL/"index.html").read_text(encoding="utf-8")
        block = re.findall(r'<script type="application/json" id="jahresdaten">(.*?)</script>', cls.html, re.S)
        assert len(block) == 1
        cls.daten = json.loads(block[0])
        cls.gruppen = lesen("gruppen")

    def test_werte(self):
        self.assertEqual(list(self.daten), list(PARTEIEN))
        gesamt = [z for z in self.gruppen if z["gruppe"] == "Gesamt"]
        for zeilen in (lesen("jahre"), gesamt):
            tabelle = {(z["partei"], z["weg"], z["spalte"]): z for z in zeilen}
            self.assertEqual(len(zeilen), 7*3*2)
            self.assertEqual(len(tabelle), len(zeilen))
            for name, p in PARTEIEN.items():
                self.assertEqual(tuple(self.daten[name]), WEGE)
                for w in WEGE:
                    self.assertEqual(tuple(self.daten[name][w]), SPALTEN)
                    for s in SPALTEN:
                        soll = {k: float(tabelle[p, w, s][k]) for k in ("gewinn", "median")}
                        self.assertEqual(self.daten[name][w][s], soll, (name, w, s))

    def test_vorzeichenwechsel_der_zehntel(self):
        anzahl = {}
        for s in SPALTEN:
            werte = {}
            for z in self.gruppen:
                if z["spalte"] == s and re.fullmatch(r"D\d+", z["gruppe"]):
                    werte.setdefault((z["partei"], z["gruppe"]), []).append(float(z["nach"]))
            self.assertEqual({len(v) for v in werte.values()}, {len(WEGE)})
            self.assertEqual(len(werte), 70)
            anzahl[s] = sum(min(v) < 0 < max(v) for v in werte.values())
        for datei in ("index.html", "README.md"):
            text = (WURZEL/datei).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"(\d+) von 70", text),
                             [str(anzahl[s]) for s in SPALTEN], datei)

    def test_verweise(self):
        ziele = re.findall(r'href="https://github\.com/kaispriestersbach/deutschland-durchgerechnet'
                           r'/blob/([^/"]+)/([^"#]+)', self.html)
        gesamt = [(stand, pfad) for stand, pfad in ziele if "/simulation/gesamt/" in pfad]
        self.assertEqual(len({stand for stand, _ in gesamt}), 1)
        self.assertGreaterEqual(sum("/lauf7/" in pfad for _, pfad in gesamt), 5)
        for _, pfad in ziele:
            self.assertTrue((WURZEL/pfad).is_file(), pfad)


if __name__ == "__main__":
    unittest.main()
