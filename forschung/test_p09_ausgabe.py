import json
import unittest
from fractions import Fraction

from p09.vergleich import ausgabe, bruch


class TestProbelauf(unittest.TestCase):
    def test_vertragspaar(self):
        dump = json.dumps(ausgabe(), default=bruch)
        self.assertEqual(dump, json.dumps(ausgabe(), default=bruch))
        data = json.loads(dump)
        self.assertIs(data["freigabe"], False)
        self.assertEqual(data["zielwoche_ab"], "2026-07-06")
        self.assertEqual(len(data["marktproben"]), 6)
        for key, value in data["varianten"].items():
            if key in {"nachfrage", "gleichgewicht"}:
                self.assertEqual(set(value["differenz"].values()), {None})
                continue
            rows = value["ergebnisse"]
            for row in rows.values():
                self.assertEqual(row["differenz"], row["reform"] - row["basis"])
            self.assertEqual(rows["K1"]["basis"], 300)
            self.assertEqual(rows["K1"]["reform"], 120)
            self.assertEqual(rows["dritte"]["differenz"], 1200)
            self.assertEqual(rows["L1"]["monatsabstand"], 12)
            self.assertEqual(rows["staat"]["differenz"], 0)

    def test_kein_runden_vor_der_ausgabe(self):
        self.assertEqual(bruch(Fraction(-17, 3)), {"zaehler": -17, "nenner": 3})
