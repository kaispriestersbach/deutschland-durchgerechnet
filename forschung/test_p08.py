"""Prüft die beiden Umsetzungsblätter zusammen mit den Messregeln von P04."""

import unittest

from p04.messung import wochenluecke
from p08.pruefen import pruefe_daten
from test_pruefungen import lade


class TestUmsetzung(unittest.TestCase):
    def setUp(self):
        self.daten = lade("p08/umsetzung.json")
        self.register = lade("register.json")
        self.lohn = self.daten["faelle"]["L1"]
        self.kita = self.daten["faelle"]["K1"]

    def test_gleiche_messzeitpunkte(self):
        plaene = lade("p04/versionen.json")["fassungen"][-1]["protokolle"]
        for key, fall in self.daten["faelle"].items():
            self.assertEqual(fall["horizont_monate"], plaene[key]["horizont_monate"])

    def test_gleiche_luecken_trotz_verschiedener_rechenwege(self):
        bedarf = [[self.kita["beispiel"]["bedarf"]]] * 5 + [[], []]
        for name, minuten in [("voll", 0), ("verzoegert", 300), ("begrenzt", 120)]:
            v = self.kita["varianten"][name]
            woche = [[fenster] for fenster in v["fenster"]] + [[], []]
            self.assertEqual(wochenluecke(bedarf, woche), (minuten, minuten))
            self.assertEqual(v["luecke_minuten"], minuten)

    def test_kein_erfundener_satz(self):
        for ziel in self.lohn["programm"]:
            if ziel["art"] == "Verfahrensziel":
                ziel["cent_pro_stunde"] = 1500
        with self.assertRaisesRegex(ValueError, "Verfahrensziel"):
            pruefe_daten(self.daten, self.register)

    def test_kein_erfundener_stundenplan(self):
        self.kita["programm"][0]["fenster"] = [480, 900]
        with self.assertRaisesRegex(ValueError, "Öffnungszeiten"):
            pruefe_daten(self.daten, self.register)

    def test_einigung_ist_keine_festsetzung(self):
        self.lohn["varianten"]["einigung"]["cent_pro_stunde"] = 1500
        with self.assertRaisesRegex(ValueError, "Festlegung"):
            pruefe_daten(self.daten, self.register)

    def test_spaetere_information(self):
        self.kita["varianten"]["einigung"]["unterzeichnet"] = "2025-02-22"
        with self.assertRaisesRegex(ValueError, "Einigung"):
            pruefe_daten(self.daten, self.register)

    def test_mehrlohn_und_rueckstand(self):
        self.lohn["varianten"]["begrenzt"]["rueckstand_cent"] = 0
        with self.assertRaisesRegex(ValueError, "Abrechnung"):
            pruefe_daten(self.daten, self.register)

    def test_gescheitertes_vorhaben_bleibt_im_nenner(self):
        test = self.daten["historischer_test"]
        test["faelle"] = [f for f in test["faelle"] if f["rechtsakt"] != "gescheitert"]
        with self.assertRaisesRegex(ValueError, "Kontrastfälle"):
            pruefe_daten(self.daten, self.register)
