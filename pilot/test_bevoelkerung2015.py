"""Verteilungsabgleich, unabhängige Zielgrößen und Übergänge der Kunstbevölkerung."""
import json
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import bevoelkerung as b
from pilot.pruefungen.lohn2015.ruecktest.simulation import modell as m


class Bevoelkerung(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads(b.DATEN.read_text(encoding="utf-8"))
        cls.alt = list(m.panel(2015, 24))
        cls.ps = b.aufbau(cls.alt, cls.d)
        cls.neu = b.pruefe_panel(cls.ps, cls.d["wochen"])

    def test_ausgangsgruppe_und_nebenjobs(self):
        self.assertEqual(len(self.ps), 1584)
        self.assertEqual(self.neu["unter"]["alle"]["n"], 720)
        for a, p in zip(self.alt, self.ps):
            self.assertEqual((a.id, a.region, a.branche), (p.id, p.region, p.branche))
            self.assertEqual(m.zuteilung(a)[0] == "betroffen", m.zuteilung(p)[0] == "betroffen")
            self.assertEqual(a.vor[-1][1:], p.vor[-1][1:])
            j = p.vor[-1][0]
            self.assertEqual(j.form == "kurz", j.brutto <= 45000)
            self.assertEqual(j.form == "voll", j.zeit >= 30*4.33)

    def test_momente(self):
        for gruppe in ["unter", "nah"]:
            v = self.neu[gruppe]
            for a, ziel in zip(v["alle"]["anteile"], self.d[gruppe]["anteile"]):
                self.assertLess(abs(a-ziel), .15)
            for art in ["sv", "mini", "alle"]:
                for k, tol in [("lohn", .01), ("stunden", .05)]:
                    for x, y in zip(v[art][k], self.d[gruppe][art][k]):
                        self.assertLess(abs(x-y), tol)
        self.assertAlmostEqual(self.neu["unter"]["alle"]["monat"][0], 774.18, places=2)

    def test_zurueckgehaltene_groessen(self):
        daten = json.loads(b.DATEN.read_text(encoding="utf-8"))
        for g in ("unter", "nah"):
            del daten[g]["alle"], daten[g]["mini"]["monat"], daten[g]["sv"]["monat"]
        del daten["bonin"], daten["burauel"]
        self.assertEqual(self.ps, b.aufbau(self.alt, daten))

    def test_uebergang_vorher(self):
        for profil in [self.d["bonin"], self.d["burauel"], b.jahresprobe(self.d)]:
            markt = b.Markt(profil, self.ps)
            for zeile in markt.matrix:
                self.assertGreaterEqual(min(zeile), 0)
                self.assertAlmostEqual(sum(zeile), 1)
            berechnet = b.potenz(markt.matrix, profil.get("dauer", 24))
            for z, soll in zip(berechnet, profil["vorher"]):
                for wert, ziel in zip(z, soll):
                    self.assertAlmostEqual(wert, ziel/sum(soll), places=8)
            self.assertEqual(markt.matrix, b.Markt(dict(profil, nachher=None), self.ps).matrix)

    def test_kontrolle_ist_keine_anpassung(self):
        markt = b.Markt(self.d["bonin"], self.ps)
        anteil = b.potenz(markt.matrix, 12)[1][1]
        self.assertGreater(anteil-self.d["bonin"]["ein_jahr"][1][1]/100, .1)
        self.assertTrue(set(b.LERNEN).isdisjoint(b.STARTS))

    def test_unzulaessige_matrix(self):
        for fall in [[], [[0, 100]], [[-1, 101], [50, 50]], [[95, 10], [10, 90]]]:
            with self.assertRaises(ValueError):
                b.monatlich(fall)

    def test_angebote(self):
        for name in ("bonin", "burauel"):
            markt = b.Markt(self.d[name], self.ps)
            for z in range(1, len(markt.matrix)):
                for f in m.FORMEN:
                    for w in range(775, 1051):
                        j = m.Job("H", "A", *markt.angebot(z, f, w))
                        self.assertEqual(markt.klasse(j), z)
            j = self.ps[0].vor[-1][0]
            self.assertEqual(markt.ziel(j, markt.abgang(j)-1), 0)
            self.assertNotEqual(markt.ziel(j, markt.abgang(j)), 0)
            self.assertEqual(markt.ziel(None, 0), 0)
            self.assertNotEqual(markt.ziel(None, 9999), 0)

    def test_gleiche_pfade_bis_zum_eingriff(self):
        for name in ("bonin", "burauel"):
            markt = b.Markt(self.d[name], self.ps)
            umfeld = b.r.umgebung(2015, 24)
            for p in self.ps[:40]:
                a, b1, c = [list(m.verlauf(p, 2015, regel, umfeld, markt=markt))
                            for regel in (m.OHNE, m.REAKTION, b.r.NEUTRAL)]
                i = m.NACH.index(m.T)
                self.assertEqual(a[:i], b1[:i])
                self.assertEqual([bool(x) for x in a], [bool(x) for x in c])

    def test_ungueltiger_zeitraum(self):
        with self.assertRaises(ValueError):
            b.monatlich(self.d["bonin"]["vorher"], 0)

    def test_export_und_stichtag(self):
        import csv
        from tempfile import TemporaryDirectory
        from pilot.pruefungen.lohn2015.ruecktest.simulation import stichtag
        with TemporaryDirectory() as ort:
            datei = b.Path(ort) / "Kunstpersonen.csv"
            b.export(datei)
            with datei.open(encoding="utf-8-sig") as f:
                daten = list(csv.DictReader(f, delimiter=";"))
            self.assertEqual(len(daten), len(self.ps))
            self.assertEqual(len({z["Kunst-ID"] for z in daten}), len(self.ps))
            self.assertEqual(sum(z["Gruppe"] == "unter 8,50" for z in daten), 720)
        self.assertEqual(len(stichtag.MONATE), 24)
        self.assertEqual(stichtag.MONATE[0], "2014-07")
        self.assertEqual(stichtag.MONATE[-1], "2016-06")
        markt = b.Markt(self.d["bonin"], self.ps)
        euro, ohne, _ = stichtag.lauf(self.ps[:50], markt, [(0, 0), (0, 0)], 2015)
        self.assertEqual(euro, 0.)
        self.assertTrue(0 <= ohne <= 1)
