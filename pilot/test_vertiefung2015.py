"""Verbundrechnung und Empfindlichkeit gegenüber der Marktkorrelation."""
from dataclasses import replace
from random import Random
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import marktprobe as m, zusammenspiel as z


class Marktprobe(TestCase):
    def test_kopplung(self):
        zahlen = ([1]*8, [-1]*8, [1]*8)
        self.assertEqual(m.kopplung(zahlen,100), ([2400]*8,[3200]*8))
        self.assertEqual(m.kopplung(zahlen,0), ([2400]*8,[-1600]*8))
        self.assertAlmostEqual(m.kopplung(zahlen,60)[1][0],320)
        for wert in (True, -1, 101):
            with self.assertRaises(ValueError):
                m.kopplung(zahlen,wert)

    def test_einheitliche_ziehung(self):
        rng = Random(31)
        z = m.ziehen(rng)
        self.assertEqual(m.kopplung(z,80)[0],m.kopplung(z,100)[0])
        self.assertNotEqual(m.kopplung(z,80)[1],m.kopplung(z,100)[1])

    def test_beobachtungsgleiche_welten(self):
        rows = m.versuch(20)
        self.assertEqual(rows,m.versuch(20))
        self.assertEqual(len(rows),7)
        for row in rows:
            w = row["welten"]
            self.assertEqual(w["plus"]["richtig"],w["zwilling"]["falsch"])
            for b in w.values():
                self.assertEqual(sum(b[k]["anzahl"] for k in ("offen","richtig","falsch")),20)
        self.assertEqual(rows[-1]["sd_differenz_euro"],8)


class Verbund(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panel = z.b.panel()

    def test_kinderzuschlag_an_der_grenze(self):
        a,b = (self.panel[i][1] for i in (12741,12742))
        alt = [z.berechnen(f,t) for f,t in ((a,10525),(b,10733))]
        neu = [z.berechnen(f,t) for f,t in ((a,10953),(b,11202))]
        self.assertEqual([x["budget"] for x in alt],[123027,115114])
        self.assertEqual([x["budget"] for x in neu],[122599,123145])
        self.assertEqual([x["anrechnung"] for x in neu],[96099,96645])
        self.assertEqual([x["kiz"] for x in neu],[8500,8500])

    def test_alle_ausgangskonten(self):
        n = 0
        for art, f in self.panel.values():
            if art != "raster" or f.typ == "allein":
                continue
            typ = replace(z.b.TYPEN[f.typ], warm_cent=f.warm)
            k = z.t.haushalt(f.jahr,f.monat,f.jobs,typ,f.kalt,f.stufe)
            x = z.berechnen(f,k.steuer+k.soli)
            self.assertEqual((k.budget,k.wohngeld,k.alg2,k.kinderzuschlag),
                             (x["budget"],x["wg"],x["alg"],x["kiz"]))
            n += 1
        self.assertEqual(n,3180)

    def test_ungueltige_konten(self):
        with self.assertRaises(ValueError):
            z.berechnen(self.panel[10001][1],0)
        for wert in (-1,True,1000000):
            with self.assertRaises(ValueError):
                z.berechnen(self.panel[12741][1],wert)

    def test_zerlegung(self):
        a = dict(id=1,neu=2000,angeglichen=2000,wg_neu=1200,wg_extern=1410,
                 kiz_neu=0,kiz_extern=0,alg_neu=0,alg_extern=0)
        b = dict(a,id=2,neu=2100,angeglichen=1890,wg_extern=1200)
        result = z.beitrag([a,b],[(1,2)])[0]
        self.assertEqual(result["gleiches_vorzeichen_nach_tausch"],["wg"])
        self.assertEqual(result["rest_cent"],0)
        with self.assertRaises(ValueError):
            z.beitrag([a,dict(b,neu=1800)],[(1,2)])
