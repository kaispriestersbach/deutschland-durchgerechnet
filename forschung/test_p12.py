"""Keine technische oder administrative Aktion ersetzt die fachliche Entscheidung."""
import unittest

from p12.pruefen import STATUS, lade, pruefe, umfang, versionen


class TestVorlage(unittest.TestCase):
    def setUp(self):
        self.v = lade("p12/entscheidung.json")
        self.paket = lade(self.v["paket"])
        self.rollen = lade(self.v["rollen"])
        self.protokoll = lade("p04/versionen.json")

    def check(self):
        pruefe(self.v, self.paket, self.rollen, self.protokoll)

    def test_pruefstand(self):
        self.check()
        self.assertEqual(versionen(self.v), lade("p12/belegstand.json"))
        for key in STATUS:
            row = umfang(self.v, key)
            self.assertFalse(row["pilot"])
            self.assertFalse(row["veroeffentlichung"])
        self.assertEqual(umfang(self.v, "national")["vorschlag"], "Stopp")

    def test_kein_status_durch_merge(self):
        self.v["startbeschluss"] = "PR gemergt"
        with self.assertRaises(ValueError):
            self.check()
        with self.assertRaises(ValueError):
            umfang(self.v, "brutto")

    def test_weiter_enthaelt_keine_freigabe(self):
        self.v["aussagen"][0]["freigabe"] = True
        with self.assertRaises(ValueError):
            self.check()

    def test_folgeausgabe_bleibt_gesperrt(self):
        self.v["aussagen"][-1]["vorschlag"] = "Weiter"
        with self.assertRaises(ValueError):
            self.check()
        with self.assertRaises(ValueError):
            umfang(self.v, "national")
        with self.assertRaises(ValueError):
            umfang(self.v, "rangliste")

    def test_offener_aufwand_ist_nicht_null_tage(self):
        self.v["ist"]["extern"] = 0
        with self.assertRaises(ValueError):
            self.check()

    def test_neues_votum_erfordert_neue_fassung(self):
        self.paket["externes_votum"] = "geprüft"
        with self.assertRaises(ValueError):
            self.check()

    def test_keine_stille_umstellung_der_hauptfragen(self):
        self.protokoll["fassungen"][-1]["fassung"] += 1
        with self.assertRaises(ValueError):
            self.check()


class TestAufwand(unittest.TestCase):
    def test_fehlende_zeiterfassung_ist_kein_nullwert(self):
        from p12.aufwand import bericht, vorlage
        output = bericht(vorlage())
        self.assertIsNone(output["prognose_cent"])
        self.assertIsNone(output["intern"]["ist_tage"])
        self.assertEqual(len(output["fehlende_felder"]), 12)

    def test_nacharbeit_nicht_doppelt_summieren(self):
        from p12.aufwand import FELDER, bericht, vorlage
        daten = vorlage()
        for row in daten.values():
            row.update(dict.fromkeys(FELDER, 0), minuten_je_tag=480)
        daten["P05"].update(ist_minuten=240, rest_minuten=480, davon_nacharbeit_minuten=60,
                            ist_personal_cent=2000, rest_personal_cent=4000, ist_sachmittel_cent=300)
        output = bericht(daten)
        self.assertEqual(output["prognose_cent"], 6300)
        self.assertEqual(output["intern"]["rest_tage"], "1.000")
        self.assertEqual(output["intern"]["davon_nacharbeit_tage"], "0.125")
        daten["P05"]["davon_nacharbeit_minuten"] = 481
        with self.assertRaises(ValueError):
            bericht(daten)
