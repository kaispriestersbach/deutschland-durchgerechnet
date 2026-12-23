"""Technische Gegenproben für die interne Bestandsaufnahme. Keine empirischen Tests."""
from math import log
from unittest import TestCase, SkipTest

from pilot.pruefungen.lohnmodell import kausalpruefung as k


class Struktur(TestCase):
    def test_verbleib_vorzeichen(self):
        for y in ("2015", "2022"):
            for form in ("kurz", "teil", "voll"):
                for lohn in (300, 625, 850, 1045, 1100, 1200, 1400):
                    for stunden in (15, 41, 60, 160):
                        job = k.i.e.job(y, form, lohn * stunden, stunden)
                        g, d = job.luecken()
                        self.assertTrue(0 <= d <= g + 1e-12)
                        if y == "2022" and lohn >= 1045:
                            self.assertEqual(d, 0)
                        for eta in (0., .3, 1.):
                            euro, zeit = k.Regel(.8, eta).effekt(job, 13)
                            self.assertGreaterEqual(euro, -1e-10)
                            self.assertLessEqual(zeit, 0.)
                            if not g:
                                self.assertEqual((euro, zeit), (0., 0.))

    def test_deckel_ist_maximum(self):
        job = k.i.e.job("2015", "kurz", 42000, 70)
        g, d = job.luecken()
        self.assertGreater(d, .2*g)
        self.assertAlmostEqual(k.Regel(1., .2).effekt(job, 13)[0], 30.)

    def test_zeitgewicht_null_ist_kein_vollstaendiger_nulltest(self):
        zelle = ("kurz", 36000, 60, "frei0", "stabil")
        r = {"p": {"frei0": (0., .1)}}
        wege = list(k.i.optionen(zelle, "2015", 13, lambda t: 0., {"kurz": .2}, r, (80., log(80))))
        self.assertAlmostEqual(sum(a * euro for _, a, _, _, euro, _ in wege), -36.)

    def test_ohne_hauptjob_kein_zusaetzlicher_eintritt(self):
        for jahr in ("2015", "2022"):
            wege = list(k.i.optionen(("ohne", 0, 0, "", "ohne"), jahr, 13, None, {}, {}, ()))
            self.assertEqual(wege, [("ohne", 1., 0., 0., 0., 0.)])


class Pfadvergleich(TestCase):
    @classmethod
    def setUpClass(cls):
        if not k.p.ZIEL.is_file():
            raise SkipTest("Lokale P.1-Ergebnisse fehlen")
        cls.d = k.pruefen()

    def test_alle_varianten(self):
        for y, zahl in (("2015", 5), ("2022", 4)):
            varianten = [v for a,v in self.d[y].items() if a != "q13"]
            self.assertEqual(len(varianten), zahl)
            for v in varianten:
                self.assertEqual(set(v["profile"]), {"bonin", "burauel"})
                for z in v["profile"].values():
                    self.assertGreaterEqual(z["volle_luecke"], z["mit_tempo"])
                    self.assertGreaterEqual(z["mit_tempo"], z["mit_stunden"])
                    self.assertGreaterEqual(z["mit_stunden"], z["mit_deckel"])
                    if y == "2022":
                        self.assertEqual(z["deckel_positiv"], 0.)
                        self.assertEqual(z["verlustanteil"], 0.)
                        self.assertAlmostEqual(z["mit_stunden"], z["gesamt"])

    def test_befunde(self):
        frueh = self.d["2015"]["P"]["mittel"]
        self.assertGreater(frueh["verlustanteil"], 0)
        self.assertGreater(frueh["wechsel_ohne_luecke"], 0)
        self.assertAlmostEqual(frueh["gesamt"], 21.64474107)
        z = self.d["2022"]
        self.assertAlmostEqual(z["P"]["mittel"]["gesamt"], 31.37364471)
        self.assertLess(z["alternativ"]["fehler"], z["P"]["fehler"])
        self.assertGreater(z["P"]["mittel"]["gesamt"] - z["alternativ"]["mittel"]["gesamt"], 8)
