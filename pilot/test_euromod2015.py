"""Offline-Prüfung der Schnittstelle. Testwerte sind keine EUROMOD-Belege."""
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import euromod_abgleich as e
from pilot.pruefungen.lohn2015.ruecktest.simulation.haushaltspruefung import Fall


class Euromod(TestCase):
    def setUp(self):
        self.panel = {1: Fall(2015, 1, "paar_teil", (30000, 20000), 40000, 50000, 1)}
        self.rows = [{**dict.fromkeys(e.AUSGABE, 0), **p} for p in e.personen(self.panel)]
        self.rows[0]["bch00_s"] = 188.
        self.rows[1].update(tsceehl_s=82., tsceeci_s=11.75, tsceepi_s=93.5,
                            tsceeui_s=15., tscee_s=202.25)

    def test_paar(self):
        a, b, k = self.rows
        self.assertEqual((a["idpartner"], b["idpartner"]), (12, 11))
        self.assertEqual((k["idmother"], k["idfather"], k["dag"]), (11, 12, 4))
        self.assertEqual((a["yem"], b["yem"], k["yem"]), (500., 1000., 0.))
        bilanz = e.vergleichen(self.panel, reversed(self.rows), True)
        self.assertEqual(bilanz["KG"]["gleich"], 1)
        self.assertEqual(bilanz["SV"]["n"], 1)
        self.assertEqual(bilanz["SV"]["gleich"], 1)

    def test_fehler(self):
        for rows in [self.rows[1:], self.rows*2]:
            with self.assertRaises(ValueError):
                e.vergleichen(self.panel, rows, False)
        for k in ["idhh", "idperson", "yem", "tscee_s"]:
            with self.subTest(feld=k), self.assertRaises(ValueError):
                e.vergleichen(self.panel, [self.rows[0], {**self.rows[1], k: 777}, self.rows[2]], False)

    def test_kontrolle(self):
        self.rows[1].update(tsceepi_s=92., tscee_s=200.75)
        self.assertEqual(e.vergleichen(self.panel, self.rows, False)["SV"]["maximum_cent"], 150)
        with self.assertRaises(ValueError):
            e.vergleichen(self.panel, self.rows, True)

    def test_umfang(self):
        panel = dict(enumerate(e.faelle(), 1))
        self.assertEqual(len(panel), 10000)
        self.assertEqual(len({p["idperson"] for p in e.personen(panel)}), 22500)
