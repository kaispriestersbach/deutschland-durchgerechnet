"""Planungsdiagnosen für die synthetischen Verdienstkontraste."""
import json
from math import sqrt
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import vorhersagbarkeit as v


class Mathematik(TestCase):
    def test_gepaartes_design(self):
        # Gewichte innerhalb eines Blocks 4/15, 5/15 und 6/15, acht unabhängige Blöcke.
        gewichte = (4**2+5**2+6**2)/15**2
        basis = 4000**2*gewichte/8
        firma = 3000**2/6*gewichte/8
        for name, varianz in (("regional", basis), ("betrieb", basis+firma),
                              ("branche", basis+firma+3000**2/8), ("gemeinsam", basis)):
            innen, gesamt = v.streuung(name)
            self.assertAlmostEqual(innen**2, varianz)
            self.assertAlmostEqual(gesamt**2, varianz+(1200**2 if name == "gemeinsam" else 0))
        with self.assertRaises(ValueError):
            v.streuung("ausfall")

    def test_sollwerte_und_auflosung(self):
        for regel, q in v.KRITISCH.items():
            ziel = .025 if regel == "standard" else .02
            for name in v.DESIGNS:
                parameter = v.streuung(name)
                a = v.soll(q, *parameter)
                b = v.soll(q, *parameter, schritte=800)
                for k, x in a.items():
                    self.assertAlmostEqual(x, b[k], places=7)
                if name != "gemeinsam":
                    self.assertAlmostEqual(a["fehlalarm_soll"], ziel, places=10)
        # Exaktes zentrales t-Integral aus der Gegenprobe in Unsicherheit.md.
        g = v.soll(v.KRITISCH["standard"], *v.streuung("gemeinsam"))
        self.assertAlmostEqual(g["fehlalarm_soll"], 1-.8491565273613827, places=10)

    def test_verdoppelte_streuung_verdoppelt_mde(self):
        a = v.soll(v.T[7], 800, 800)
        b = v.soll(v.T[7], 1600, 1600)
        self.assertAlmostEqual(2*a["mde_soll_cent"], b["mde_soll_cent"])
        self.assertGreater(a["staerke_soll"], b["staerke_soll"])
        self.assertLess(a["mde_soll_cent"], v.soll(v.KRITISCH["strenger"], 800, 800)["mde_soll_cent"])

    def test_unabhaengige_folgebeobachtung(self):
        p = v.prognose(2000, [1, -1, 0, 0], [-1, 1, 1, 2], .01)
        self.assertEqual(p["oracle_treffer"]["anteil"], .75)
        self.assertEqual(p["fortschreibung_treffer"]["anteil"], .25)
        self.assertAlmostEqual(p["fortschreibung_rmse_cent"], 2000*sqrt(2))
        self.assertGreater(p["oracle_treffer_soll"], p["fortschreibung_treffer_soll"])


class Grenzen(TestCase):
    def test_quantil_und_sperre(self):
        self.assertEqual(v.quantil([1, 3, 5, 6, 8], .8), 6)
        self.assertEqual(v.entscheidung([], .025, 3000, 2500)["planungsgrenze_cent"], 3001)
        self.assertEqual(v.entscheidung([], .024, 1900, 2100.2)["planungsgrenze_cent"], 2101)
        self.assertIsNone(v.entscheidung([], .0250001, 3000, 2500)["planungsgrenze_cent"])
        self.assertIsNone(v.entscheidung(["offen"], 0, 3000, 2500)["planungsgrenze_cent"])
        for x in (None, float("nan"), -1, float("inf"), True):
            with self.assertRaises(ValueError):
                v.entscheidung([], x, 2000, 3000)

    def test_technischer_lauf(self):
        r = v.vergleich(17, 10000)
        self.assertEqual(r, v.vergleich(17, 10000))
        self.assertFalse(r["freigabe"])
        self.assertIsNone(r["empirisch"])
        self.assertIsNone(r["relevanzgrenze_cent"])
        self.assertEqual(set(r["ausgeschlossen"]), {"ausfall", "messfehler", "trend", "kombiniert"})
        self.assertEqual(r["kurven"], 40)
        json.dumps(r, allow_nan=False)
        for fall in r["faelle"].values():
            for z in fall["verfahren"].values():
                self.assertIsNone(z["planungsgrenze_cent"])
                self.assertTrue(z["sperrgruende"])
                self.assertLessEqual(z["mde_band_cent"][0], z["mde_cent"])
                self.assertLessEqual(z["mde_cent"], z["mde_band_cent"][1])
                for k in ("fehlalarm", "teststaerke_plus", "teststaerke_minus"):
                    self.assertTrue(0 <= z[k]["unten"] <= z[k]["anteil"] <= z[k]["oben"] <= 1)
        with self.assertRaises(ValueError):
            v.vergleich(17, 9999)

    def test_rechenfehler_sperrt_trotz_kleiner_fehlalarmrate(self):
        z = v.verfahren("regional", v.T[7], [0.]*10000, [1.]*10000, .001)
        self.assertEqual(z["fehlalarm"]["anteil"], 0)
        self.assertTrue(z["sperrgruende"])
        self.assertIsNone(z["planungsgrenze_cent"])


class Kurven(TestCase):
    def test_schwellen_und_sperre(self):
        from pilot.pruefungen.lohn2015.ruecktest.simulation import nachweis
        daten = nachweis.kurven()
        for name in v.DESIGNS:
            for test in v.KRITISCH:
                k = daten[name][test]
                p = k["werte"]
                self.assertEqual(len(p), 101)
                self.assertTrue(all(0 <= a < b <= 1 for a, b in zip(p, p[1:])))
                self.assertAlmostEqual(2*p[0], k["alarm"])
                if name == "gemeinsam":
                    self.assertIsNone(k["mindestbetrag"])
                else:
                    i = int(k["mindestbetrag"])
                    self.assertTrue(p[i] < .8 < p[i+1])
