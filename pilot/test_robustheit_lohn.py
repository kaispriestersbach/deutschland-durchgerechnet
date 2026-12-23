"""Vergleich der Stapelrechnung mit Q.2 und Q.3 und analytischen Sonderfällen."""
import unittest
from dataclasses import replace
from itertools import product

try:
    import numpy as np
except ModuleNotFoundError as e:
    raise unittest.SkipTest("Für die Rasteranalyse wird NumPy benötigt.") from e

from .pruefungen.lohnmodell.robustheit import (
    Lauf, Panel, Probe, auswerten, q, raster, zerlegung,
)


class TestRobustheit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panels = [Panel(y, [11]) for y in (2015, 2022)]

    def test_originalpfade(self):
        for a in self.panels:
            pool = tuple(a.stellen.values())
            for name in ("Q.2", "Q.3", "termin", "anfang", "eintritt"):
                lauf = Lauf(a, name)
                for i, pid in enumerate(a.gruppe):
                    lose = q.lose(a.jahr, 11, pid, pool)
                    for t, z in enumerate(lauf.m.pfad(a.stellen[pid], lose)):
                        v = lauf.basis[t]
                        self.assertEqual((v.status[i], v.brutto[i]), (z.status, z.job.brutto))
                        if z.job.stelle:
                            self.assertEqual(v.lohn[i], z.job.stelle.lohn)
                            self.assertEqual(v.zeit[i], z.job.stelle.stunden)

    def test_placebo_und_stapelreihenfolge(self):
        for a in self.panels:
            l = Lauf(a, "Q.3")
            x = Probe(grenze=q.WELTEN[a.jahr]["paket"].grenze)
            p = [x, Probe(lohn=False), replace(x, wechsel=True, ausfall=.032)]
            werte = list(auswerten(l, p))
            self.assertEqual(werte[1]["alle"]["mittel"], 0)
            self.assertEqual(werte, list(reversed(list(auswerten(l, p[::-1])))))
            for r in werte:
                self.assertAlmostEqual(r["alle"]["mittel"], r["reform"]-r["basis"])
                self.assertAlmostEqual(sum(r[g]["mittel"]*n for g,n in
                                           zip(("voll","teil","mini"), (335,113,272)))/720,
                                       r["alle"]["mittel"])

    def test_erste_erhoehung(self):
        a = self.panels[1]
        l = Lauf(a, "Q.3")
        p = Probe(grenze=52000, sofort=True, einheitlich=True)
        b, z = next(l.paar([p, replace(p, stunden=0), replace(p, ausfall=1)]))
        voll = (b.status == 0) & (b.lohn < 1200)
        self.assertTrue(voll.any())
        np.testing.assert_array_equal(z.brutto[0, voll], b.brutto[voll])
        np.testing.assert_array_equal(z.brutto[1, voll], np.rint(1200*b.zeit[voll]))
        self.assertFalse(z.brutto[2, voll].any())

    def test_gegenproben(self):
        for a in self.panels:
            l = Lauf(a, "Q.3")
            ref = Probe(grenze=q.WELTEN[a.jahr]["paket"].grenze)
            p = [ref, replace(ref, einmal=True), replace(ref, fortschreiben=False),
                 replace(ref, fortschreiben=False, einmal=True)]
            for _, z in l.paar(p):
                self.assertFalse(z.wiederholt[1].any())
                np.testing.assert_array_equal(z.brutto[2], z.brutto[3])
            self.assertTrue(z.wiederholt[0].any())

    def test_zerlegung(self):
        y = [10+2*a-3*b+4*a*b for a,b in product((-1,1), repeat=2)]
        r = zerlegung(y, ["a", "b"])
        self.assertEqual(r["paare"]["a × b"], 16)
        self.assertEqual(r["faktoren"]["a"]["euro"], 4)
        self.assertEqual(r["faktoren"]["b"]["euro"], -6)
        self.assertAlmostEqual(r["faktoren"]["a"]["gesamt"], 2000/29)
        self.assertAlmostEqual(sum(r["nach_ordnungen"]), 100)
        self.assertEqual(zerlegung([2,2], ["a"])["nach_ordnungen"], [0])
        with self.assertRaises(ValueError):
            zerlegung(y[:3], ["a","b"])

    def test_raster(self):
        a, b = raster(45000), raster(52000)
        self.assertEqual(len(set(a)), 128)
        self.assertEqual([replace(r, grenze=52000) for r in a], b)
