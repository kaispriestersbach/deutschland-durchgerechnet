import unittest

from programmauftrag.r2.abgleich.tarife import konto, IFO
from programmauftrag.r2.abgleich.transfers import Haushalt
from programmauftrag.r2.abgleich.wohnen import (kiz_zugang, optionen, sechs_monate,
                                                wg_lohn, wohngeld, zuschlag)
from programmauftrag.r2.leistungen.pruefen import tabellen


class Leistungsbeispiele(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tab = tabellen()

    def test_publikationen(self):
        tab = self.tab["leistungsbeispiele"]
        self.assertEqual(len(tab), 40)
        self.assertEqual([z for z in tab if not z["Gleich"]], [])

    def test_erweiterter_zugang(self):
        def status(rest=10000, abzug=10000, sgb=False):
            return kiz_zugang(40000+rest, 20000, 20000, abzug=abzug, sgb_bezug_oder_antrag=sgb)
        self.assertEqual(status(), "erweitert")
        self.assertEqual(status(0), "regulär")
        self.assertEqual(status(10001), "nein")
        self.assertEqual(status(abzug=9999), "nein")
        self.assertEqual(status(sgb=True), "nein")
        self.assertEqual(status(sgb=None), "offen")
        self.assertEqual(status(abzug=None), "offen")
        self.assertEqual(kiz_zugang(0, 0, 0), "nein")

    def test_zeitraum(self):
        for falsch in ((0,)*5, (0,)*7, (0,)*5+(None,), (0,)*5+(-1,)):
            with self.assertRaises(ValueError):
                sechs_monate(falsch)
        h = Haushalt(2, (8,), 80000)
        args = h, 1800000, 0, konto(1800000, 0, 2, 1, "", IFO), "", IFO, 69000
        a = optionen(*args)
        b = optionen(*args, kiz_monate=((0,)*3+(150000,)*3, (0,)*3+(95000,)*3, (0,)*6))
        self.assertEqual(a[:2], b[:2])
        self.assertEqual(a[2], 29700)
        self.assertEqual(b[2], 0)

    def test_vermoegen_nach_zuordnung(self):
        def pruefe(geld, kind, monat=1):
            h = Haushalt(1, (17,), 60000, geld=geld)
            return zuschlag(h, 60000, 0, 0, 29700, (40000,), kindvermoegen=kind, monat=monat)
        self.assertEqual(pruefe(5500000, 0), 11700)
        self.assertEqual(pruefe(5510000, 0), 1700)
        self.assertEqual(pruefe(5510000, 0, 6), 11700)
        self.assertEqual(pruefe(5510000, 1600000), 1700)
        self.assertEqual(pruefe(5511800, 1611800, 2), 0)
        with self.assertRaises(ValueError):
            pruefe(5510000, 5510001)
        with self.assertRaises(ValueError):
            pruefe(5510000, 0, 7)
        with self.assertRaises(ValueError):
            zuschlag(Haushalt(1, (8, 10), 0), 60000, 0, 0, 29700, kindvermoegen=0)

    def test_wohngeld_abzuege(self):
        for i in range(4):
            self.assertEqual(wg_lohn(1323000, 123000, i > 0, i > 1, i > 2), 1200000-i*120000)
        with self.assertRaises(ValueError):
            wg_lohn(1323000, 123000, None)
        h = Haushalt(1, (12, 14), 85000)
        args = h, 1530*1200, 0, konto(1530*1200, 0, 1, 2, "", IFO), "", IFO, 70000
        a, b = [optionen(*args, stufe=6, kindeseinkommen=(34800, 34800),
                         wg_abgaben=(steuer, True, True)) for steuer in (False, True)]
        self.assertEqual(a[1], 37200)
        self.assertGreater(b[1], a[1])
        self.assertEqual(a[::2], b[::2])
        self.assertEqual(wohngeld(4, 122500, 222725, IFO, stufe=7), 69100)

    def test_reformfaelle(self):
        tab = self.tab["gegenproben"]
        self.assertEqual(len(tab), 175)
        self.assertEqual(sum(z["ZEW"] is None for z in tab), 7)
        self.assertEqual({(z["Abb"], z["Partei"], z["Brutto"]): z["Wahl_Effekt_EUR"]
                          for z in tab if z["Wahl_Effekt_EUR"]},
                         {("35", "linke", 20000): -720.48, ("37", "fdp", 40000): -39.96})
