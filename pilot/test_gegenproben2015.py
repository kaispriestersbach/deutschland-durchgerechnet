from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import gegenproben as g


class Gegenproben(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = g.budget.raster()
        cls.tabelle = g.abstaende(cls.daten)

    def test_schrittweiten_ueber_alle_reihen(self):
        for euro, n, gegen, gross, null in [(10, 1056, 23, 8, 7), (20, 1052, 7, 2, 6),
                                           (30, 1048, 12, 4, 8), (50, 1040, 0, 0, 6),
                                           (100, 1020, 1, 0, 4)]:
            p = self.tabelle[euro]["projekt"]
            self.assertEqual((p["n"], p["gegen"], p["deutlich"], p["einseitig_null"]),
                             (n, gegen, gross, null))

    def test_regelwechsel_auch_ausserhalb_der_23(self):
        zeile = self.tabelle[10]
        self.assertEqual([zeile[k]["gegen"] for k in g.REGELN], [23, 7, 22, 0])
        self.assertEqual(zeile["beide"]["einseitig_null"], 7)
        for k, neu in [("wg", {10879}), ("kiz", {12725, 12727})]:
            self.assertEqual(set(zeile[k]["start"])-set(zeile["projekt"]["start"]), neu)

    def test_unpassende_paarung(self):
        daten = self.daten.copy()
        daten[10592] = daten[12730]
        with self.assertRaises(ValueError):
            g.abstaende(daten)
