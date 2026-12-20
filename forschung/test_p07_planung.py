"""Planungs- und Ausfalldiagnostik ganz ohne Zugriff auf geschützte Daten."""

import unittest

from p07.diagnose import ausfall, diagnose
from p07.planung import beispiel, plan
from test_pruefungen import lade


class TestPlanung(unittest.TestCase):
    def setUp(self):
        katalog = lade("p07/messblaetter.json")
        self.blaetter = {b["id"]: b for b in katalog["messblaetter"]}
        self.basis = dict(halbbreite=0.05, ruecklauf=1, designeffekt=1)

    def test_jede_karte_hat_eine_rechenprobe(self):
        for key, blatt in self.blaetter.items():
            with self.subTest(key=key):
                probe = beispiel(blatt)
                self.assertIn("keine Mindestfallzahl", probe["status"])
                self.assertIsNone(blatt["mindestfallzahl"])
                self.assertGreater(probe["start_je_gruppe"], 0)

    def test_sieben_prozent_gerundet(self):
        ergebnis = plan(self.blaetter["S7"], anteil=0.069, halbbreite=0.01,
                        designeffekt=1.5, ruecklauf=0.8)
        self.assertAlmostEqual(ergebnis["niveau_je_intervall"], 0.95)
        self.assertEqual(ergebnis["unabhaengig_je_gruppe"], 2468)
        self.assertEqual(ergebnis["auswertbar_je_gruppe"], 3702)
        self.assertEqual(ergebnis["start_je_gruppe"], 4628)

    def test_gemeinsame_intervalle(self):
        self.assertEqual(plan(self.blaetter["S7"], **self.basis)["start_je_gruppe"], 385)
        self.assertEqual(plan(self.blaetter["S6"], **self.basis)["start_je_gruppe"], 503)
        self.assertEqual(beispiel(self.blaetter["S1"])["intervalle"], 12)
        enger = plan(self.blaetter["S1"], mittel_halbbreite=0.2, **self.basis)
        self.assertGreater(enger["start_je_gruppe"], 821)
        self.assertEqual(beispiel(self.blaetter["G3"])["intervalle"], 87)

    def test_beide_haupttests_je_arm(self):
        for key in ("L1", "K1"):
            probe = beispiel(self.blaetter[key])
            self.assertEqual(probe["arme"], 2)
            self.assertAlmostEqual(probe["niveau_je_intervall"], 0.975)
            self.assertEqual(probe["start_je_gruppe"], 476)
            enger = plan(self.blaetter[key], streuung=1, delta=0.2, **self.basis)
            self.assertGreater(enger["start_je_gruppe"], 476)

    def test_verhaeltnis(self):
        kennung = self.blaetter["P3"]
        a = plan(kennung, streuung=2, nenner_mittel=4, **self.basis)
        b = plan(kennung, streuung=1, nenner_mittel=2, **self.basis)
        self.assertEqual(a["start_je_gruppe"], b["start_je_gruppe"])
        self.assertEqual(a["start_je_gruppe"], 385)

    def test_unbelegte_eingaben_abweisen(self):
        for key, extras in [("S7", {"anteil": 1}), ("S7", {"halbbreite": 5}),
                            ("S1", {}), ("E2", {}), ("E2", {"klassen": 1}),
                            ("S6", {"anteil": 0.1}), ("L1", {"streuung": 1}),
                            ("K1", {"streuung": 1, "delta": 0.04}),
                            ("P3", {"streuung": 1, "nenner_mittel": 0}),
                            ("S2", {"streuung": True}), ("S7", {"ruecklauf": 0}),
                            ("K4", {"streuung": float("inf")}), ("S7", {"ruecklauf": 1.1}),
                            ("S7", {"designeffekt": 0}), ("G2", {"delta": 0.1})]:
            with self.subTest(key=key, extras=extras), self.assertRaises(ValueError):
                plan(self.blaetter[key], **dict(self.basis, **extras))


class TestDiagnose(unittest.TestCase):
    def setUp(self):
        self.daten = lade("p07/beispiel.json")

    def test_grenzen_und_ausfall(self):
        d = diagnose(self.daten)
        a = d["zellen"][0]
        self.assertEqual(a["nicht_erreicht"], 2)
        self.assertEqual(a["ohne_gueltige_antwort"], 1)
        self.assertEqual(a["grenzen"], [0.3, 0.6])
        self.assertEqual(a["anteil_antwortende"], 3 / 7)
        self.assertIn("gesperrt", d["status"])
        self.assertEqual(d["nur_eine_stufe"], ["welle"])
        self.assertEqual(len(d["nicht_geliefert"]), 2)
        self.assertIsNone(d["zellen"][-1]["grenzen"])
        self.assertEqual(d["zellen"][-2]["grenzen"], [0, 1])

    def test_nur_eine_achse_variieren(self):
        paare = diagnose(self.daten)["gegenueberstellungen"]
        self.assertEqual(len(paare), 12)
        self.assertEqual({x["achse"] for x in paare}, {"gruppe", "modus", "sprache"})
        gruppe = next(x for x in paare if x["achse"] == "gruppe" and
                      x["sprache"] == "X" and x["modus"] == "Papier")
        self.assertTrue(gruppe["null_moeglich"])
        self.assertAlmostEqual(gruppe["grenzen_differenz"][0], -0.2)
        self.assertAlmostEqual(gruppe["grenzen_differenz"][1], 0.1)
        self.assertAlmostEqual(gruppe["ausfall_differenz"], 0.3)
        for achse in ("modus", "sprache"):
            self.assertTrue(any(x["achse"] == achse and "hindernis" in x for x in paare))

    def test_wellenvergleich(self):
        self.daten["raster"]["welle"].append("2")
        self.daten["zellen"].append(dict(self.daten["zellen"][0], welle="2", positiv=7))
        paare = diagnose(self.daten)["gegenueberstellungen"]
        wellen = [x for x in paare if x["achse"] == "welle" and "hindernis" not in x]
        self.assertEqual(len(wellen), 1)
        self.assertFalse(wellen[0]["null_moeglich"])

    def test_widerspruechliche_zaehler(self):
        for k, v in (("positiv", 8), ("erreicht", 11), ("positiv", -1),
                     ("gueltig", True), ("erreicht", 0), ("gueltig", 3.5)):
            with self.subTest(k=k, v=v), self.assertRaises(ValueError):
                ausfall(dict(self.daten["zellen"][0], **{k: v}))

    def test_rasterfehler(self):
        self.daten["zellen"].append(dict(self.daten["zellen"][0]))
        with self.assertRaisesRegex(ValueError, "Doppelte"):
            diagnose(self.daten)
        self.daten["zellen"][-1]["sprache"] = "unbekannt"
        with self.assertRaisesRegex(ValueError, "außerhalb"):
            diagnose(self.daten)
