"""Intervallvergleich mit bekannter Wahrheit und unabhängigen Sollrechnungen."""
import json
from math import atan, cos, pi, sin, sqrt
from random import Random
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import unsicherheit as u, vergleich


class Intervalle(TestCase):
    def test_t_quantile_zweiseitig(self):
        # t = sqrt(df) tan(x) transformiert die Dichte in ein Vielfaches von cos(x)^(df-1).
        def integral(x, df):
            wert = x
            for n in range(2, df, 2):
                wert = (sin(x)*cos(x)**(n-1)+(n-1)*wert)/n
            return wert

        for df in (7, 23):
            flaeche = integral(atan(u.T[df]/sqrt(df)), df)/integral(pi/2, df)
            self.assertAlmostEqual(flaeche, .975, places=12)

    def test_gewichtete_regionen_und_acht_bloecke(self):
        # Vier Blöcke mit +100, vier mit −100. Regionale Gewichte 24, 30, 36.
        x, bereiche = u.intervalle([100]*12+[-100]*12, 99, Random(45))
        self.assertEqual(x, 0)
        self.assertAlmostEqual(bereiche["block_t"][0], -u.T[7]*100/sqrt(7))
        se = 100*sqrt(24/23*8*(24**2+30**2+36**2))/720
        self.assertAlmostEqual(bereiche["region_t"][1], u.T[23]*se)
        x, _ = u.intervalle([90, 0, 0]*8, 99, Random(45))
        self.assertEqual(x, 24)

    def test_affine_transformation(self):
        y = [i**2-5 for i in range(24)]
        a, b = u.transformation(u.FAELLE["kombiniert"], 2500, 400)
        self.assertEqual(a, .6)
        self.assertAlmostEqual(b, .6*(2500+400-1500-2000+4000/3))
        x, vorher = u.intervalle(y, 99, Random(3))
        z, nachher = u.intervalle([a*j+b for j in y], 99, Random(3))
        self.assertAlmostEqual(z, a*x+b)
        for k in u.METHODEN:
            for i in (0, 1):
                self.assertAlmostEqual(nachher[k][i], a*vorher[k][i]+b)

    def test_ausfaelle_und_gruppentausch(self):
        # Von vier gleich gewichteten Beobachtungen fehlt eine mit −40 Euro.
        a, b = u.transformation(u.FAELLE["ausfall"], 0, 700)
        self.assertEqual((a, b), (1, (4000+4000-4000)/3))
        a, b = u.transformation(u.FAELLE["messfehler"], 2500, 700)
        self.assertEqual(b, (4*2500-2500)/5)
        self.assertEqual(a, .6)
        self.assertEqual(u.transformation(u.FAELLE["trend"], 2500, 0), (1, -1000))

    def test_struktur_und_annahmebereiche(self):
        aufruf = ((1000, 2000), (-500, 500), (0, 500))
        self.assertEqual(u.grenzen(*aufruf), dict(unten_cent=500, oben_cent=3000, richtung="positiv"))
        self.assertIsNone(u.grenzen((1000, 2000), (-500, 1000), (0, 500))["richtung"])
        self.assertIsNone(u.grenzen((1000, 2000), None, (0, 500)))
        self.assertEqual(u.grenzen((-2000, -1000), (0, 0), (0, 500))["richtung"], "negativ")
        for methode in u.METHODEN:
            for name in ("gemeinsam", "messfehler", "ausfall", "trend", "kombiniert"):
                self.assertIsNone(u.wirkungsbereich(u.FAELLE[name], methode, *aufruf))
            erlaubt = u.wirkungsbereich(u.FAELLE["branche"], methode, *aufruf)
            self.assertEqual(erlaubt is not None, methode == "block_t")

    def test_unvollstaendige_eingaben(self):
        for y in ([0]*23, [0]*23+[float("nan")]):
            with self.assertRaises(ValueError):
                u.intervalle(y, 99, Random(1))
        for paar in ((0, -1), (0, float("inf")), (True, 1)):
            with self.assertRaises(ValueError):
                u.grenzen((1, 2), paar, (0, 5))
        for n, b in ((1, 99), (5, 79), (2.5, 100)):
            with self.assertRaises(ValueError):
                u.vergleich(17, n, b)


class Versuch(TestCase):
    def test_bisherige_bootstrap_rechnung(self):
        neu = u.vergleich(1701, 80, 99)["versuche"]
        for name, sd in (("regional", 0), ("gemeinsam", 1200)):
            alt = vergleich.praezision(1701, laeufe=80, ziehungen=99, gemeinsam=sd)
            for k, v in alt["ablehnung_je_wirkung_cent"].items():
                bericht = neu[name][k]["bootstrap"]
                self.assertEqual(bericht["ablehnung"], v["anteil"])
                self.assertAlmostEqual(bericht["halbbreite_cent"], alt["halbbreite_cent"])
                self.assertAlmostEqual(bericht["bias_cent"], alt["verzerrung_cent"])
                self.assertEqual(bericht["abdeckung"], alt["abdeckung"]["anteil"])

    def test_reproduzierbarkeit_und_diagnosen(self):
        daten = u.vergleich(21, 12, 99)
        self.assertEqual(daten, u.vergleich(21, 12, 99))
        json.dumps(daten, allow_nan=False)
        self.assertFalse(daten["freigabe"])
        self.assertIsNone(daten["empirisch"])
        self.assertEqual(len(daten["versuche"]), 8)
        for fall in daten["versuche"].values():
            for wirkung, reihe in fall.items():
                for v in reihe.values():
                    self.assertFalse(v["freigabe"])
                    self.assertEqual(v["n"], 12)
                    self.assertAlmostEqual(v["mehrabdeckung"],
                                           v["abdeckung"]-reihe["bootstrap"]["abdeckung"])
                    if wirkung == "0":
                        self.assertAlmostEqual(v["abdeckung"]+v["ablehnung"], 1.)
                        self.assertIsNone(v["falsche_richtung"])
                    else:
                        self.assertLessEqual(v["falsche_richtung"], v["ablehnung"])
