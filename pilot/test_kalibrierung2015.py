"""Veröffentlichte Prüfzellen, Vergleichsrechnungen und Trennung der Zeitpunkte."""
import json
from pathlib import Path
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import kalibrierung as k


class Kalibrierung(TestCase):
    def setUp(self):
        self.d = json.loads(k.DATEN.read_text(encoding="utf-8"))
        self.jobs = self.d["destatis"]
        self.iab = self.d["iab"]["gruppen"]

    def test_quellenabgleich_2022(self):
        alt = Path(__file__).parent / "pruefungen/lohn2022/tabellen.json"
        ref = json.loads(alt.read_text(encoding="utf-8"))["destatis"]
        self.assertEqual(self.jobs["monate"][6:9], ref["spalten"])
        for f, name in zip(("voll", "teil", "kurz"), ("Vollzeit", "Teilzeit", "Minijob")):
            z = self.jobs["formen"][f]
            for a, b in (("monat_euro", "monat_euro"), ("stunde_cent", "stunde_cent"),
                         ("woche_zehntel", "woche_zehntelstunden")):
                self.assertEqual(z[a][6:9], ref["zeilen"][name][b])
        self.assertEqual(self.jobs["untergrenze_cent"][-1], 1390)

    def test_statische_rechnung(self):
        v = k.einfuehrung(self.jobs)
        self.assertAlmostEqual(v["formen"]["kurz"]["modell"], 9 * 4.345 * 8.5)
        self.assertEqual(round(v["festes_gewicht"]["modell"], 2), 709.03)
        self.assertEqual(round(v["festes_gewicht"]["april_2016"], 2), 645.70)

    def test_keine_zieldaten_im_stundenprofil(self):
        vor = k.lohn_test(self.jobs)["teil"]
        zeile = self.jobs["formen"]["teil"]
        zeile["monat_euro"][6] += 500
        zeile["woche_zehntel"][6] += 10
        neu = k.lohn_test(self.jobs)["teil"]
        self.assertEqual(vor["stunden"], neu["stunden"])
        self.assertEqual(vor["pruefwerte"][0]["modell"], neu["pruefwerte"][0]["modell"])
        self.assertNotEqual(vor["pruefwerte"][1]["modell"]["fortlaufend"],
                            neu["pruefwerte"][1]["modell"]["fortlaufend"])
        self.assertNotIn("fest_2022", neu["pruefwerte"][2]["modell"])
        self.assertIn("fest_2022", neu["pruefwerte"][3]["modell"])
        self.assertEqual(vor["pruefwerte"][-1]["modell"]["angepasst"],
                         neu["pruefwerte"][-1]["modell"]["angepasst"])

    def test_keine_spaeteren_quoten_im_fit(self):
        vor = k.iab_vergleich(self.iab)["bestand"]
        self.iab["bestand"]["2015"][1] -= 50
        neu = k.iab_vergleich(self.iab)["bestand"]
        self.assertEqual(vor["anteile"], neu["anteile"])
        self.assertEqual(vor["raten_je_10000"], neu["raten_je_10000"])
        self.assertNotEqual(vor["mae_pp"], neu["mae_pp"])

    def test_erwartungswerte_gegen_geschlossene_loesung(self):
        raten = k.Mobilitaet(100, 100, 900, 200)
        for t, e, b in zip((6, 12), k.erwartung(raten)[:2], k.erwartung(raten)[2:]):
            self.assertAlmostEqual(e, .9 + .1 * .9**t)
            self.assertAlmostEqual(b, (.99 * .98)**t)
        self.assertEqual(k.anpassen(*k.erwartung(raten)), raten)

    def test_uebergang_im_simulator(self):
        p = next(k.panel(42, 1))
        v = list(k.verlauf(p, 42, k.OHNE, k.schocks(42, 1),
                           mobilitaet=k.Mobilitaet(10000, 10000, 10000, 0)))
        self.assertFalse(v[0])
        self.assertNotEqual(v[1][0].betrieb, p.vor[-1][0].betrieb)
        self.assertFalse(v[2])

    def test_fehler_und_rundung(self):
        fit = k.iab_vergleich(self.iab)
        self.assertAlmostEqual(fit["bestand"]["mae_pp"]["letzter"], .10)
        self.assertEqual(fit["bestand"]["rundungsecken"]["ein"], [499, 632])
        self.assertEqual(fit["zugang"]["rundungsecken"]["wechsel"], [5, 15])
        self.assertEqual(round(fit["umwandlung"]["mae_pp"]["angepasst"], 2), .74)

    def test_unplausible_daten(self):
        for args in ((.8, .9, .7, .6), (.95, .7, .8, .6), (.95, .92, .99, .75)):
            with self.assertRaises(ValueError):
                k.anpassen(*args)
        with self.assertRaises(ValueError):
            k.Mobilitaet(ein=10001)
        self.jobs["formen"]["kurz"]["monat_euro"].pop()
        with self.assertRaises(ValueError):
            k.lohn_test(self.jobs)

    def test_april_2027(self):
        plan = json.loads(k.DATEN.with_name("April2027.json").read_text(encoding="utf-8"))
        self.assertEqual(plan["monat"], "2027-04")
        self.assertEqual(plan["satz_cent"], 1460)
        for form, zeile in self.jobs["formen"].items():
            p = plan["prognosen"][form]
            self.assertEqual(p["brutto_konstant_euro"], zeile["monat_euro"][-1])
            self.assertEqual(p["modellstunden_euro"], k.FORMEN[form] * 14.6)
            self.assertEqual(p["stunden_april_2026_euro"],
                             round(zeile["woche_zehntel"][-1] / 10 * k.WOCHEN * 14.6, 2))

    def test_getrennte_aussagen(self):
        b = k.bericht(self.d, laeufe=2)
        self.assertEqual(b["szenarien"]["n"], 720)
        self.assertIsNone(b["personenbezogener_januarverdienst"])
        self.assertIsNone(b["reformbeitrag"])
        self.assertFalse(b["freigabe"])
        self.assertEqual(round(b["mae_euro"]["fortlaufend"], 2), 25.23)
        self.assertEqual(round(b["mae_ab_2023"]["fest_2022"], 2), 44.93)
