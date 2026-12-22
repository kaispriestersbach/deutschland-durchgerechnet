import csv
from fractions import Fraction
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import exposition as e, stoergrenzen as g


def gruppen(luecken):
    return {k: dict(vorstand="2013-01-31", gesamt=10000, exponiert=x, unbekannt=f)
            for k, x, f in zip(e.GRUPPEN, g.BEISPIEL, luecken)}


class Exposition(TestCase):
    def test_beide_ausgangsmonate(self):
        with TemporaryDirectory() as tmp:
            d = e.laufen(Path(tmp))
            self.assertEqual(d, e.laufen(Path(tmp)))
            self.assertEqual(len(d["grenzen_offen"]), 14)
            self.assertEqual(len(d["belege_bis_2014"]), 9)
            self.assertFalse(d["freigabe"])
            for b in e.BASIS:
                z = list(csv.DictReader(e.auftrag(b).splitlines(), delimiter="\t"))
                self.assertEqual(len({(x["gruppe"], x["id"]) for x in z}), 56)
                for x in z:
                    self.assertIsNone(x.get(None))
                    self.assertEqual(x["kanalgrenze_cent"], "")
                    self.assertLessEqual(x["vorstand_strikt_vor"], x["datum"])
                    self.assertLess(x["vorstand_strikt_vor"], b)
                    self.assertTrue(x["quelle"].startswith("https://"))

    def test_exakte_anteile(self):
        x = e.grenzen(gruppen([0]*4), e.BASIS[0], "2015-03-04", 5000)
        self.assertEqual(x["gleich_cent"], g.radius(g.BEISPIEL, 5000, True))
        self.assertEqual(x["verschieden_cent"], g.radius(g.BEISPIEL, 5000, False))

    def test_extreme_aller_zuordnungen(self):
        f = (3101, 5555, 999, 3000)
        x = e.grenzen(gruppen(f), e.BASIS[0], "2013-06-01", 37)
        werte = [Fraction(a-b-c+d, 10000) for a, b, c, d in
                 product(*[(p, p+l) for p, l in zip(g.BEISPIEL, f)])]
        self.assertEqual(x["kontrast"], [str(min(werte)), str(max(werte))])
        self.assertTrue(x["gleich_cent"]-1 < max(map(abs, werte))*37 <= x["gleich_cent"])

    def test_sperren(self):
        z = gruppen([1]*4)
        self.assertIsNone(e.grenzen(z, e.BASIS[0], "2014-06-01", None)["gleich_cent"])
        for feld, wert in (("gesamt", 0), ("unbekannt", -1), ("exponiert", 10000),
                           ("gesamt", True), ("vorstand", "2013-09-01"), ("lohn", 9)):
            with self.assertRaises(ValueError):
                e.grenzen(dict(z, markt1_ziel=dict(z["markt1_ziel"], **{feld: wert})),
                          e.BASIS[0], "2014-06-01", 5000)
        with self.assertRaises(ValueError):
            e.grenzen(z, e.BASIS[0], "2013-01-15", 5000)
