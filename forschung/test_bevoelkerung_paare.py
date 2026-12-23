"""Verteilungsprüfung, Einzelabzüge und Reproduktion des Vergleichslaufs."""
from collections import Counter
import csv
from fractions import Fraction
import unittest

from bevoelkerung.paare import modell as mod, pruefen as pr
from programmauftrag.r2.abgleich.tarife import PROGRAMM, konto, sozial
from programmauftrag.r2.abgleich.transfers import Haushalt, anrechenbar, frei
from programmauftrag.r2.abgleich.wohnen import optionen, wg_lohn, wohngeld


class Paarloehne(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = pr.tabellen()
        cls.daten = pr.jahr.staende()["2025"]

    def test_verteilung(self):
        for gruppe, soll in (("Alle", 41108), ("Allein", 17327)):
            for art in ("Netto", "Ohne bekannten Mietwert"):
                z = [a for a in self.t["verteilung"] if a["Gruppe"] == gruppe and a["Variante"] == art]
                self.assertEqual(len(z), 11)
                self.assertEqual(sum(a["Tausend"] for a in z), soll)
                self.assertEqual(z[-1]["Differenz_kumuliert_pp"], 0)
                self.assertEqual(sum(a["Gewicht"] for a in z),
                                 sum(f.h.gewicht for f in self.daten if gruppe == "Alle" or f.h.typ == gruppe))
        self.assertEqual(sum(a["Auswertbar"] for a in self.t["abdeckung"]), 30759381)

    def test_gewichte_und_lohnsumme(self):
        basis = {f.h.id: f.h for f in self.daten}
        for name in mod.VARIANTEN:
            masse, beide, teilbar = Counter(), Counter(), Counter()
            for f, i, zweit, quelle in mod.aufteilen(self.daten, name):
                h = f.h
                self.assertEqual((h.erwerb, h.brutto, h.netto), (basis[i].erwerb, basis[i].brutto, basis[i].netto))
                masse[i] += h.gewicht
                if quelle:
                    teilbar[h.typ] += h.gewicht
                if zweit:
                    self.assertLess(zweit, h.erwerb*1200)
                    beide[h.typ] += h.gewicht
            self.assertEqual(masse, {i: h.gewicht for i, h in basis.items()})
            if name in ("Paarmodell", "Nach Lohnanteil"):
                for typ, q in mod.QUOTEN.items():
                    self.assertAlmostEqual(beide[typ]/teilbar[typ], float(q), delta=0.00001)

    def test_partneranteil_auch_mit_einverdienern(self):
        basis = {f.h.id: f.h for f in self.daten}
        tab = {(a["Typ"], int(a["Ab"])): a for a in mod.lesen("loehne")}
        for z in self.t["profile"]:
            if z["Lohn2"]:
                h = basis[z["Elternprofil"]]
                self.assertEqual(z["Lohn1"]+z["Lohn2"], h.erwerb*1200)
                row = tab[z["Quelle"], h.ab]
                x, y = (mod.wert(row[k]) for k in ("Haupt", "Partner"))
                ziel = Fraction(y*h.erwerb*1200*h.gewicht, (x+y)*z["Gewicht"])
                self.assertLessEqual(abs(ziel-z["Lohn2"]), Fraction(1, 2))

    def test_auswahl_und_reproduktion(self):
        with (pr.jahr.ORT/"ergebnisse"/"vergleich.csv").open(encoding="utf-8") as datei:
            alt = {(z["Weg"], z["Partei"]): z for z in csv.DictReader(datei, delimiter=";") if z["Stufe"] == "2025"}
        self.assertEqual(len(self.t["vergleich"]), 21*len(mod.VARIANTEN))
        for z in self.t["vergleich"]:
            a = alt[z["Weg"], z["Partei"]]
            self.assertEqual((z["Elternprofile"], z["Gewicht"]), (int(a["Profile"]), int(a["Gewicht"])))
            if z["Stufe"] == "Ein Lohn":
                for k, v in a.items():
                    if k != "Stufe":
                        self.assertEqual("" if z[k] is None else str(z[k]), v)
        for z in self.t["grenzen"]:
            self.assertIsNone(z["Mittel"])
            self.assertEqual(z["Elternprofile"], 196)
            self.assertLessEqual(z["Untergrenze"], z["Obergrenze"])
        for z in self.t["transfer"]:
            self.assertEqual(z["Vorteil"]+z["Staat"]+z["Handel"], 0)
            self.assertEqual(z["Bezug_neu"]-z["Bezug_alt"], z["Grundzahlung"]+z["Wohngeld"]+z["KiZ"])

    def test_beitragsgrenzen_und_symmetrie(self):
        for p in ("", *pr.pr.PARTEIEN):
            x = konto(10000000, 0, 2, 1, p, PROGRAMM, zweit=4000000)
            self.assertEqual(x, konto(10000000, 0, 2, 1, p, PROGRAMM, zweit=6000000))
            self.assertEqual(-x["Beiträge"], sum(sozial(v, 1, p, PROGRAMM)[0] for v in (4000000, 6000000)))
            self.assertEqual(x["Kindergeld"], konto(10000000, 0, 2, 1, p, PROGRAMM)["Kindergeld"])
        with self.assertRaises(ValueError):
            konto(10000000, 0, 1, 1, "", PROGRAMM, zweit=3000000)

    def test_freibetraege(self):
        h = Haushalt(2, (4,), 77600)
        z = konto(2400000, 0, 2, 1, "", PROGRAMM, zweit=1200000)
        arbeit = anrechenbar(h, 2400000, 0, z, "", PROGRAMM, nettolohn=160000, zweit=1200000)[0]
        self.assertEqual(arbeit, 160000-2*frei(100000, 1))
        wg = optionen(h, 2400000, 0, z, "", PROGRAMM, 65000, zweit=1200000)[1]
        y = 2*wg_lohn(1200000, 123000, False)//12
        self.assertEqual(wg, wohngeld(3, 65000, y, PROGRAMM))
        self.assertGreater(wg, 0)
