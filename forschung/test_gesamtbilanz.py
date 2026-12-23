"""Unabhängige Summen- und Abgrenzungstests des eingefrorenen Vergleichs."""
import unittest
from collections import defaultdict
from itertools import product

from forschung.simulation.finanzierung.pruefen import lesen, wechsel
from forschung.simulation.gesamt.pruefen import ORT, demografie
from forschung.simulation.modell import JAHRE, WEGE
from forschung.simulation.steuer.vergleich import PARTEIEN
from forschung.simulation.finanzierung.rechnung import GRUPPEN


def daten(name):
    return lesen(ORT/"ergebnisse"/(name+".csv"))


def key(r):
    return r["partei"], int(r["jahr"])


class Gesamtbilanz(unittest.TestCase):
    def gleich(self, a, b):
        self.assertAlmostEqual(a, b, delta=0.00001)

    def test_staateinnahmen_und_ausgaben(self):
        basis = {r["partei"]: float(r["staat"]) for r in
                 lesen(ORT.parent/"steuer/bezug/ergebnisse/staat.csv") if r["lesart"] == "Programm"}
        posten = defaultdict(float)
        for r in lesen(ORT.parent/"nutzen/ergebnisse/konten.csv"):
            posten[key(r)] += float(r["aufwand"])
        z = daten("bausteine")
        self.assertEqual(len(z), 28)
        self.assertEqual(set(map(key, z)), set(product(PARTEIEN, JAHRE)))
        for r in z:
            p, j = key(r)
            self.gleich(float(r["steuer"]), basis[p])
            self.gleich(float(r["mehr"]), posten[p, j])
            self.gleich(float(r["grund"]), sum(float(r[k]) for k in
                        ("steuer", "lohn", "essen", "klima", "betrieb", "rente", "vermoegen")))
            self.gleich(float(r["erspart"]), sum(float(r[k]) for k in
                        ("kita", "schule", "ticket", "netz")))
            if p in ("afd", "union", "fdp"):
                self.assertEqual(float(r["erspart"]), 0.)

    def test_jahreskonten(self):
        z = {key(r): r for r in daten("bausteine")}
        reihen = daten("jahre")
        self.assertEqual(len(reihen), 112)
        lookup = {(*key(r), r["weg"]): r for r in reihen}
        for p, j, w in product(PARTEIEN, JAHRE, WEGE):
            r, b = lookup[p, j, w], z[p, j]
            alt = 0. if j == 2026 else float(lookup[p, j-1, w]["schuld"])
            self.gleich(float(r["zins"]), .01*alt)
            self.gleich(float(r["schuld"]), alt-float(r["saldo"]))
            self.gleich(float(r["direkt"]), float(b["grund"])+float(b["deckung"])-float(b["mehr"]))
            self.gleich(float(r["saldo"]), float(r["direkt"])+float(r["umlage"])-float(r["zins"]))
            self.gleich(sum(float(r[k]) for k in ("haushalte", "betriebe", "ausland", "sonstige",
                                                  "saldo", "zins")), 0.)
            self.gleich(float(r["haushalte"]), float(r["neu"])*49.108221/1000)
            self.gleich(float(b["erspart"]), (float(r["neu"])-float(r["ohne_ersparnis"]))*49.108221/1000)
            if w == "kredit":
                self.assertEqual(float(r["umlage"]), 0.)

    def test_gruppen_und_robustheit(self):
        alt = {(*key(r), r["gruppe"], r["weg"]): r for r in
               lesen(ORT.parent/"nutzen/ergebnisse/gruppen.csv")}
        neu = {(*key(r), r["gruppe"], r["weg"]): r for r in daten("gruppen")}
        self.assertEqual(len(neu), 2912)
        self.assertEqual(set(alt), set(neu))
        for k, r in neu.items():
            self.assertEqual(alt[k]["nach"], r["bisher"])
            self.assertLessEqual(float(r["eng"]), float(r["neu"]))
            self.assertLessEqual(float(r["neu"]), float(r["weit"]))
            if k[2] == "Transferbezug" and k[0] == "bsw":
                self.assertEqual(r["ohne_ersparnis"], r["neu"])
        werte = daten("robustheit")
        self.assertEqual(len(werte), 728)
        self.assertEqual({(*key(r), r["gruppe"]) for r in werte}, set(product(PARTEIEN, JAHRE, GRUPPEN)))
        for r in werte:
            v = [neu[(*key(r), r["gruppe"], w)] for w in WEGE]
            a, b = ([float(t[k]) for t in v] for k in ("bisher", "neu"))
            for k, arr in (("wechsel_alt", a), ("wechsel_neu", b), ("wechsel_beide", a+b)):
                self.assertEqual(int(r[k]), wechsel(arr))
            self.assertEqual(float(r["minimum"]), min(a+b))
            self.assertEqual(float(r["maximum"]), max(a+b))

    def test_keine_demografische_doppelbuchung(self):
        aus = daten("demografie")
        self.assertEqual(len(aus), 7)
        self.assertEqual(aus, list(demografie()))
        self.assertFalse((set(aus[0])-{"partei"}) & set(daten("jahre")[0]))
        for r in aus:
            self.gleich(float(r["zahlungen_bw_2070"])-float(r["restlast_bw_2070"]),
                        float(r["netto_bw_2070"]))
