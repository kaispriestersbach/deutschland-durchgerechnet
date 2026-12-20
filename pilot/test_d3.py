"""D3 · Nur technische Kontrollen. Keine Abstimmung oder menschliche Prüfung."""
from copy import deepcopy
from unittest import TestCase
from unittest.mock import patch

from d3 import pruefen as d3


class Entscheidung(TestCase):
    @classmethod
    def setUpClass(cls):
        with patch.object(d3, "abgleich", wraps=d3.abgleich) as abgleich:
            cls.bericht = d3.pruefen()
            cls.parameter = abgleich.call_args.args

    def test_wiederholung(self):
        stand = self.bericht["pruefstand"]
        self.assertEqual(len(self.bericht["matrix"]), 7)
        self.assertEqual(stand["d2"]["zip_sha256"], d3.PAKET)
        self.assertEqual(stand["d2"]["tests_im_isolierten_bestand"], 114)
        self.assertEqual(stand["d2"]["b2_sperren"], ["H08", "H09", "H10", "H11", "H12"])
        self.assertEqual(stand["d1"]["runden"], [])
        self.assertIsNone(stand["dp"]["votum"])
        self.assertIsNone(self.bericht["naechste_stufe"]["beschluss"])
        self.assertFalse(self.bericht["freigabe"])

    def test_vorlage_ist_keine_freigabe(self):
        for pfad, wert in [
            ((0, "freigabe"), True), ((0, "beschluss"), "Weiter"),
            ((0, "kritische_befunde_extern"), []), ((0, "kritische_befunde_extern"), ["Fehler"]),
            ((0, "matrix", "brutto", "beschluss"), "Weiter"),
            ((0, "matrix", "national", "vorschlag"), "Weiter"),
            ((0, "matrix", "sozial", "freigabe"), True),
            ((0, "matrix", "netto", "sperre"), ""),
            ((0, "matrix", "quellen", "belege"), ["unbekannt"]),
            ((0, "naechste_stufe", "datenweg"), "geschützt"),
            ((0, "naechste_stufe", "beschluss"), "Weiter"),
            ((1, "pilotfreigabe"), True), ((1, "aussagen", 0, "vorschlag"), "Stopp"),
            ((2, "html_sha256"), "0" * 64), ((2, "ziel_erreicht"), True),
            ((3, "quellstand"), "0" * 40), ((3, "pruefung", "fehler"), ["Fehler"]),
            ((4,), "0" * 64), ((5, "auftrag", "bestand_sha256"), "0" * 64),
            ((5, "auftrag", "protokoll"), ["kritisch"]), ((5, "implementierungsvotum"), "Weiter")
        ]:
            with self.subTest(pfad=pfad), self.assertRaises(ValueError):
                args = list(deepcopy(self.parameter))
                ziel = args
                for k in pfad[:-1]:
                    ziel = ziel[k]
                ziel[pfad[-1]] = wert
                d3.abgleich(*args)

    def test_belegwechsel(self):
        with patch.object(d3, "BELEGE", "0" * 64), self.assertRaises(ValueError):
            d3.belege()


class Rechnung(TestCase):
    def test_unbekannt(self):
        ergebnis = d3.aufwand(d3.vorlage())
        self.assertEqual(len(ergebnis["fehlende_felder"]), 16)
        self.assertEqual(ergebnis["intern"]["plan_tage"], 100)
        self.assertEqual(ergebnis["extern"]["plan_tage"], 8)
        self.assertIsNone(ergebnis["intern"]["ist_tage"])
        self.assertIsNone(ergebnis["extern"]["rest_tage"])
        self.assertIsNone(ergebnis["prognose_cent"])

    def test_getrennt_ohne_doppelzaehlung(self):
        daten = d3.vorlage()
        for row in daten.values():
            row.update(minuten_je_tag=480, ist_minuten=240, rest_minuten=120,
                       davon_nacharbeit_minuten=60, ist_personal_cent=1, rest_personal_cent=2,
                       ist_sachmittel_cent=0, rest_sachmittel_cent=0)
        daten["D-P"]["minuten_je_tag"] = 240
        result = d3.aufwand(daten)
        self.assertEqual(result["intern"]["prognose_tage"], "11.250")
        self.assertEqual(result["extern"]["prognose_tage"], "1.500")
        self.assertEqual(result["prognose_cent"], 48)
        daten["A1"]["rest_minuten"] = None
        self.assertIsNone(d3.aufwand(daten)["intern"]["prognose_tage"])
        self.assertEqual(d3.aufwand(daten)["extern"]["rest_tage"], "0.500")

    def test_fehleingaben(self):
        for key, wert in [("rolle", "intern"), ("plan_tage", 8.0), ("name", "x"),
                          ("ist_minuten", True), ("ist_personal_cent", -1),
                          ("minuten_je_tag", 0), ("minuten_je_tag", 1441),
                          ("davon_nacharbeit_minuten", 2)]:
            daten = d3.vorlage()
            daten["D-P"]["rest_minuten"] = 1
            daten["D-P"][key] = wert
            with self.subTest(feld=key), self.assertRaises(ValueError):
                d3.aufwand(daten)
        with self.assertRaises(ValueError):
            d3.aufwand({})
        with self.assertRaises(ValueError):
            d3.eindeutig([("A1", 1), ("A1", 2)])
