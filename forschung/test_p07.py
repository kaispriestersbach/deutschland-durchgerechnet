"""Synthetische Messwerte und Sperren für P07."""

import unittest

from p07.messung import entbehrung, orientierung, personenzeit, tageskonto
from p07.pruefen import pruefe
from test_pruefungen import lade


class TestZeit(unittest.TestCase):
    def test_grossmutter_und_geschwister(self):
        alt = {"Großmutter": [(840, 900), (855, 900)], "Mutter": [(900, 960)]}
        neu = {"Großmutter": [], "Mutter": [(900, 960)]}
        self.assertEqual(personenzeit(alt, neu), {"Großmutter": 60, "Mutter": 0})

    def test_wechsel_und_unbekannte_tage(self):
        alt = {"A": [(30, 60)], "B": [], "C": None}
        neu = {"A": [], "B": [(30, 60)], "C": [], "D": [(0, 60)]}
        self.assertEqual(personenzeit(alt, neu), {"A": 30, "B": -30, "C": None, "D": None})

    def test_tagesbudget(self):
        tag = {"Z1": [(240, 720)], "Z2": [(210, 240)], "Z3": [(720, 780)],
               "Z4": [(960, 1440)], "Z5": [(780, 960)], "Z6": [(0, 210)]}
        self.assertEqual(sum(tageskonto(tag).values()), 1440)
        for wert in ([(720, 960)], [], None, [(780, 1441)]):
            with self.subTest(wert=wert), self.assertRaises(ValueError):
                tageskonto(dict(tag, Z5=wert))
        with self.assertRaises(ValueError):
            tageskonto(dict(tag, Z7=[(720, 780)]))


class TestMesswerte(unittest.TestCase):
    def test_sieben_von_dreizehn(self):
        self.assertTrue(entbehrung([True] * 7 + [None] * 6))
        self.assertFalse(entbehrung([False] * 7 + [None] * 6))
        self.assertIsNone(entbehrung([False] * 6 + [True] * 6 + [None]))
        for kriterien in ([False] * 12, [1] * 13, [False] * 14):
            with self.assertRaises(ValueError):
                entbehrung(kriterien)

    def test_planung(self):
        self.assertEqual(orientierung(0.05, 0.5), 385)
        for wert in (0, -1, True, None, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                orientierung(wert, 0.5)


class TestKatalog(unittest.TestCase):
    def setUp(self):
        self.katalog = lade("p07/messblaetter.json")
        self.blaetter = self.katalog["messblaetter"]
        self.register = lade("register.json")
        self.daten = lade("p03/katalog.json")
        self.protokoll = lade("p04/versionen.json")

    def check(self):
        pruefe(self.katalog, self.register, self.daten, self.protokoll)

    def test_startfassung(self):
        self.check()

    def test_offene_freigaben(self):
        for feld, wert in (("vergleich", "frei"), ("wirkung", "frei"), ("mindestfallzahl", 30),
                           ("planung", "Mittel"), ("p03", []), ("ausfall", "?"),
                           ("nenner", " "), ("horizont", "6 Monate")):
            alt = self.blaetter[0][feld]
            self.blaetter[0][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                self.check()
            self.blaetter[0][feld] = alt

    def test_dimension_ersetzt(self):
        self.blaetter[-1]["id"] = "Gesamtnote"
        with self.assertRaises(ValueError):
            self.check()

    def test_sprache_und_modus(self):
        profil = self.katalog["pruefprofile"]["Item"]
        for feld in ("sprache", "modus", "gruppe", "ausfall"):
            wert = profil.pop(feld)
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                self.check()
            profil[feld] = wert

    def test_geaenderter_zeitpunkt(self):
        self.protokoll["fassungen"][-1]["protokolle"]["K1"]["horizont_monate"] = 12
        with self.assertRaises(ValueError):
            self.check()
