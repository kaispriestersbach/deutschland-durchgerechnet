"""Reproduktion, getrennte Fortschreibung und gleiche Nenner für #92 und #81."""
import csv
from fractions import Fraction
import unittest

from bevoelkerung.jahr2025 import modell as mod, pruefen as neu
from bevoelkerung.steuer import pruefen as alt
from programmauftrag.r2.abgleich.transfers import Haushalt, bedarf


class Fortschreibung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = mod.staende()
        cls.t = neu.tabellen()

    def test_quellen_und_zeitbezug(self):
        r = mod.faktoren()
        self.assertEqual(len(mod.lesen("evs")), 40)
        self.assertEqual(r["Lohn"], Fraction(1000, 799))
        self.assertEqual(r["F"], Fraction(9097576, 6287757)*Fraction(408066, 416627))
        self.assertEqual(r["F4"], Fraction(2131450, 1711752)*Fraction(408066, 416627))
        self.assertEqual(r["Haus"], Fraction(1492, 1173))
        self.assertEqual(mod.familienfaktor("4+"), Fraction(1020, 813))
        self.assertEqual(mod.familienfaktor("Anzahl offen"), Fraction(255, 194))

    def test_bmas(self):
        self.assertEqual(mod.KDU_25.keys(), alt.KDU.keys())
        for key, soll in zip([(1, 0), (2, 0), (1, 1), (1, 2), (2, 1), (2, 2), (2, 3)],
                             [98200, 157100, 174268, 223468, 214500, 265400, 335300]):
            n, k = key
            h = Haushalt(n, (4, 12, 15)[:k], 100*mod.KDU_25[key])
            self.assertEqual(bedarf(h), soll)

    def test_profile(self):
        basis = self.daten["2018"]
        for daten in self.daten.values():
            self.assertEqual(len(daten), 303)
            self.assertEqual(sum(f.h.gewicht for f in daten), 40626000)
            for x, y in zip(basis, daten):
                a, b = x.h, y.h
                self.assertEqual((x.quelle, x.null_belegt, a.id, a.ab), (y.quelle, y.null_belegt, b.id, b.ab))
                for feld in ("erwerb", "vermoegenseinkommen", "kindergeld_mittel", "algii"):
                    self.assertEqual(getattr(a, feld) is None, getattr(b, feld) is None)
                self.assertGreaterEqual(mod.frei(b), 0)
                self.assertGreaterEqual(b.brutto, b.netto)
        for f, g, h in zip(basis, self.daten["Ströme"], self.daten["2025"]):
            self.assertEqual(f.h.bestand, g.h.bestand)
            self.assertEqual(g.h.brutto, h.h.brutto)
            self.assertEqual(h.h.erwerb, mod.skalieren(f.h.erwerb, Fraction(1000, 799)))
            self.assertEqual(h.h.sonstiges_brutto, mod.skalieren(f.h.sonstiges_brutto, Fraction(1319, 1040)))
            self.assertEqual(h.h.nahrung, mod.skalieren(f.h.nahrung, Fraction(1509, 1062)))

    def test_fruehere_rechnung(self):
        with (alt.ORT/"ergebnisse"/"vergleich.csv").open(encoding="utf-8") as datei:
            quelle = {(z["Stufe"], z["Weg"], z["Partei"]): z for z in csv.DictReader(datei, delimiter=";")}
        for z in self.t["vergleich"]:
            if z["Stufe"] == "2018":
                key = "Fein" if z["Weg"] == alt.FEST else "Erweitert"
                a = quelle[key, z["Weg"], z["Partei"]]
                for feld in ("Gewicht", "Mittel", "Profile"):
                    self.assertEqual(z[feld], float(a[feld]))

    def test_vergleich(self):
        self.assertEqual(len(self.t["vergleich"]), 42)
        for z in self.t["vergleich"]:
            self.assertAlmostEqual(z["Mittel"]+z["Staat"]+z["Handel"], 0, delta=0.02)
            if z["Weg"] == alt.FEST:
                self.assertEqual(z["Profile"], 208)
                self.assertIsNone(z["Bedarfsleistungen"])
            else:
                self.assertEqual(z["Profile"], 178 if z["Stufe"] == "2018" else 183)
                self.assertAlmostEqual(z["Bezug_neu"]-z["Bezug_alt"], z["Bedarfsleistungen"], delta=0.02)
        for z in self.t["grenzen"]:
            self.assertIsNone(z["Mittel"])
            self.assertEqual(z["Profile"], 196)
            self.assertLessEqual(z["Untergrenze"], z["Obergrenze"])
        for z in self.t["zerlegung"]:
            if z["Weg"] != alt.FEST:
                self.assertEqual(z["Profile"], 178)
                if z["Stufe"] != "2025":
                    self.assertEqual(z["Gewicht"], 28018601)

    def test_auswahl(self):
        profile = self.t["haushalte"]
        neu = [z for z in profile if z["Status_alt"] != z["Status_neu"]]
        self.assertEqual(len(neu), 5)
        self.assertTrue(all(z["algii"] is None and z["Status_neu"] == "Unabhängig vom Fehlwert" for z in neu))
        for z in self.t["transfer"]:
            self.assertEqual(z["Bezug_neu"]-z["Bezug_alt"], z["Grundzahlung"]+z["Wohngeld"]+z["KiZ"])
            self.assertEqual(z["Vorteil"]+z["Staat"]+z["Handel"], 0)
