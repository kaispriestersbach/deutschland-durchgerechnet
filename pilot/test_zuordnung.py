"""Fachliche Übergaben zwischen A1, A2 und der Datengrundlage."""
import unittest
from pruefen import kontext, unterlagen


class Zuordnung(unittest.TestCase):
    def setUp(self):
        self.daten = unterlagen()

    def test_zeitliche_abgrenzung(self):
        self.daten["register"]["informationsschluss"] = "2025-02-23"
        with self.assertRaisesRegex(ValueError, "Informationsstände"):
            kontext(**self.daten)

    def test_doppelte_fundstelle(self):
        felder = self.daten["register"]["felder"]
        felder[-1] = felder[0]
        with self.assertRaisesRegex(ValueError, "Auswahl"):
            kontext(**self.daten)

    def test_kein_automatischer_start(self):
        self.daten["entscheidung"]["pilotfreigabe"] = True
        with self.assertRaisesRegex(ValueError, "Entscheidung"):
            kontext(**self.daten)

    def test_monat_ist_kein_jahreswert(self):
        self.daten["soll"]["L1"]["monat"] = "2026"
        with self.assertRaisesRegex(ValueError, "Zeiträume"):
            kontext(**self.daten)

    def test_zuordnung_ist_keine_schaetzung(self):
        bericht = kontext(**self.daten)
        for ziel, fragen in bericht["zuordnung"].items():
            self.assertEqual(len(fragen["programmfelder"]), 7)
            self.assertIn(ziel + ("-SOEP" if ziel == "L1" else "-KIBS"), fragen["datenbedarf"])
            self.assertIsNone(fragen["empirischer_wert"])

    def test_fehlende_welle(self):
        del self.daten["felderplan"]["felder"]["K1-KIBS"]
        with self.assertRaisesRegex(ValueError, "P03"):
            kontext(**self.daten)

    def test_wellenjahr_ersetzt_kein_veroeffentlichungsdatum(self):
        self.daten["katalog"]["quellen"]["SOEP"]["historisch"] = "vorher"
        with self.assertRaisesRegex(ValueError, "Zeitbezug"):
            kontext(**self.daten)
