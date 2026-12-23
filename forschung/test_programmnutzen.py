"""Abgrenzung von Geld, Gebührenersparnis und nicht bewerteten Leistungen."""
import unittest

from forschung.simulation.ausgaben.modell import ORT as VORHER, posten
from forschung.simulation.finanzierung.pruefen import lesen, wechsel
from forschung.simulation.modell import JAHRE, WEGE
from forschung.simulation.nutzen.modell import (
    ABOS, KANAELE, KITA, ORT, PREISE, TAGE, anwenden, entlastung, essen, volumen)
from forschung.simulation.steuer.vergleich import PARTEIEN


def daten(name, ort=ORT):
    return lesen(ort/"ergebnisse"/(name+".csv"))


def ausgabe(p, k, jahr=2026):
    return next(z for z in posten(p, jahr) if z["posten"] == k)


class Programmnutzen(unittest.TestCase):
    def test_befreit_und_gewichtung(self):
        hh = [dict(w=w, kita=1., jung=1, alt=0, bezug=b) for w, b in ((1., True), (3., False))]
        k, s = essen(hh)
        self.assertEqual((k[0], s[0]), (0., 0.))
        self.assertAlmostEqual(k[1], KITA*4/3)
        self.assertAlmostEqual(s[1], 190*.73*TAGE*PREISE[0])
        self.assertAlmostEqual(TAGE, .41)

    def test_tarife(self):
        self.assertAlmostEqual(sum(ABOS), 170.8)
        for p, differenz in (("gruene", 9), ("linke", 49)):
            t = ausgabe(p, "ticket")
            self.assertAlmostEqual(volumen(p, t), 170.8*.624*differenz/1000)
            self.assertEqual(volumen(p, t, standard=1.), t["mehr"])
        self.assertEqual(volumen("spd", ausgabe("spd", "netz")), 0.)
        n = ausgabe("spd", "netz", 2027)
        self.assertAlmostEqual(volumen("spd", n), 3.65/2.98*122.13*82.5/3500*.6)
        self.assertEqual(volumen("spd", n, weitergabe=0.), 0.)
        with self.assertRaises(ValueError):
            volumen("spd", n, weitergabe=1.1)

    def test_buchungsgrenzen(self):
        hh = [dict(w=1.)]
        alt = dict(geld=[50.], budget=[60.], sonstige=1., staat={"x": -1.})
        v = {k: [10.] for k in KANAELE}
        e = anwenden(hh, alt, v)
        self.assertEqual(e["budget"], [100.])
        self.assertEqual(alt["budget"], [60.])
        self.assertEqual(e["sonstige"], .96)
        for k in ("geld", "staat"):
            self.assertEqual(e[k], alt[k])
        with self.assertRaises(ValueError):
            anwenden(hh, e, v)
        with self.assertRaises(ValueError):
            entlastung(hh, "spd", [ausgabe("spd", "mittag")], ([9000.], [0.]))
        with self.assertRaises(ValueError):
            entlastung(hh, "bsw", posten("bsw", 2026)*2, ([0.], [0.]))

    def test_vollstaendig(self):
        alt = {(r["partei"], r["jahr"], r["posten"]): float(r["mehr"])
               for r in daten("konten", VORHER) if r["fall"] == "ansatz"}
        konten = daten("konten")
        self.assertEqual(len(konten), 37*4)
        self.assertEqual(alt, {(r["partei"], r["jahr"], r["posten"]): float(r["aufwand"])
                               for r in konten})
        for r in konten:
            self.assertLessEqual(float(r["erspart"]), float(r["aufwand"]))
            if r["posten"] not in ("mittag", "ticket", "netz"):
                self.assertEqual(float(r["erspart"]), 0.)

    def test_replikation_und_saldo(self):
        alt = {(r["partei"], r["jahr"], r["weg"]): r for r in daten("jahre", VORHER)}
        neu = daten("jahre")
        self.assertEqual(len(neu), len(PARTEIEN)*len(JAHRE)*len(WEGE))
        for r in neu:
            a = alt.pop((r["partei"], r["jahr"], r["weg"]))
            for k in ("direkt", "umlage", "saldo", "schuld", "gini", "arm_rel", "kinder_fix"):
                self.assertEqual(a[k], r[k])
            self.assertAlmostEqual(float(r["erspart"]), sum(float(r[k]) for k in KANAELE), places=5)
            self.assertAlmostEqual(float(a["sonstige"])-float(r["sonstige"]), float(r["erspart"]), places=5)
            self.assertAlmostEqual(sum(float(r[k]) for k in ("haushalte", "betriebe", "ausland",
                                   "sonstige", "saldo", "zins")), 0., places=5)
        self.assertFalse(alt)

    def test_gruppen(self):
        alt = {(r["partei"], r["jahr"], r["weg"], r["gruppe"]): r for r in daten("gruppen", VORHER)}
        for r in daten("gruppen"):
            a = alt.pop((r["partei"], r["jahr"], r["weg"], r["gruppe"]))
            self.assertEqual(a["nach"], r["alt"])
            self.assertAlmostEqual(float(r["nach"])-float(r["alt"]), float(r["delta"]), places=5)
            self.assertLessEqual(float(r["eng"]), float(r["nach"]))
            self.assertLessEqual(float(r["nach"]), float(r["weit"]))
            if r["gruppe"] in ("Transferbezug", "Single", "Paar"):
                self.assertEqual(float(r["kita"])+float(r["schule"]), 0.)
            if r["partei"] in ("afd", "union", "fdp"):
                self.assertEqual(r["nach"], r["alt"])
            self.assertEqual(int(r["kippt"]), wechsel([float(r["alt"]), float(r["nach"])]))
        self.assertFalse(alt)
