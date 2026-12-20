"""F1 · Getrennte Prüfung der erfundenen Beispiele und Zeitbedingungen."""
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest import kunstprobe as k, pruefen as p


class Machbarkeit2015(TestCase):
    def test_interviewmonat(self):
        self.assertEqual(p.bericht()["benoetigter_interviewmonat"],
                         {"2013-09": "2013-10", "2013-10": "2013-11", "2016-01": "2016-02"})
        self.assertEqual(p.folgemonat("2015-12"), "2016-01")

    def test_originalende_getrennt_von_bereitstellung(self):
        for ende, stand, erwartet in (
            ("2013-10-31", "2014-12-31", True),
            ("2013-11-01", "2014-12-31", False),
            ("2013-10-31", "2015-01-01", False),
            (None, "2014-12-01", False),
            ("2013-10-01", None, False),
        ):
            with self.subTest(ende=ende, stand=stand):
                self.assertEqual(p.historische_eingabe("2013-10", ende, stand, "2014-12-31"),
                                 erwartet)

    def test_gleiches_zeitraumentgelt(self):
        probe = p.gegenbeispiel()
        self.assertEqual(probe["tage"], 60)
        self.assertEqual(probe["zeitraumentgelt_cent"], 220000)
        self.assertEqual(probe["januar_cent"], [100000, 120000])

    def test_fehlender_nebenjob_oder_null(self):
        self.assertEqual(p.monatsbrutto([78200, 5000], vollstaendig=True), 83200)
        self.assertIsNone(p.monatsbrutto([78200], vollstaendig=False))
        self.assertIsNone(p.monatsbrutto([78200, None], vollstaendig=True))
        self.assertIsNone(p.monatsbrutto([], vollstaendig=True))
        self.assertEqual(p.monatsbrutto([], vollstaendig=True, ohne_verdienst=True), 0)
        self.assertEqual(p.monatsbrutto([0], vollstaendig=True), 0)
        with self.assertRaises(ValueError):
            p.monatsbrutto([5000], vollstaendig=True, ohne_verdienst=True)

    def test_feste_stunden(self):
        self.assertEqual(p.abgabe(900, 100, 850), (90000, 90000))
        self.assertEqual(p.bericht()["kunstfall_cent"],
                         dict(r0=80000, r1=85000, ziel=78200, fehler_r1=6800, aenderung=-1800))

    def test_rangwechsel_und_unbekannte_schwelle(self):
        faelle = tuple(k.fehler(2500, d, s, 2500, 4500)
                       for d, s in ((0, 0), (0, 1000), (-500, 1000)))
        self.assertEqual([r - m for _, m, r in faelle], [2000, 0, -1000])
        self.assertEqual(k.demo_urteil(faelle, 1000, 0, geeignet=True), "unentschieden")
        self.assertEqual(k.demo_urteil(faelle, None, 0, geeignet=True), "nicht prüfbar")

    def test_keine_empirische_freigabe(self):
        self.assertIsNone(p.bericht()["empirisch"])
        self.assertFalse(p.bericht()["freigabe"])
