import unittest

from q27 import bericht, pruefe_quotient, unsicherheit


class Stichtag(unittest.TestCase):
    def test_tabellen(self):
        werte = bericht()
        for gruppe in ("Mütter", "Väter"):
            self.assertIsNone(werte[gruppe]["parameter"])
            self.assertTrue(werte[gruppe]["quotient"]["vereinbar"])
        self.assertEqual(werte["Väter"]["teilnahme_lokal_95_punkte"], [-0.2063, 0.6483])
        self.assertEqual(werte["Mütter"]["berechtigung_95_punkte"], [0.0096, 0.1664])

    def test_quotient(self):
        self.assertIsNone(pruefe_quotient("0.088", "0.000", "0.528"))
        self.assertFalse(pruefe_quotient("0.088", "0.167", "0.540")["vereinbar"])
        self.assertTrue(pruefe_quotient("-0.010", "0.050", "-0.200")["vereinbar"])

    def test_unbrauchbarer_fehler(self):
        for wert in ("0", "-1", "NaN"):
            with self.assertRaises(ValueError):
                unsicherheit(("0.038", wert))
