"""Reaktion der Kunstpfade auf veröffentlichte Gruppenmomente."""
from dataclasses import replace
import json
from math import exp, log
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import reaktionen as r
from pilot.pruefungen.lohn2015.ruecktest.simulation.modell import Job

H = Job("H", "A", "voll", 800, 100, 500)
K = Job("K", "A", "kurz", 750, 30)
V = replace(H, satz=900)
W = replace(K, satz=900)


class Reaktionen(TestCase):
    def setUp(self):
        self.d = json.loads(r.DATEN.read_text(encoding="utf-8"))
        self.paare = [(H, (H,)), (H, (V,)), (K, (K,)), (H, ()), (V, (V,)), (W, (W,))]
        self.z = r.gruppen(self.paare)

    def test_kalender_unveraendert(self):
        u = r.umgebung(2015, 2)
        p = list(r.panel(2015, 2))[-1]
        bisher = list(r.verlauf(p, 2015, r.OHNE, r.schocks(2015, 2)))
        lang = list(r.verlauf(p, 2015, r.OHNE, u, monate=r.MONATE))
        self.assertEqual(lang[:r.JAN+1], bisher)
        self.assertEqual((r.MONATE[r.BASIS], r.MONATE[r.JAN], r.MONATE[-1]),
                         ("2014-06", "2016-01", "2016-06"))

    def test_getrennte_nenner(self):
        a = r.anteile(self.z)
        self.assertEqual(a["n"], 4)
        self.assertEqual(a["ohne_job"], .25)
        self.assertAlmostEqual(a["unter_beschaeftigten"], 2/3)
        self.assertAlmostEqual(r.reichweite(2/3, .25, .25), .5)
        for args in [(0, .2, .5), (.25, .2, .5), (.5, 1, 0)]:
            with self.assertRaises(ValueError):
                r.reichweite(*args)

    def test_formwechsel_und_vergleichsgruppe(self):
        z = r.gruppen(self.paare + [(V, (K,)), (K, (H,))])
        m = r.matrix(z, .5)
        self.assertEqual(m, [[.25, -.25], [.25, .25]])
        a, b = r.loesen(m, [-.01, -.03])
        self.assertAlmostEqual(a, -.08)
        self.assertAlmostEqual(b, -.04)
        with self.assertRaises(ValueError):
            r.loesen([[1, 0], [1, 0]], [0, 0])

    def test_zieltreue(self):
        v = r.anpassen(self.z, self.d)["vertrag"]
        out = r.pruefen(self.z, v)
        self.assertAlmostEqual(out["unter_beschaeftigten"], .235/.783)
        for ist, soll in zip(out["nach_form"], [-2.54, -13.47]):
            self.assertAlmostEqual(ist, soll)
        self.assertAlmostEqual(out["monat"], out["zeit"]+out["stunde"])

    def test_keine_monatswerte_in_anpassung(self):
        v = r.anpassen(self.z, self.d)
        weg = r.gruppenpfad(self.d)
        del self.d["lohn"]["monat"], self.d["lohn"]["monat_gruppen"]
        self.assertEqual(r.anpassen(self.z, self.d), v)
        self.assertEqual(r.gruppenpfad(self.d), weg)

    def test_los_und_zulage(self):
        v = r.Variante(.5, (log(.9), 0.))
        euro, stunden, brutto, zeit = v.effekt(H)
        self.assertAlmostEqual(euro, (8.5*90-8*100)*.5)
        self.assertAlmostEqual(stunden, -5)
        self.assertAlmostEqual(brutto, .5*log(770/805))
        self.assertAlmostEqual(zeit, .5*log(.9))
        self.assertEqual(v.effekt(V), (0., 0., 0., 0.))
        self.assertGreater(replace(v, aufschlag=.015).effekt(V)[0], 0.)

    def test_gruppenwechsel_und_null(self):
        weg = r.gruppenpfad(self.d)
        for vor, jobs in [(None, (H,)), (H, ()), (V, (H,))]:
            self.assertEqual(r.uebertragen(vor, jobs, weg), (0., 0.))
        self.assertAlmostEqual(r.uebertragen(K, (H, K), weg)[0], 805*(exp(.0204)-1))
        self.assertAlmostEqual(r.uebertragen(H, (H, K), weg)[0], 805*(exp(.0203)-1))

    def test_alle_jobs_und_fester_nenner(self):
        faelle = [("voll", (H, K), (), (H, K), H), ("kurz", (), (), (), K)]
        v = r.januar(faelle, {"boden": r.Variante(1., (0., 0.))}, {})
        self.assertEqual(v["bisher"]["beschaeftigung_pp"], -50)
        self.assertEqual(v["bisher"]["euro"], -515)
        self.assertEqual(v["neutral"]["euro"], 0)
        self.assertEqual(v["boden"]["euro"], 40)

    def test_niveau_mit_gleichen_personen(self):
        vorher = list(r.panel(2015, 3))
        nachher = r.lohnniveau(vorher, 690)
        for a, b in zip(vorher, nachher):
            self.assertEqual((a.id, r.zuteilung(a)), (b.id, r.zuteilung(b)))
            self.assertEqual(a.vor[-1][1:], b.vor[-1][1:])
            if r.zuteilung(a)[0] == "betroffen":
                self.assertEqual(a.vor[-1][0].satz-b.vor[-1][0].satz, 117)

    def test_trennung(self):
        d = r.bericht(2, 2)
        self.assertFalse(d["freigabe"])
        self.assertIsNone(d["personenbezogener_januarverdienst"])
        self.assertIsNone(d["reformbeitrag"])
        self.assertTrue(set(d["lernstarts"]).isdisjoint(d["starts"]))
        for p in d["profile"].values():
            self.assertEqual(p["n"], 54)
            self.assertEqual(p["januar"]["neutral"]["beschaeftigung_pp"]["mittel"], 0)
