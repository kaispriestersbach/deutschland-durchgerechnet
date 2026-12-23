"""Empirische Basis G.1 und Rechenidentitäten der Simulation."""
from copy import deepcopy
import json
from unittest import TestCase
from pilot.pruefungen.lohnmodell import normal as n, normalpfade as g


class Hintergrund(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = json.loads(g.PLAN.read_bytes())
        cls.daten = json.loads(g.b.DATEN.read_bytes())

    def test_tabellen_und_rueckkehr(self):
        m = g.matrizen(self.plan,"niedrig")
        self.assertEqual(m["n"][:3],[[1632,103,10,213],[134,872,100,200],[16,80,272,124]])
        self.assertEqual(m["n"][3][:3],[582,514,262])
        self.assertAlmostEqual(sum(m["jahr"][2][:2]),96/492)
        self.assertEqual(m["n"][3],g.matrizen(self.plan,"gesamt")["n"][3])

    def test_quelle_beschaedigt(self):
        p = deepcopy(self.plan)
        p["t15"][0][1] += 1
        with self.assertRaises(ValueError):
            g.matrizen(p,"niedrig")

    def test_zeitliche_aggregation(self):
        for v in self.plan["varianten"]:
            m = g.matrizen(self.plan,v)
            for row in m["monat"]:
                self.assertGreaterEqual(min(row),0)
                self.assertAlmostEqual(sum(row),1)
            for t,k in [(12,"jahr"),(24,"zwei")]:
                for a,b in zip(g.b.potenz(m["monat"],t),m[k]):
                    for x,y in zip(a,b):
                        self.assertAlmostEqual(x,y,places=8)
            self.assertEqual(m["zwei"],g.b.potenz(m["monat"],24))

    def test_keine_doppelte_abgangsrate(self):
        for k in g.z.c.PROFILE:
            original = g.b.monatlich(self.daten[k]["vorher"])
            for a,b in zip(original,g.bedingt(original)):
                self.assertAlmostEqual(sum(b),1)
                for x,y in zip(a[1:],b):
                    self.assertAlmostEqual(x,y*(1-a[0]))

    def test_hohe_klasse_alle_formen(self):
        ps = [p for p in g.m.panel(2015,1) if p.vor[-1][0].satz<1000]
        mat = g.matrizen(self.plan,"niedrig")["monat"]
        for k in g.z.c.PROFILE:
            for cent in (int,lambda w: g.z.t.cent(w,"band")):
                markt = g.Markt(self.daten[k],ps,mat,cent)
                for form in g.FORMEN[:3]:
                    w,h = markt.angebot(len(markt.basis.grenzen)+1,form,57)
                    self.assertEqual(w,1500)
                    self.assertEqual(form=="kurz",cent(w)*h<=45000)
                    self.assertEqual(form=="voll",h>=130)
                markt.angebot.cache_clear()

    def test_alte_angebotsregel(self):
        ps = [p for p in g.m.panel(2015,1) if p.vor[-1][0].satz<1000]
        for k in g.z.c.PROFILE:
            for matrix in n.bisher(ps,self.daten[k]).values():
                for row in matrix.values():
                    self.assertAlmostEqual(sum(row),1)
                    self.assertGreaterEqual(min(row),0)

    def test_gleiche_formen_trotz_lohnprofil(self):
        ps = [p for p in g.m.panel(2015,1) if p.vor[-1][0].satz<1000]
        mon = g.z.zeitachse(2015)[0]
        u = g.z.umfeld(12,2015)
        mat = g.matrizen(self.plan,"niedrig")["monat"]
        reihen = []
        for k in g.z.c.PROFILE:
            markt = g.Markt(self.daten[k],ps,mat,int)
            reihen.append([[a[0].form if a else "ohne" for a in g.verlauf(p,12,markt,u,mon)] for p in ps[:12]])
            markt.angebot.cache_clear()
        self.assertEqual(*reihen)

    def test_langfristiger_vergleich(self):
        from pilot.pruefungen.lohnmodell.langfrist import anpassen
        basis = g.matrizen(self.plan,"niedrig")
        neu = anpassen(basis,.14)
        self.assertAlmostEqual(sum(neu["jahr"][2][:2]),.14)
        self.assertAlmostEqual(neu["jahr"][2][1]/neu["jahr"][2][0],5)
        self.assertAlmostEqual(neu["jahr"][2][3],basis["jahr"][2][3])
        self.assertAlmostEqual(sum(basis["jahr"][2][:2]),96/492)
        self.assertAlmostEqual(sum(neu["zwei"][2][:2]),.23058,places=5)
        with self.assertRaises(ValueError):
            anpassen(basis,.9)

    def test_auswertung_wenn_vorhanden(self):
        from pilot.pruefungen.lohnmodell.langfrist import ZIEL
        ort = g.AUS/"Ergebnisse.json"
        if not ort.is_file() or not ZIEL.is_file():
            self.skipTest("Simulation noch nicht erzeugt")
        d = json.loads(ort.read_bytes())
        lang = json.loads(ZIEL.read_bytes())
        self.assertEqual(lang["sha256"],g.sha256(ort.read_bytes()).hexdigest())
        self.assertEqual(d["plan"],self.plan)
        for a in (d["niedrig"],d["gesamt"],lang):
            for y in g.d.FENSTER:
                for z in a[y].values():
                    self.assertEqual(z["kontrolle"],a[y]["bonin"]["kontrolle"])
                    for k,v in z["varianten"].items():
                        t = v["t12"]
                        for f,row in t["matrix"].items():
                            self.assertAlmostEqual(sum(row.values()),dict(kurz=272,teil=113,voll=335)[f])
                            self.assertGreaterEqual(min(row.values()),0)
                        for einheit in ("euro","stunden"):
                            wert = sum(sum(row.values())*t["werte"][f][einheit]
                                       for f,row in t["matrix"].items())/720
                            self.assertAlmostEqual(wert,t["werte"]["alle"][einheit])
                        for r in t["werte"].values():
                            self.assertAlmostEqual(r["vorher"]+r["umwandlung"]+r["abgang"],r["euro"])
                        if y=="2022" and k=="G":
                            self.assertEqual(t["matrix"],z["matrix_ohne"])
                        for fenster in v["fenster"].values():
                            self.assertAlmostEqual(fenster["zeit"]+fenster["lohn"],fenster["monat"])
