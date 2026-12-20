"""F1 · Rechenproben an veröffentlichten, getrennt zu interpretierenden Tabellen."""
from copy import deepcopy
import json
from unittest import TestCase

from pilot.pruefungen.lohn2015 import pruefen as l


class Lohn2015(TestCase):
    def setUp(self):
        self.d = l.bericht()

    def test_lohnbaender(self):
        t = self.d["dustmann"]
        self.assertTrue(all(b["im_mittleren_band"] for b in t["f1_baender"].values()))
        self.assertEqual(t["f1_baender"]["eng"]["grenzen_cent"], ["850", "892.5"])
        self.assertEqual(t["f1_baender"]["fern"]["grenzen_cent"], ["935", "1020"])
        a = t["panels"]["A"]
        self.assertEqual(a["vergleich"]["unten_oben"], "0.054")
        self.assertEqual(a["vergleich"]["unten_mitte_aus_1_2"], "0.039")
        self.assertEqual(a["placebo"]["unten_oben"], "0.009")
        self.assertEqual(a["vergleich_minus_placebo_unten_oben"], "0.045")
        self.assertIsNone(a["se_differenz"])

    def test_abgaenge(self):
        t = self.d["dustmann"]
        self.assertEqual(t["nicht_beschaeftigt_am_folgestichtag_kontrast_prozentpunkte"],
                         {"vergleich": "-0.800", "placebo": "-0.200"})
        self.assertIsNone(t["abgangsquote"])
        self.assertEqual(self.d["caliendo"]["beobachtungen_2015_minus_2014"], -1271)
        self.assertIsNone(self.d["caliendo"]["austritte"])

    def test_druckrundung_bleibt_sichtbar(self):
        t = self.d["dustmann"]["panels"]
        self.assertEqual(t["C"]["placebo"]["rest_spalte_4"], "0.001")
        self.assertEqual(t["D"]["placebo"]["rest_spalte_5"], "-0.001")
        self.assertEqual(t["C"]["placebo"]["unten_oben"], "0.002")
        self.assertEqual(t["B"]["vergleich_minus_placebo_unten_oben"], "0.082")
        for zeile in ("0.004 0.001 0.001 0.001 0.000 0.0004 0.0003",
                      "0.004 0.001 0.001 0.003 0.000 0.0000 0.0003",
                      "0.004 0.001 0.001 0.003 0.000 0.0004", None):
            with self.assertRaises(ValueError):
                l.kontraste(zeile)

    def test_logskala(self):
        t = self.d["caliendo"]
        self.assertEqual(t["beobachtungen_gesamt"], 55310)
        q = t["Q1"]["ziele"]
        self.assertEqual(q["stundenlohn"]["2015"]["exp_minus_eins_prozent"], "8.87")
        self.assertEqual(q["tatsaechliche_stunden"]["2015"]["exp_minus_eins_prozent"], "-5.45")
        self.assertEqual(q["monatsbrutto"]["2015"]["exp_minus_eins_prozent"], "1.51")
        self.assertEqual(q["monatsbrutto"]["placebo_2014"]["p_gedruckt"], "0.994")
        self.assertEqual(t["Q1"]["monat_minus_stundenlohn_und_stunden"]["2015"], "-0.014")
        self.assertEqual(t["Q4"]["ziele"]["monatsbrutto"]["2015"]["koeffizient"], "-0.046")
        for feld in ("0.015 -0.010", "0.010 1.001", "0.1 0.010", "NaN 0.123"):
            with self.assertRaises(ValueError):
                l.logwerte(feld + " 0.085 0.044 0.000 0.994")

    def test_fassung(self):
        quelle = l.ORDNER / "tabellen.json"
        with self.assertRaises(ValueError):
            l.lade(quelle, l.F1)
        d = l.lade(quelle, l.TABELLEN)
        d["caliendo"]["anzahl"][1] -= 1
        with self.assertRaises(ValueError):
            l.caliendo(d["caliendo"])

    def test_keine_eigene_schaetzung(self):
        self.assertEqual(l.pruefe(json.loads(json.dumps(self.d))), self.d)
        self.assertTrue(all(r["online"] > self.d["f1"]["rechtsschluss"]
                            for r in self.d["quellen"].values()))
        for k in ("freigabe", "empirisch", "historischer_input", "transfer_2022"):
            with self.assertRaises(ValueError):
                l.pruefe(dict(self.d, **{k: True}))
        falsch = deepcopy(self.d)
        falsch["dustmann"]["panels"]["C"]["placebo"]["unten_oben"] = "0.003"
        with self.assertRaises(ValueError):
            l.pruefe(falsch)
