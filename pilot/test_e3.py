"""E3 · Empfängerstatus, Grenzen, Geldfluss und gesperrte Übertragungen."""
from copy import deepcopy
import unittest

from pilot.e3.pruefen import bericht, pruefe
from pilot.e3.wohnung import bezug, potenzial, wohnjahr


OK = "alle_bedingungen_erfuellt"


class Kosten(unittest.TestCase):
    def test_strikt_und_ohne_rundung(self):
        for cent, erwartet in [(-1, False), (0, False), (1, True)]:
            j = wohnjahr(1320000, 600000 + cent, 120000, 0, 60000)
            self.assertIs(j["ueberlastet"], erwartet)
            self.assertEqual(j["einkommen_netto_cent"], 1200000)
            self.assertEqual(j["kosten_netto_cent"], 480000 + cent)
            self.assertEqual(j["rest_cent"], 660000 - cent)

    def test_beihilfe_einmal(self):
        ohne = wohnjahr(1200000, 600000, 0, 0, 60000)
        mit = wohnjahr(1320000, 600000, 120000, 0, 60000)
        mehr = wohnjahr(1320000, 720000, 120000, 0, 60000)
        self.assertTrue(ohne["ueberlastet"])
        self.assertFalse(mit["ueberlastet"])
        self.assertTrue(mehr["ueberlastet"])
        self.assertEqual(mit["rest_cent"] - ohne["rest_cent"], 120000)
        self.assertEqual(ohne["rest_cent"], mehr["rest_cent"])

    def test_nenner_und_fehlstatus(self):
        for wert in [120000, 119999, 0, -1, None]:
            j = wohnjahr(wert, 600000, 120000, 0, 0)
            self.assertIsNone(j["ueberlastet"])
            self.assertTrue(j["luecken"])
        self.assertEqual(wohnjahr(120000, 600000, 120000, 0, 0)["rest_cent"], -480000)
        fehlend = wohnjahr(1320000, 600000, None, 0, 60000)
        self.assertIsNone(fehlend["ueberlastet"])
        self.assertEqual(fehlend["rest_cent"], 660000)
        fahrt = wohnjahr(1320000, 600000, 120000, 0, None)
        self.assertIsNone(fahrt["rest_cent"])
        self.assertFalse(fahrt["ueberlastet"])

    def test_falsche_einheiten(self):
        for x in [-1, 200.0, False, "200", 10001]:
            with self.assertRaises(ValueError):
                wohnjahr(100000, 10000, x, 0, 0)


class Zahlung(unittest.TestCase):
    def test_sperren(self):
        self.assertEqual(potenzial(900, OK), 0)
        self.assertEqual(potenzial(1000, OK), 1000)
        for k in ("unterkunft_ausgeschlossen", "ausbildung_ausgeschlossen", "vermoegen_ausgeschlossen"):
            self.assertEqual(potenzial(20000, k), 0)
        for k in ("unklar", "anderes_verfahren", "darlehen_ungeprueft", "mischhaushalt"):
            self.assertIsNone(potenzial(20000, k))
        for x in [19999, False, -100, 1000.0]:
            with self.assertRaises(ValueError):
                potenzial(x, OK)

    def test_jahreswechsel(self):
        b = bezug("2024-12", "2025-01-31", 20000, OK, "2024-12-29",
                  {"datum": "2025-01-15", "cent": 20000},
                  {"monat": "2024-12", "datum": "2025-01-17", "cent": 20000})
        self.assertEqual(b["monatsabstand"], 1)
        self.assertEqual(b["zufluss_cent"], {"2024-12": 0, "2025-01": 20000})

    def test_widerspruch_und_zu_spaete_belege(self):
        daten = ("2025-02", "2025-04-30", 20000, OK)
        bescheid = {"datum": "2025-02-20", "cent": 20000}
        zahlung = {"monat": "2025-02", "datum": "2025-03-16", "cent": 20000}
        for z in [dict(zahlung, monat="2025-03"), dict(zahlung, cent=19999),
                  dict(zahlung, datum="2025-02-19"), dict(zahlung, datum="2025-05-01"),
                  dict(zahlung, empfaenger="Vermieter")]:
            with self.assertRaises(ValueError):
                bezug(*daten, "2025-02-10", bescheid, z)
        for a in [False, None, "2025-01-31", "2025-02-21"]:
            with self.assertRaises(ValueError):
                bezug(*daten, a, bescheid)
        with self.assertRaises(ValueError):
            bezug(*daten, "2025-02-10", None, zahlung)
        with self.assertRaises(ValueError):
            bezug("2025-02", "2025-04-30", 20000, "unterkunft_ausgeschlossen", "2025-02-10", bescheid)


class Ausgabe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = pruefe(bericht())

    def test_kein_automatischer_anspruch(self):
        for key, wert, antrag in [("H17", 36300, True), ("H18", 31400, False)]:
            f = self.d["b4"][key]
            self.assertEqual(f["formel_cent"], wert)
            self.assertIs(f["beantragt"], antrag)
            for k in ["anspruch_cent", "zahlung_cent", "ueberlastet", "rest_cent"]:
                self.assertIsNone(f[k])
            self.assertTrue(f["grund"] and f["naechster_schritt"])

    def test_keine_verwechslung(self):
        v = self.d["verlaeufe"]
        self.assertEqual([*v["spaet"]["rest_cent"].values()], [56000, 56000, 76000])
        self.assertEqual([*v["sofort"]["rest_cent"].values()], [76000, 56000, 56000])
        self.assertEqual(v["spaet"]["monatsabstand"], 2)
        self.assertEqual(v["abgelehnt"]["festgesetzt_cent"], 0)
        self.assertIsNone(v["ausstehend"]["festgesetzt_cent"])
        self.assertEqual(v["bewilligt"]["festgesetzt_cent"], 20000)
        self.assertIsNone(v["bewilligt"]["zahlung"])
        self.assertTrue(all(x is None for x in v["beleg_fehlt"]["zufluss_cent"].values()))
        self.assertTrue(all(x["motiv"] is None for x in v.values()))
        self.assertEqual([k for k, x in v.items() if "Nichtinanspruchnahme" in x["status"]], ["kein_antrag"])

    def test_trennung_der_referenzen(self):
        r = self.d["referenzen"]
        self.assertEqual(r["bestand_31_12_2023"], {"alle_haushalte": 1173550,
                         "reine_anteil_prozent_rund": 98, "reine_mittlerer_monatsanspruch_euro": 297,
                         "teilhaushalte_mittlerer_monatsanspruch_euro": 247})
        self.assertEqual(r["ausgaben_2023_millionen_euro"], "4317.1")
        self.assertIsNone(self.d["nichtbezug"]["wahrscheinlichkeit"])
        for feld in ["national_freigegeben", "rechtspruefung", "hochrechnung"]:
            with self.assertRaises(ValueError):
                pruefe({**self.d, feld: True})
        falsch = deepcopy(self.d)
        falsch["b4"]["H18"]["zahlung_cent"] = 0
        with self.assertRaises(ValueError):
            pruefe(falsch)
