"""Anträge, Mischungen, Gewichte und Ergebnisabgleich für den Bezugslauf."""
from dataclasses import replace
from math import fsum
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from forschung.simulation.steuer.bestand import FAMILIEN, MENSCHEN, bestand, lesen, referenz
from forschung.simulation.steuer.bezug.antrag import Bezug, VOLL, weiterleiten
from forschung.simulation.steuer.bezug.familien import (GS, KIZ, WOHN, antragsmodell, population,
                                                         streuen)
from forschung.simulation.steuer.bezug.gewichte import loesen
from forschung.simulation.steuer.bezug.kontrolle import kontrolle, quantil, vorgaben
from forschung.simulation.steuer.bezug.pruefen import ansicht
from forschung.simulation.steuer.regeln import HILFEN, PROGRAMM, Fall, Paket, Person
from forschung.simulation.steuer.vergleich import (ALLE, DEZILE, NULL, PARTEIEN, lauf, raenge,
                                                   referenzzeilen)


def tabelle(name):
    return lesen("simulation/steuer/bezug/ergebnisse/"+name+".csv")


class Antragswege(unittest.TestCase):
    f = Fall((Person(lohn=2250000),), (4, 13))
    geld = (0, 0, 200*1200, 400*1200)

    def test_intervalle_und_randquoten(self):
        for betrag in (self.geld, (0, 0, 230000, 5000), (0, 41200, 83200, 0),
                       (850000, 0, 0, 0), (0, 0, 0, 0)):
            for q in (Bezug(), Bezug(-.10), Bezug(.10), Bezug(bindung=0), Bezug(bindung=1), VOLL):
                teile = list(q(self.f, NULL, betrag))
                self.assertEqual((teile[0][0], teile[-1][1]), (0, 1))
                for i, (a, b, ja) in enumerate(teile):
                    self.assertLess(a, b)
                    if i:
                        self.assertEqual(a, teile[i-1][1])
                    self.assertTrue(all(not y or x for y, x in zip(ja, betrag)))
                for j, p in enumerate(q.quoten(self.f, NULL, betrag)):
                    self.assertAlmostEqual(p, sum(b-a for a, b, ja in teile if ja[j]), places=12)

    def test_kiz_und_wohngeld_koennen_einzeln_eintreten(self):
        for rho in (0., .5, 1.):
            q = Bezug(bindung=rho)
            x, y = q.quoten(self.f, NULL, self.geld)[2:]
            masse = {ja[2:]: b-a for a, b, ja in q(self.f, NULL, self.geld)}
            self.assertAlmostEqual(masse[True, True], rho*min(x, y)+(1-rho)*x*y)
            if rho < 1:
                self.assertEqual(len(masse), 4)

    def test_hoeherer_anspruch_und_kinderalter(self):
        q = Bezug()
        def bg(f, euro):
            return q.quoten(f, NULL, (1200*euro, 0, 0, 0))[0]
        self.assertLess(bg(self.f, 100), bg(self.f, 300))
        self.assertGreater(bg(replace(self.f, alter=(3, 13)), 300), bg(self.f, 300))
        self.assertEqual(bg(Fall((Person(),)), 600), 1)
        self.assertEqual(bg(self.f, 0), 0)

    def test_weiterleitung_nur_beim_wechsel(self):
        f = Fall((Person(lohn=420000),), (7,))
        m = Paket("union", PROGRAMM)
        alt = referenz(f)[1]
        self.assertGreater(alt[0], 0)
        q = Bezug()
        self.assertEqual(list(weiterleiten(q, f, m, alt)), list(q(f, m, alt)))
        self.assertEqual(list(weiterleiten(q, f, m, (0,)*4)), [(0., 1., (False,)*4)])
        schalter = list(weiterleiten(q, f, m, self.geld))
        self.assertAlmostEqual(sum(b-a for a, b, ja in schalter), 1)
        self.assertGreaterEqual(sum(b-a for a, b, ja in schalter if ja[2] and ja[3]),
                                q.quoten(f, NULL, alt)[0])

    def test_unzulaessige_pfade(self):
        for fun in (lambda: Bezug(bindung=1.1), lambda: Bezug(wg_anstieg=1.1),
                    lambda: list(Bezug()(self.f, NULL, (1, 0, 1, 0))),
                    lambda: list(Bezug()(self.f, NULL, (-1, 0, 0, 0))),
                    lambda: loesen([[2, 1], [4, 2]], [1, 2])):
            with self.assertRaises(ValueError):
                fun()


class Familienabgleich(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q = antragsmodell()
        cls.daten = population(cls.q)
        cls.zeilen = list(referenzzeilen(cls.daten, cls.q))

    def test_streuungen_erhalten_ausgangsmasse(self):
        for h in bestand(kalibriert=False):
            teil = list(streuen([h]))
            self.assertAlmostEqual(fsum(t.w for t in teil), h.w)
            for name in ("warm", "brutto"):
                self.assertAlmostEqual(fsum(t.w*getattr(t.fall, name) for t in teil),
                                       h.w*getattr(h.fall, name), places=6)
            if h.spitze or not h.fall.alter:
                self.assertEqual(teil, [h])

    def test_ausgangsverteilung_ohne_reformwerte(self):
        with patch("forschung.simulation.steuer.vergleich.lesen", side_effect=AssertionError):
            roh = bestand(kalibriert=False)
            self.assertEqual({h.id: h.w for h in roh if h.spitze},
                             {h.id: h.w for h in self.daten if h.spitze})
            zielwerte = list(vorgaben(self.daten, self.q))
            self.assertEqual(len(zielwerte), 52)
            for r in zielwerte:
                self.assertAlmostEqual(r["ziel"], r["wert"], places=6)
            self.assertAlmostEqual(sum(z.w for z in self.zeilen), sum(FAMILIEN.values()))
            self.assertTrue(all(h.w > 0 for h in self.daten))

    def test_bezug_aus_tatsaechlichen_zahlungen(self):
        zeilen = self.zeilen
        def zahl(k, faktor=lambda f: 1):
            return fsum(z.w*faktor(z.h.fall) for z in zeilen if z.konto[7+k] > 0)
        self.assertAlmostEqual(zahl(0), 2.825108)
        self.assertAlmostEqual(zahl(0, lambda f: len(f.alter)), 1.750005)
        self.assertAlmostEqual(zahl(1, lambda f: len(f.erw)), GS)
        self.assertAlmostEqual(zahl(2), WOHN)
        self.assertAlmostEqual(zahl(3), KIZ)
        self.assertAlmostEqual(fsum(z.w*z.konto[9] for z in zeilen)/WOHN/1200, 296, places=5)
        self.assertAlmostEqual(fsum(z.w*z.konto[10] for z in zeilen)/1e5, 3.27906)
        self.assertFalse(any(any(z.konto[7:9]) and any(z.konto[9:11]) for z in zeilen))

    def test_unteres_quantil_bei_exakter_bindung(self):
        for delta in (-1e-13, 0., 1e-13):
            self.assertEqual(quantil([(100, 1+delta), (102, 1-delta)], .5), 100)
        self.assertEqual(quantil([(100, .999999), (102, 1.000001)], .5), 102)

    def test_reservierte_kontrollwerte(self):
        werte = list(kontrolle(self.daten, self.q, [{"gini": .3}]))
        luecke = next(r for r in werte if r["gruppe"] == "Kinder" and r["merkmal"] == "luecke")
        self.assertEqual(luecke["art"], "Kontrolle")
        self.assertLess(abs(luecke["ziel"]-luecke["neu"]), abs(luecke["ziel"]-luecke["vorher"]))
        self.assertGreater(abs(luecke["ziel"]-luecke["neu"]), .01)
        self.assertFalse(any("78,3" in r["merkmal"] or "80,8" in r["merkmal"]
                             for r in vorgaben(self.daten, self.q)))

    def test_gemeinsamer_rang_nullreform(self):
        zeilen = list(raenge(self.zeilen))
        self.assertEqual({z.h.id for z in zeilen}, {h.id for h in self.daten})
        for d in DEZILE:
            self.assertAlmostEqual(fsum(z.w*(len(z.h.fall.erw)+len(z.h.fall.alter))
                                        for z in zeilen if z.dezil == d), MENSCHEN/10)
        for r in lauf(zeilen, NULL, bezugsmodell=self.q):
            self.assertTrue(all(v == 0 for v in r.values()))


class Gegenrechnungen(unittest.TestCase):
    def test_zerlegung_aller_119_abstaende(self):
        alt = {(r["partei"], r["gruppe"]): r for r in lesen("simulation/steuer/ergebnisse/vergleich.csv")}
        neu = {(r["partei"], r["gruppe"]): r for r in tabelle("vergleich")}
        rows = tabelle("aenderung")
        self.assertEqual(len(rows), len(ALLE)*len(PARTEIEN))
        for r in rows:
            i = r["partei"], r["gruppe"]
            self.assertEqual((alt[i]["saldo"], neu[i]["saldo"]), (r["vorher"], r["neu"]))
            self.assertEqual(r["ifo"], alt[i]["ifo"])
            self.assertEqual(r["ifo"], neu[i]["ifo"])
            for links in (("bezug", "bestand"), (*HILFEN, "uebrig")):
                self.assertAlmostEqual(sum(float(r[k]) for k in links), float(r["aenderung"]), places=5)
            self.assertAlmostEqual(abs(float(r["abstand_alt"]))-abs(float(r["abstand_neu"])),
                                   float(r["naeher"]), places=5)

    def test_lokaler_export_behaelt_kleinste_gewichte(self):
        with TemporaryDirectory() as ort:
            ziel = Path(ort)
            ansicht({"bevoelkerung": [dict(id="Testprofil", gewicht_mio=2.5e-14)],
                     "faelle": [dict(id="Testprofil", mio=3.0e-16)]}, ziel)
            for name, wert in (("bevoelkerung", 2.5e-14), ("faelle", 3.0e-16)):
                zeilen = (ziel/(name+".csv")).read_text().splitlines()
                self.assertEqual(len(zeilen), 2)
                self.assertEqual(float(zeilen[1].split(";")[1]), wert)
            html = (ziel/"index.html").read_text()
            self.assertNotIn("Testprofil", html)
            self.assertNotIn("/*DATEN*/", html)

    def test_einfluss_von_ursprungsprofilen(self):
        rollen = {(r["partei"], r["gruppe"]): r["saldo"] for r in tabelle("vergleich")}
        rows = tabelle("einfluss")
        self.assertEqual(len(rows), 7*6)
        for p in PARTEIEN:
            self.assertEqual(sum(int(r["ursprung"]) for r in rows if r["partei"] == p), 5243)
        for r in rows:
            self.assertEqual(r["saldo"], rollen[r["partei"], r["gruppe"]])
            self.assertLessEqual(float(r["minimum"]), float(r["saldo"]))
            self.assertGreaterEqual(float(r["maximum"]), float(r["saldo"]))
            self.assertTrue(0 < float(r["max_prozent"]) <= float(r["top5_prozent"]) <= 100)

    def test_vollstaendige_varianten_und_konten(self):
        main = {r["partei"]: r for r in tabelle("vergleich") if r["gruppe"] == "Gesamt"}
        for r in tabelle("folge"):
            self.assertEqual(r["steuer"], main[r["partei"]]["saldo"])
        varianten = tabelle("varianten")
        self.assertEqual(len({(r["partei"], r["gruppe"], r["variante"]) for r in varianten}), 11*119)
        for r in tabelle("staat"):
            self.assertAlmostEqual(sum(float(r[k]) for k in ("haushalte", "arbeitgeber", "staat")),
                                   0, places=5)
        for r in tabelle("bezug"):
            self.assertAlmostEqual(float(r["anspruch"])-float(r["bezug"]), float(r["offen"]), places=5)
            if r["quote"]:
                self.assertTrue(0 <= float(r["quote"]) <= 100)
