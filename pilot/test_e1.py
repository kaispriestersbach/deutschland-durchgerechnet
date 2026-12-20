"""E1 · Kein stiller Zugang und keine Weitergabe von Einzelsummen."""
from copy import deepcopy
import json
from unittest import TestCase
from unittest.mock import patch

from pilot.a3 import pruefen as a3
from pilot.e1.ausgabe import pruefe_folge
from pilot.e1.pruefen import (bericht, inventur, kontrollausgabe, lade,
                              oeffentliche_referenzen, zugang)


class Rechte(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ausgabe = bericht()
        cls.protokoll = json.loads(lade("pilot/e1/protokoll.json"))

    def test_geda_beide_wellen_ab_15(self):
        belege = oeffentliche_referenzen(self.ausgabe["felder"])
        self.assertEqual([(b["wert"], b["bezug"]) for b in belege
                          if b["schluessel"].startswith("S3-GEDA/")],
                         [(9.2, "04/2019 bis 01/2020, PHQ-8, ab 15 Jahren"),
                          (7.6, "04/2020 bis 01/2021, PHQ-8, ab 15 Jahren")])

    def test_jede_eingabe_einmal(self):
        katalog = a3.katalog()
        erwartet = {k + "/" + feld for k, f in katalog.items() for feld in f["eingaben"]}
        self.assertEqual(len(erwartet), 51)
        self.assertEqual(set(self.ausgabe["felder"]), erwartet)
        self.assertEqual(len(self.ausgabe["quellen"]), 12)
        for f in self.ausgabe["felder"].values():
            q = self.ausgabe["quellen"][f["quelle"]]
            self.assertEqual(f["rolle"], "Z")
            self.assertIsNone(f["person"])
            self.assertFalse(f["verknuepfung_genehmigt"])
            self.assertFalse(f["falldaten_erlaubt"])
            self.assertIsNone(q["vertragsbeleg"])
            self.assertIsNone(q["zulaessiger_speicherort_falldaten"])
            self.assertIn(f["ersatz"], self.ausgabe["ersatz"]["wege"])

    def test_kein_import(self):
        for ziel in ("Mikrodaten", "Hochrechnung", "Verknüpfung", None):
            with self.assertRaises(ValueError):
                zugang(self.protokoll, ziel)
        with self.assertRaises(ValueError):
            lade("ausserhalb.csv")
        with self.assertRaises(ValueError):
            zugang(dict(self.protokoll, national_freigegeben=True), "Ersatzweg")
        d = deepcopy(self.protokoll)
        d["produkte"]["SEE"]["genehmigung"] = "Genehmigt"
        with self.assertRaises(ValueError):
            zugang(d, "Ersatzweg")

    def test_keine_stille_feldaenderung(self):
        plan, katalog = a3.lade()
        del plan["felder"]["L1-VE"]["eingaben"]["gesamtbrutto_eur"]
        with self.assertRaises(ValueError):
            inventur(self.protokoll, plan, katalog)
        d = deepcopy(self.ausgabe["felder"])
        d["S2-WG/haushalte"]["genehmigung"] = "Ungeklärt"
        with self.assertRaises(ValueError):
            oeffentliche_referenzen(d)

    def test_ersatz_ohne_extrapolation(self):
        self.assertFalse(self.ausgabe["national_freigegeben"])
        self.assertEqual(self.ausgabe["ersatz"]["gepruefte_kunstfaelle"], 24)
        wege = self.ausgabe["ersatz"]["wege"]
        self.assertEqual(wege["Belegstatus"]["mit_nullbeleg_cent"], 0)
        self.assertIsNone(wege["Belegstatus"]["unbekannt_cent"])
        self.assertEqual(wege["Doppelhilfe"], {"kindminuten": 240, "personenminuten": 120})
        self.assertEqual(wege["Schließprobe"]["unbekannt_bei_7_bis_14_grenzen"], [240, 660])
        self.assertEqual(wege["Kostenprobe"]["H04_kosten_cent"], 109000)
        self.assertEqual([x["wert"] for x in wege["Referenz"]], [1173550, 297, 9.2, 7.6, 36, 14.3, 6.9])
        self.assertTrue(all(x["datum"] <= "2025-02-22" for x in wege["Referenz"]))


class Ausgabekontrolle(TestCase):
    def test_kleine_gruppen_und_differenzen(self):
        alle = {"gruppe": "alle", "summe_cent": 1860}
        elf = {"gruppe": "elf", "summe_cent": 1650}
        self.assertEqual(alle["summe_cent"] - elf["summe_cent"], 210)
        self.assertEqual(pruefe_folge([alle, elf])[-1], "Differenz gesperrt")
        self.assertEqual(pruefe_folge([elf])[0], "Differenz gesperrt")
        self.assertEqual(pruefe_folge([{"gruppe": "zwei", "summe_cent": 210}]),
                         ["Kleingruppe gesperrt"])

    def test_gemeinsamer_verlauf(self):
        a = {"gruppe": "erste_fuenf", "summe_cent": 600}
        b = {"gruppe": "naechste_sechs", "summe_cent": 1050}
        alle = {"gruppe": "alle", "summe_cent": 1860}
        gut = "Technische Probe bestanden"
        self.assertEqual(pruefe_folge([alle, a, b]), [gut, gut, "Differenz gesperrt"])
        self.assertEqual(pruefe_folge([b]), [gut])
        self.assertEqual(pruefe_folge([alle, b, a]), [gut, gut, "Differenz gesperrt"])

    def test_keine_individualausgabe(self):
        for z in [{"gruppe": "alle", "summe_cent": 1860, "kennung": "X"},
                  {"gruppe": "unbekannt", "summe_cent": 0},
                  {"gruppe": "alle", "summe_cent": 1860.0},
                  {"gruppe": "alle", "summe_cent": 1861}]:
            with self.assertRaises(ValueError):
                pruefe_folge([z])
        fremd = dict(bericht()["ausgabekontrolle"], summe_cent=1860)
        with self.assertRaises(ValueError):
            kontrollausgabe(fremd)

    def test_prozessfehler_stoppt_ausgabe(self):
        with patch("pilot.e1.pruefen.subprocess.run") as lauf:
            lauf.return_value.returncode = 1
            with self.assertRaisesRegex(ValueError, "Ausgabeprüfung"):
                bericht()
