"""Künstliche Grenzfälle für die P04-Protokolle."""

from datetime import date
import unittest

from p04.pruefen import pruefe
from testdaten import lade
from p04.messung import differenz, monatsbrutto, praezisionsfaktor, wochenluecke, zielmontag


class TestVerdienst(unittest.TestCase):
    def test_einmal_lesbare_jobdaten(self):
        for daten, erwartet in (([150000, 20000], 170000), ([150000, None], None),
                                ([], None), ([0], 0)):
            with self.subTest(daten=daten):
                self.assertEqual(monatsbrutto(iter(daten), vollstaendig=True), erwartet)
        self.assertEqual(monatsbrutto(iter([]), vollstaendig=True, ohne_verdienst=True), 0)
        with self.assertRaises(ValueError):
            monatsbrutto(iter([1]), vollstaendig=True, ohne_verdienst=True)

    def test_alle_jobs(self):
        self.assertEqual(monatsbrutto([134999, 15001], vollstaendig=True), 150000)
        self.assertEqual(monatsbrutto([0], vollstaendig=True), 0)

    def test_ohne_lohn_oder_unbekannt(self):
        self.assertEqual(monatsbrutto([], vollstaendig=True, ohne_verdienst=True), 0)
        self.assertIsNone(monatsbrutto([], vollstaendig=True))
        self.assertIsNone(monatsbrutto([135000, None], vollstaendig=True))
        self.assertIsNone(monatsbrutto([135000], vollstaendig=False))

    def test_widerspruch(self):
        with self.assertRaises(ValueError):
            monatsbrutto([100], vollstaendig=True, ohne_verdienst=True)
        for wert in (-1, 1500.2, True):
            with self.assertRaises(ValueError):
                monatsbrutto([wert], vollstaendig=True)


class TestBetreuung(unittest.TestCase):
    def setUp(self):
        self.bedarf = [[(480, 900)]] * 5 + [[], []]
        self.angebot = [[(420, 840)]] * 5 + [[], []]

    def test_sechs_monate_und_montag(self):
        self.assertEqual(zielmontag(date(2023, 8, 31)), date(2024, 3, 4))
        self.assertEqual(zielmontag(date(2026, 1, 6)), date(2026, 7, 6))

    def test_wochenplaene(self):
        self.assertEqual(wochenluecke(self.bedarf, self.bedarf), (0, 0))
        for mittwoch, grenzen in [([(420, 840)], (300, 300)), ([], (660, 660)),
                                  ([(540, 780)], (420, 420)), (None, (240, 660))]:
            self.angebot[2] = mittwoch
            self.assertEqual(wochenluecke(self.bedarf, self.angebot), grenzen)

    def test_kein_doppelzaehlen(self):
        self.angebot[2] = [(420, 720), (660, 840), (840, 900)]
        self.assertEqual(wochenluecke(self.bedarf, self.angebot), (240, 240))

    def test_fehlende_oder_falsche_angaben(self):
        with self.assertRaises(ValueError):
            wochenluecke(self.bedarf, self.angebot[:5])
        for wert in (None, [(1200, 20)], [(-1, 30)], [(600, 1450)]):
            self.bedarf[0] = wert
            with self.assertRaises(ValueError):
                wochenluecke(self.bedarf, self.angebot)

    def test_unsicherheit_beider_gruppen(self):
        self.assertEqual(differenz((240, 660), (300, 420)), (-180, 360))


class TestPraezision(unittest.TestCase):
    def test_normalapproximation(self):
        self.assertAlmostEqual(praezisionsfaktor(), 3.083, places=3)


class TestVersionierung(unittest.TestCase):
    def setUp(self):
        self.versionen = lade("p04/versionen.json")
        self.register = lade("register.json")

    def test_urspruenglicher_hash_bleibt_erhalten(self):
        self.versionen["fassungen"][0]["sha256"]["messung.py"] = lade("p04/technik.json")["nachher"]
        with self.assertRaisesRegex(ValueError, "Versionsnachweis"):
            pruefe(self.versionen, self.register)

    def test_geaenderter_nachweis(self):
        self.versionen["fassungen"][0]["sha256"]["betreuung.md"] = ""
        with self.assertRaisesRegex(ValueError, "Versionsnachweis"):
            pruefe(self.versionen, self.register)

    def test_keine_nachtraegliche_bestaetigung(self):
        neu = dict(self.versionen["fassungen"][0], fassung=2, vorgaenger=1,
                   pruefdaten_eingesehen=True, anlass="Übung", aenderung="Neuer Messmonat")
        self.versionen["fassungen"].append(neu)
        with self.assertRaisesRegex(ValueError, "nachträglich|Nachträglich"):
            pruefe(self.versionen, self.register)
        neu["analyseart"] = "explorativ"
        pruefe(self.versionen, self.register)

    def test_abweichender_messzeitpunkt(self):
        self.versionen["fassungen"][0]["protokolle"]["K1"]["horizont_monate"] = 12
        with self.assertRaisesRegex(ValueError, "Register"):
            pruefe(self.versionen, self.register)
