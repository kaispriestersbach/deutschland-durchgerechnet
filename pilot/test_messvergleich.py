"""Reale Tabellen und Gegenproben zu P07."""
import json
from unittest import TestCase

from pilot.pruefungen.messvergleich import pruefen as m


class Messvergleich(TestCase):
    def setUp(self):
        self.d = json.loads(m.WERTE.read_bytes())
        self.b = m.bericht()

    def test_quota(self):
        q = self.b["fokus_2021_22"]["quoten_prozent"]
        self.assertEqual(sum(len(x) for v in q.values() for x in v), 72)
        self.assertEqual(q["gesamt"][-1], {"RR1": 18.4, "COOP1": 29.6, "CON1": 62.0})
        self.assertEqual(q["türkisch"][-1]["RR1"], 13.8)
        self.assertEqual(q["syrisch"][-1]["RR1"], 23.9)

    def test_kumuliert_nicht_addiert(self):
        p = self.b["fokus_2021_22"]["teilnahme"]
        self.assertEqual([p["gesundheit"][g]["fehlend_n"] for g in m.PHASEN], [0, 3, 3, 6])
        self.assertEqual(p["gesundheit"]["spät_minus_früh_pp"], 5.6)
        self.assertEqual(p["phq9"]["spät_minus_früh_pp"], -8.2)
        self.assertEqual(p["phq9"]["alle"]["fehlend_n"], 122)

    def test_sprache_nicht_kenntnisse(self):
        f = self.b["fokus_2021_22"]
        self.assertEqual(f["ohne_sprache_n"], 90)
        self.assertEqual(f["teilnahme"]["deutsch_schlecht_sehr_schlecht"]["alle"]["fehlend_n"], 91)
        self.assertEqual(f["übersetzung_syrisch_minus_polnisch_pp"], 40.5)
        self.assertEqual(sum(g["n"] for g in f["sprachwahl"].values()), 5948)
        self.assertIsNone(self.b["sprachwirkung"])

    def test_ausfall_getrennt(self):
        p = self.b["rki_2025_nur_rückblick"]["ausfall"]
        self.assertEqual(sum(len(x["gruppen"]) for x in p.values()), 45)
        g = p["GEDA 2019/20"]
        self.assertEqual(g["ohne_bildungsgruppe"], {"gültig_n": 52, "fehlend_n": 10})
        self.assertEqual(g["gruppen"]["gesamt"]["fehlend_roh_prozent"], 1.968)
        self.assertEqual(g["gruppen"]["gesamt"]["fehlend_bericht_prozent"], 2.4)
        self.assertEqual(g["publiziert_80plus_minus_18bis29_pp"], 4.4)

    def test_sensitivitaet_ohne_freigabe(self):
        p = self.b["rki_2025_nur_rückblick"]
        self.assertEqual(p["vergleich"]["gesamt"]["rechenrest_pp"], 2.4)
        self.assertEqual(p["vergleich"]["18–29"]["rest_bei_festen_prävalenzen_pp"], [-3.9, 5.7])
        self.assertEqual(p["methodenabstand_frauen_minus_männer_18bis29_pp"], 11.4)
        self.assertIsNone(p["trend_ki95"])
        self.assertIsNone(p["ursächlicher_moduseffekt"])
        self.assertFalse(self.b["freigabe"])
        self.assertIsNone(self.b["mindestfallzahl"])

    def test_falsche_quoten_und_ausfaelle(self):
        for t, i, j, k in [("tabelle2", "gesamt", 0, 8), ("tabelle2", "polnisch", 0, 1),
                           ("tabelle3", "gesundheit", 1, 0), ("tabelle3", "phq9", 0, 2)]:
            d = json.loads(m.WERTE.read_bytes())
            d[t][i][j][k] += 10
            with self.subTest(t=t, i=i), self.assertRaises(ValueError):
                m.fokus(d)
        self.d["abbildung2"]["syrisch"][0] = 1210
        with self.assertRaises(ValueError):
            m.fokus(self.d)

    def test_falsche_fallzahlen(self):
        for gruppe in ("80+", "bildung_mittel"):
            d = json.loads(m.WERTE.read_bytes())
            d["phq8_befragungen"]["GEDA 2023"][gruppe][4] += 50
            with self.subTest(gruppe=gruppe), self.assertRaises(ValueError):
                m.phq8(d)
        with self.assertRaises(ValueError):
            m.lese(m.WERTE, "0" * 64)

    def test_quellenabweichung_bleibt_sichtbar(self):
        p = self.b["rki_2025_nur_rückblick"]["quellenvergleich"]
        self.assertIsNone(p["ursache_der_abweichung"])
        self.assertFalse(p["zusammenführung"])
        self.assertEqual({k: v["differenz_pp"] for k, v in p["gruppen"]["18–29"].items()},
                         {"blatt_esp2013": 12.1, "annex10_gewichtet": 13.0, "text_s8": 13.4})
        self.assertEqual(p["gruppen"]["gesamt"]["annex10_gewichtet"]["differenz_pp"], 6.4)
        self.d["text_s8_18bis29"][1] = self.d["annex10"]["18–29"][1]
        with self.assertRaises(ValueError):
            m.phq8(self.d)
