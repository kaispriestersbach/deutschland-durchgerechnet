"""Handwerte, Zeitgrenzen und Sperren des Wohngeld-Rückblicks."""
import json
from unittest import TestCase
from unittest.mock import patch

from pilot.f2 import pruefen as f2


class WohngeldRueckblick(TestCase):
    def setUp(self):
        self.daten = f2.bericht()
        self.proben = self.daten["gegenproben"]

    def test_quellen_und_zeitgrenzen(self):
        alt, neu = self.daten["zeitstand"], self.daten["beobachtung"]
        self.assertEqual(alt["informationsschluss"], "2022-12-31")
        self.assertEqual(alt["pm514"]["stichtag"], "2021-12-31")
        self.assertEqual(neu["veroeffentlicht"], "2024-09-30")
        for spaet in (neu["vorjahr_spaeter_belegt"],
                      dict(alt["pm514"], belegt_am="2023-01-01")):
            with self.assertRaises(ValueError):
                f2.fortschreiben(spaet, neu["werte"], True)
        with self.assertRaises(ValueError):
            f2.fortschreiben(alt["pm514"], {"jahr": 2023}, True)

    def test_fortschreibung(self):
        referenz = self.daten["fortschreibung"]
        for name, erwartet in (
            ("letzter_beleg_2021", [(-578260, "49.27"), (-105, "35.35"),
                                     (-70, "28.34"), (-2911300, "67.44")]),
            ("vorjahr_2022_nur_rueckblick", [(-521725, "44.46"), (-106, "35.69"),
                                              (-70, "28.34"), (-2492100, "57.73")]),
        ):
            self.assertEqual([(x["differenz"], x["betrag_relativ_prozent"])
                              for x in referenz[name].values()], erwartet)

    def test_sonderfaelle(self):
        self.assertIsNone(f2.abstand(10, 0)["betrag_relativ_prozent"])
        self.assertEqual(f2.abstand(0, 10)["betrag_relativ_prozent"], "100.00")
        self.assertEqual(f2.abstand(201, 200)["betrag_relativ_prozent"], "0.50")
        for x in (True, -1, None, "20", 20.0):
            with self.assertRaises(ValueError):
                f2.abstand(x, 100)

    def test_haushaltsarten_und_reform(self):
        self.assertEqual(self.daten["beobachtung"]["arten"]["2023"],
                         {"reine": 1148095, "teil": 25455})
        sim = self.proben["simulation_2023"]
        self.assertEqual(sim["gerundet_minus_bestand"], 826450)
        self.assertEqual(sim["tabelle_minus_bestand"], 846450)
        self.assertEqual(sim["abstand_prozent_der_gerundeten_angabe"], "41.32")
        self.assertEqual(sim["abstand_prozent_des_bestands"], "70.42")
        self.assertIsNone(sim["prognosefehler_bestand"])
        self.assertIsNone(sim["prognosefehler_anspruch"])
        self.assertEqual(self.proben["komponenten_eine_person"],
                         {"heizbetrag_cent": 11040, "klimazuschlag_zur_obergrenze_cent": 1920,
                          "leistungsplus_cent": None})

    def test_haushalt_und_preise(self):
        bund = self.proben["titel_2501_632_01_tsd_euro"]
        self.assertEqual(bund["plan"]["differenz"], 536038)
        self.assertEqual(bund["plan"]["betrag_relativ_prozent"], "22.68")
        self.assertEqual(bund["fehlergewinn_ggue_soll_2022_prozentpunkte"], "39.46")
        self.assertEqual(bund["fortschreibung_ist_2022_nur_rueckblick"]["differenz"], -1321033)
        self.assertEqual(self.proben["in_preisen_von_2022"],
                         {"reine_dezember_euro": "286.40", "ausgaben_jahr_mio_euro": "4076.58"})

    def test_externe_pruefung_verboten(self):
        refs = f2.referenzen()
        refs["zur_validierung"] = True
        with patch.object(f2, "referenzen", return_value=refs), self.assertRaises(ValueError):
            f2.bericht()
        self.assertEqual(self.daten["p10"]["status"], "gesperrt")
        self.assertIsNone(self.daten["p10"]["abstand_zur_toleranz"])

    def test_keine_nachtraegliche_freigabe(self):
        export = json.loads(json.dumps(self.daten))
        self.assertEqual(f2.pruefe(export), self.daten)
        for pfad, wert in [(("kausal",), True), (("freigabe",), 0),
                           (("p10", "regel", "toleranz"), 50),
                           (("gegenproben", "vollzug", "anteil_nichtabruf"), 0),
                           (("gegenproben", "parallel", "kinderzuschlagseffekt"), 0),
                           (("beobachtung", "arten", "2023", "reine"), 1173550)]:
            kopie = json.loads(json.dumps(self.daten))
            ziel = kopie
            for feld in pfad[:-1]:
                ziel = ziel[feld]
            ziel[pfad[-1]] = wert
            with self.assertRaises(ValueError):
                f2.pruefe(kopie)
