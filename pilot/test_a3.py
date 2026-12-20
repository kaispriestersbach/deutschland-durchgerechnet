"""A3 prüft historische Grenzen und synthetische Eingaben ohne Zugang."""
from datetime import date
import unittest

from a3.pruefen import historisch, katalog, lade, referenz, verbinden
from forschung.p04.messung import monatsbrutto, wochenluecke


class TestFelder(unittest.TestCase):
    def test_vollstaendig(self):
        plan, p03 = lade()
        daten = verbinden(plan, p03)
        self.assertEqual(len(plan["produkte"]), 12)
        self.assertEqual(len(daten), 20)
        self.assertSetEqual({e["id"] for e in p03["felder"]}, set(daten))
        self.assertFalse(any(f["falldaten_erlaubt"] for f in daten.values()))
        self.assertEqual(daten["K1-KIBS"]["eingaben"]["wunsch_beginn"], "KW007a–g")
        self.assertEqual(daten["K4-KIBS"]["eingaben"]["ungeplant_klasse"], "KB090")
        self.assertIn("gewicht laut DJI", daten["K1-KIBS"]["gewicht"])

    def test_fehlende_nachweise(self):
        for ziel, key, feld in [("felder", "L1-VE", "eingaben"), ("felder", "S2-PASS", "ersatz"),
                                ("produkte", "KIBS", "umgebung"), ("produkte", "SOEP", "verknuepfung")]:
            plan, p03 = lade()
            plan[ziel][key][feld] = None
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                verbinden(plan, p03)

    def test_kein_rueckdatieren(self):
        plan, p03 = lade()
        plan["produkte"]["SOEP"]["verfuegbar_ab"] = "2024-01-01"
        with self.assertRaises(ValueError):
            verbinden(plan, p03)
        plan, p03 = lade()
        plan["stichtag"] = p03["historischer_stichtag"] = "2026-01-01"
        with self.assertRaises(ValueError):
            verbinden(plan, p03)

    def test_zitatgrenze(self):
        self.assertEqual(referenz("S2-WG", date(2024, 9, 30))["datum"], "2024-09-30")
        for tag in [date(2024, 9, 29), date(2025, 2, 23), date(2022, 9, 30)]:
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                referenz("S2-WG", tag)
        for key in ["L1-SOEP", "K1-KITA", "K1-KIBS", "S5-SCP", "S2-PASS", "K2-ZVE"]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                referenz(key)

    def test_falsche_kennzeichnung(self):
        q = dict(zugang="öffentlich", historisch="vorher", verfuegbar_ab="2025-02-22")
        self.assertTrue(historisch(q))
        self.assertFalse(historisch(dict(q, verfuegbar_ab="2025-02-23")))
        self.assertFalse(historisch(dict(q, verfuegbar_ab=None)))
        self.assertFalse(historisch(dict(q, zugang="beantragbar")))
        self.assertFalse(historisch(dict(q, historisch="ungeklärt")))
        self.assertEqual({k for k, v in katalog().items() if v["historisches_zitat"]},
                         {"S2-WG", "S3-GEDA", "S4-OECD", "S6-SILC", "S7-SILC"})

    def test_z1_weg_und_verschobene_schicht(self):
        def woche(beginn):
            # Sechs Stunden Dienst, vorher 20 und danach 40 Minuten Weg.
            return [[(beginn - 20, beginn + 360 + 40)]] * 5 + [[], []]
        offen = [[(480, 900)]] * 5 + [[], []]
        self.assertEqual(wochenluecke(woche(500), offen), (0, 0))
        self.assertEqual(wochenluecke(woche(560), offen), (300, 300))
        offen[2] = None
        self.assertEqual(wochenluecke(woche(560), offen), (240, 660))
        with self.assertRaises(ValueError):
            wochenluecke([None] * 7, offen)

    def test_zwei_jobs(self):
        self.assertEqual(monatsbrutto([120000, 25000], vollstaendig=True), 145000)
        self.assertIsNone(monatsbrutto([120000, None], vollstaendig=True))
        self.assertIsNone(monatsbrutto([], vollstaendig=False))
        self.assertEqual(monatsbrutto([], vollstaendig=True, ohne_verdienst=True), 0)
