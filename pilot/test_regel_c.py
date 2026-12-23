"""Gegenproben für eine nach Lohnlücke und Minijobgrenze differenzierte Regel."""
from dataclasses import replace
from math import exp, log
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohnmodell import vergleich as v
from pilot.pruefungen.lohnmodell.pfade import abbildung, pfad22, start22
from pilot.pruefungen.lohnmodell.regel import Angebot, Kontrast, Regel, anpassen, antwort


class RegelC(TestCase):
    def setUp(self):
        self.j = Angebot(1045*43, 43, True, 1200, 52000)

    def test_grenze_entlastet(self):
        g, d = self.j.luecken()
        self.assertAlmostEqual(g, log(12/10.45))
        self.assertEqual(d, 0)
        euro, zeit = Regel(1, 0).effekt(self.j, 1)
        self.assertAlmostEqual(euro, (12-10.45)*43)
        self.assertEqual(zeit, 0)
        euro, zeit = Regel(1, 0).effekt(replace(self.j, grenze=45000), 1)
        self.assertAlmostEqual(euro, .65)
        self.assertAlmostEqual(zeit, 37.5-43)

    def test_bindung_statt_doppelter_kuerzung(self):
        j = Angebot(45000, 60, True, 850, 45000)
        euro, zeit = Regel(1, .2).effekt(j, 1)
        self.assertAlmostEqual(euro, 0.)
        self.assertAlmostEqual(zeit, 450/8.5-60)
        self.assertEqual(Regel(1, 0, False).effekt(j, 1)[1], 0.)
        self.assertEqual(Regel(1, 0).effekt(replace(j, mini=False), 1)[1], 0.)

    def test_erwartungswerte(self):
        g = log(12/10.45)
        for q in (0., .3, 1.):
            e, h = Regel(q, .3).effekt(self.j, 4)
            self.assertAlmostEqual(e, q*(exp(.7*g)-1)*self.j.brutto/100)
            self.assertAlmostEqual(h, q*(exp(-.3*g)-1)*self.j.stunden)

    def test_keine_wiederholte_kuerzung(self):
        reg = Regel(.8, .3, anlauf=6)
        self.assertEqual(reg.effekt(self.j, 0), (0., 0.))
        self.assertEqual(reg.effekt(None, 1), (0., 0.))
        self.assertGreater(reg.effekt(self.j, 1)[1], reg.effekt(self.j, 6)[1])
        self.assertEqual(reg.effekt(self.j, 6), reg.effekt(self.j, 18))
        self.assertEqual(reg.effekt(replace(self.j, brutto=60000), 1), (0., 0.))

    def test_kontrast_gegen_einzelwerte(self):
        z = Kontrast()
        paare = [(False, self.j), (False, replace(self.j, grenze=45000)),
                 (True, replace(self.j, brutto=43000, grenze=45000))]
        for oben, j in paare:
            z.add(oben, True, j)
        for eta in [0, .35, 1.]:
            g, d = antwort(z.komponenten(), Regel(.8, eta), 1)
            w, h = 0., 0.
            for oben, j in paare:
                x, y = j.luecken()
                a = -80 if oben else 40
                w += a*x
                h -= a*max(eta*x, y)
            self.assertAlmostEqual(g, w)
            self.assertAlmostEqual(d, h)

    def test_lernen(self):
        z = [(10., 6., [((10., ()), -1.5, 1.)])]
        self.assertEqual(anpassen(z), Regel(.6, .25))
        self.assertEqual(anpassen([(1., 2., [((1., ()), 2., 1.)])]), Regel(1., 0.))
        with self.assertRaises(ValueError):
            anpassen([])

    def test_auslassen(self):
        x = [(10., 6., [((10., ()), -1.5, 1.)])]
        y = [(10., 8., [((10., ()), -4., 1.)])]
        a = v.regeln(x, y)
        z = v.regeln(x, x)
        self.assertEqual(a["nur15"], z["nur15"])
        self.assertNotEqual(a["C"], z["C"])
        self.assertEqual(a["nur22"], Regel(.8, .5))
        self.assertEqual(a["nur15"], Regel(.6, .25))

    def test_t12_und_fehlende_monate(self):
        self.assertEqual(v.r.MONATE[v.r.BASIS+12], "2015-06")
        self.assertEqual(v.r.MONATE[v.r.BASIS+24], "2016-06")
        ziel = {s: [(None, None)]*719+[(None, self.j)] for s in (1, 2)}
        e = v.spaeter(ziel, {"C":Regel(1, 0)}, ((0., 0.), (0., 0.)))
        self.assertAlmostEqual(e["C"]["mittel"], 1.55*43/720)
        self.assertEqual(e["B"]["mittel"], 0)
        with self.assertRaises(ValueError):
            v.spaeter({1: [(None, None)]}, {}, ())

    def test_frist_und_gruppen(self):
        _, daten, _ = v.t.eingaben()
        ps = list(v.m.panel(2015, 1))
        a, cent = abbildung(ps, 1117)
        self.assertGreater(a, 0)
        self.assertEqual([cent(w) for w in [300, 850, 1000]], [1045, 1200, 1300])
        ps = start22(ps, cent)
        markt = v.b.Markt(daten["bonin"], ps)
        with patch.object(v.t, "studie", side_effect=AssertionError):
            z, _ = pfad22(ps, markt, [2015], cent, None)
        for k in ("okt", "nov", "dez"):
            self.assertEqual(z[k].n, z[k+"_450"].n)
            self.assertTrue(all(z[k].n))
            self.assertEqual(z[k].komponenten()[1], ())

    def test_ungueltig(self):
        with self.assertRaises(ValueError):
            Regel(2, 0)
        with self.assertRaises(ValueError):
            Regel(1, -1)
        with self.assertRaises(ValueError):
            Kontrast().komponenten()
        with self.assertRaises(ValueError):
            replace(self.j, stunden=0).luecken()

    def test_bilanz_getrennte_gewichte(self):
        from pilot.pruefungen.lohnmodell.bilanz import bilanz, FENSTER
        werte = {k: v.werte(x, 0.) for k, x in
                 (("B", 1.), ("C", 2.), ("nur15", 3.), ("nur22", 4.), ("null", 0.),
                  ("boden", 5.), ("ohne_deckel", 1.), ("anlauf", 2.))}
        d = dict(pfade={}, ziel={})
        for jahr, namen in FENSTER.items():
            f = {name: dict(werte=werte) for name in namen}
            d["pfade"][jahr] = {p: dict(fenster=f) for p in v.PROFILE}
            for name in namen:
                d["ziel"][name] = dict(lohn=1., monat=2. if jahr == "2015" else 4.)
        z = bilanz(d)
        self.assertAlmostEqual(z["mae"]["C"]["fenster_gleich"], 1.2)
        self.assertAlmostEqual(z["mae"]["C"]["reformen_gleich"], 1.)
        self.assertAlmostEqual(z["mittel"]["juni15"]["lohnanlauf"]["monat"], 1.)
        self.assertEqual(z["mittel"]["okt"]["andere_reform"]["monat"], 3.)
        self.assertEqual(z["mittel"]["juni16"]["andere_reform"]["monat"], 4.)
