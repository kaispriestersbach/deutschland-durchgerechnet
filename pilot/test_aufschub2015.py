from unittest import TestCase
from pilot.pruefungen.lohn2015.ruecktest.simulation import aufschub as a


class Aufschub(TestCase):
    def setUp(self):
        self.z = a.r.l.beispiele()["alleinerziehend"]["verzoegert"]["monate"]
        self.m = a.r.VARIANTEN["miete_zuerst"]

    def test_unveraenderter_ausgangspunkt(self):
        for alt, neu in zip(a.r.konto(self.z, self.m), a.r.konto(self.z, self.m, nachholquote=0)):
            self.assertEqual(alt, {k: neu[k] for k in alt})
            self.assertEqual(neu["entfallen_cent"], alt["verzicht_cent"])

    def test_februar_und_maerz(self):
        z = a.r.konto(self.z, self.m, nachholquote=50)
        self.assertEqual(z[1]["verschoben_cent"], 2467)
        self.assertEqual(z[1]["entfallen_cent"], 2467)
        self.assertEqual(z[2]["nachkauf_cent"], 2467)
        self.assertEqual(z[2]["ruecklage_cent"], 130467)
        self.assertEqual(z[2]["kredit_cent"], 0)

    def test_stichtag_und_kassenfluss(self):
        z = [dict(x, verfuegbar_cent=x["bedarf_cent"]-101, rueckzahlung_cent=0) for x in self.z]
        m = a.r.Mittel(0, 0, True)
        konto = a.r.konto(z, m, nachholquote=50)
        b = a.bilanz(konto)
        self.assertEqual((b.monate, b.laengste_folge, b.offen_cent, b.entfallen_cent), (13, 13, 50, 1263))
        self.assertEqual(konto[1]["entfallen_cent"], 101)
        for q in (0, 50, 100):
            saldo = self.m.start_cent
            for x in a.r.konto(self.z, self.m, nachholquote=q):
                saldo += x["verfuegbar_cent"]-x["warm_cent"]-x["konsum_cent"]-x["nachkauf_cent"]
                self.assertEqual(saldo, x["ruecklage_cent"]-x["kredit_cent"]-x["rueckstand_cent"])

    def test_teilbudget(self):
        for b in range(10):
            for x in range(b+1):
                for teil in range(b+1):
                    moeglich = [i for i in range(teil+1) if 0 <= x-i <= b-teil]
                    self.assertEqual(a.grenzen(b, x, teil), (min(moeglich), max(moeglich)))
        for x in (-1, 101, 2.5, False):
            with self.assertRaises(ValueError):
                a.r.konto(self.z, self.m, nachholquote=x)

    def test_gepaarte_profilrechnung(self):
        d = a.versuch(2, 2)
        self.assertEqual(d["n"], 192)
        for k in ("s7", "g3", "lebenszufriedenheit", "empirisch"):
            self.assertIsNone(d[k])
        for v in d["vergleich"].values():
            for q in v.values():
                for p in q.values():
                    for art in ("ohne", "mit", "delta"):
                        self.assertAlmostEqual(p["luecke_cent"][art], sum(p[k+"_cent"][art]
                                               for k in ("nachkauf", "entfallen", "offen")))
