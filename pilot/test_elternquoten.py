from decimal import Decimal
from unittest import TestCase
from unittest.mock import patch

from pilot.elternquoten import T3, bericht, zeile


class Mikrozensus(TestCase):
    def test_nenner(self):
        for rolle, wert in (("Mutter", "53.217"), ("Vater", "7.871")):
            produkt = zeile("3 bis unter 6 Jahre", rolle)["teilzeit_unter_allen"]
            self.assertEqual(produkt["prozent"], wert)
            lo, hi = map(Decimal, produkt["nur_druckrundung"])
            self.assertTrue(lo < Decimal(wert) < hi)
        self.assertEqual(zeile("3 bis unter 6 Jahre", "Mutter")["teilzeit_unter_allen"]
                         ["nur_druckrundung"], ["53.144", "53.29"])

    def test_altersgrenzen(self):
        b = bericht()
        self.assertFalse(any(b[k] for k in ("kalibrierung", "hochrechnung", "unabhaengige_validierung")))
        offen = [z for z in b["referenzen"] if not z["teilzeit_unter_allen"]]
        self.assertEqual(len(b["referenzen"]), 18)
        self.assertEqual(len(offen), 8)
        self.assertTrue(all(z["grund"] for z in offen))
        self.assertIsNone(zeile("unter 3 Jahren", "Vater")["erwerb_zehntelprozent"])

    def test_widerspruch(self):
        with patch.dict(T3, {"Insgesamt": (325, 675, 923, 76)}), self.assertRaises(ValueError):
            zeile("Insgesamt", "Vater")
        with self.assertRaises(ValueError):
            zeile("0 bis 6 Jahre", "Mutter")
