"""Prüfung der synthetischen Budgetabweichungen ohne Installation von EUROMOD."""
from decimal import Decimal as D
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import budgetursachen as u


class Budgetursachen(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = u.raster()
        cls.bericht = u.bilanz(cls.daten)

    def test_interne_konten(self):
        for f, v in self.daten.values():
            p = v["projekt"]
            soll = u.zusammenspiel.berechnen(f, u.cent(v["extern"]["steuer"]))
            for name in ("anrechnung", "kiz", "wg", "alg", "budget"):
                self.assertEqual(p[name]*100, soll[name], (f, name))

    def test_mietklassen(self):
        self.assertEqual([u.mitte(x) for x in ("249.99", "250", "250.01")], [245, 245, 255])
        for i, wg, ref in [(10591, 11, 1366), (10592, 0, 1125), (10593, 0, 0)]:
            v = self.daten[i][1]
            self.assertEqual(v["projekt"]["wg"], wg)
            self.assertEqual(u.cent(v["extern"]["wg"]), ref)
        m = self.daten[10592][1]["nur_miete"]
        self.assertEqual(m["roh"], D("9.74876175"))
        self.assertEqual(m["wg"], 10)

    def test_steuer_und_zuschlag(self):
        v = self.daten[12716][1]
        self.assertEqual(v["projekt"]["kiz"], 160)
        self.assertAlmostEqual(v["extern"]["kiz"], D("156.8307330762632"), places=9)
        self.assertAlmostEqual(v["extern"]["wg"], D("50.88133242222222"), places=9)
        self.assertAlmostEqual(v["extern"]["steuer"], D("55.227966152524715"), places=9)
        self.assertEqual(v["extern"]["basis"], D("810.016"))

    def test_centgrenze(self):
        s = u.zerlegen(12730, 12731, self.daten)["varianten_cent"]
        self.assertEqual((s["projekt"], s["extern"], s["beide"]), (352, -1, 0))
        self.assertEqual([s[k] for k in ("beide_basis", "beide_steuer", "beide_sv")], [-1]*3)

    def test_schritte(self):
        b = self.bericht
        self.assertFalse(b["referenz_geprueft"])
        self.assertEqual((b["n"], b["schritte"], b["gegenlaeufig"]), (1060, 1056, 23))
        self.assertEqual(b["einzeln"], dict(wg=2, kiz=17, keine=4))
        self.assertEqual(b["beide_passend"], 22)
        self.assertEqual([z["von"] for z in b["faelle"] if z["einzeln"] == "keine"],
                         [12724, 12728, 12729, 12730])
        for z in b["faelle"]:
            self.assertEqual(z["beitraege_cent"]["alg"], 0)
            self.assertEqual(z["projekt_cent"]-z["extern_cent"],
                             sum(z["beitraege_cent"].values())+z["sv_cent"]+z["summenrundung_cent"])
        self.assertEqual(max(abs(z["rest_cent"]) for z in b["faelle"]), 2)

    def test_ablehnung(self):
        f, v = self.daten[12716]
        for x in (f._replace(jobs=(151000, 20000)), f._replace(typ="paar_teil"),
                  f._replace(stufe=2), f._replace(warm=34100)):
            with self.assertRaises(ValueError):
                u.rechnung(x, v["extern"]["steuer"], lohnsteuer=True)
        with self.assertRaises(ValueError):
            u.zerlegen(12716, 12718, self.daten)
        with self.assertRaises(ValueError):
            u.bilanz(self.daten, self.bericht["faelle"][:-1])
