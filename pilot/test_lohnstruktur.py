from fractions import Fraction
import unittest

from pilot.lohnstruktur import bericht, rechnung, zerlegen


class Jobstruktur(unittest.TestCase):
    def test_tabellenkontrolle(self):
        r = bericht()
        self.assertIsNone(r["kausale_wirkung"])
        self.assertEqual(r["abweichung_zeilensumme_tausend"], [-1, 0])
        q = rechnung()
        self.assertEqual(q["vorher"], Fraction(884*401 + 880*238 + 2209*90, 39730))
        self.assertEqual(q["nachher"], Fraction(322*363 + 500*242 + 1085*82, 19070))
        self.assertEqual(q["stunden"] + q["anteile"], q["differenz"])
        for k in ("stunden", "anteile"):
            lo, hi = r["werte"][k]["nur_druckrundung"]
            self.assertLess(lo, q[k])
            self.assertLess(q[k], hi)
            self.assertLess(hi, 0)

    def test_komposition(self):
        a, b = [1, 2, 1], [1, 1, 2]
        h, k = [40, 20, 10], [41, 21, 11]
        self.assertEqual(zerlegen([a, b], [h, h])["stunden"], 0)
        self.assertEqual(zerlegen([a, a], [h, k])["anteile"], 0)
        for key in ("stunden", "anteile", "differenz"):
            self.assertEqual(zerlegen([a, b], [h, k])[key], -zerlegen([b, a], [k, h])[key])
        with self.assertRaises(ValueError):
            zerlegen([a, [1, 2, 0]], [h, k])
