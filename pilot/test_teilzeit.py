"""J.1. Ränder, Abgrenzung der Wechsel und Reproduktion von I.1."""
from collections import Counter
from hashlib import sha256
import json
from unittest import TestCase

from pilot.pruefungen.lohnmodell import teilzeit as t, teilzeitpfade as j


class Kalibrierung(TestCase):
    def setUp(self):
        self.plan = json.loads(j.PLAN.read_bytes())
        self.mat = j.g.matrizen(json.loads(j.g.PLAN.read_bytes()),"niedrig")["monat"]

    def test_jahresanteile(self):
        ziel,_ = j.anteile(self.plan)
        self.assertAlmostEqual(ziel["voll"]["teil"],.24/2.72*2813/3475)
        self.assertAlmostEqual(ziel["teil"]["voll"],.39/2.88*1271/1429)
        p = j.parameter(self.plan,self.mat,"2015","J")
        self.assertAlmostEqual(p["jahr"][0][1],103/1958)
        self.assertAlmostEqual(p["jahr"][1][0],134/1306)
        a = [row[:2] for row in self.mat[:2]]
        intern = [[a[u][v]*(1-p["ext"][x][y]) for v,y in enumerate(j.REG)]
                  for u,x in enumerate(j.REG)]
        for u,x in enumerate(j.REG):
            for v,y in enumerate(j.REG):
                self.assertAlmostEqual(1-j.g.b.potenz(intern,12)[u][v]/j.g.b.potenz(a,12)[u][v],
                                       ziel[x][y])

    def test_zentrierung(self):
        for jahr in ("2015","2022"):
            p = j.parameter(self.plan,self.mat,jahr,"J")
            for x,y in zip(j.REG,j.REG[::-1]):
                a,b = p["stunden"][y]
                self.assertAlmostEqual((a+p["ext"][x][y]*(b-a))/4.33,self.plan["bestand"][jahr][y])
                self.assertEqual(a>b,y=="teil")
                self.assertAlmostEqual(sum(j.angebot(800,y,a,r) for r in range(100))/100,a,delta=.0051)
        self.assertEqual(j.angebot(400,"teil",80,0),113)
        self.assertEqual(j.angebot(800,"teil",180,0),129)

    def test_iab_ist_anderer_nenner(self):
        p = j.parameter(self.plan,self.mat,"2015","iab")
        self.assertAlmostEqual(p["intern"][0][1]/sum(p["intern"][0]),.02)
        self.assertLess(p["jahr"][0][1],103/1958)
        self.assertEqual(self.mat[1:],p["monat"][1:])

    def test_mehrfachwechsel(self):
        start = j.Job("A","voll",800,160)
        a,b = j.Job("A","teil",800,100),j.Job("B","teil",800,110)
        c = Counter()
        j.messen(start,[(a,),(b,)],c)
        self.assertEqual(c["direkt","voll","intern","stunden"],100)
        self.assertEqual(c["jahr","voll","extern","stunden"],110)
        self.assertEqual(c["durchgehend","voll","extern","n"],1)
        j.messen(start,[(),(b,)],c)
        self.assertEqual(c["jahr","voll","extern","n"],2)
        self.assertEqual(c["durchgehend","voll","extern","n"],1)


class Rechnung(TestCase):
    def setUp(self):
        if not t.ZIEL.is_file():
            self.skipTest("J.1 noch nicht berechnet")
        self.z = json.loads(t.ZIEL.read_bytes())

    def test_reproduktion(self):
        for k,p in [("vorher",t.m.ZIEL),("pfade",j.ROH),("referenz",t.h.ZIEL)]:
            self.assertEqual(self.z["sha256"][k],sha256(p.read_bytes()).hexdigest())
        self.assertEqual(len(self.z["kontrolle"]),4)
        self.assertLess(max(self.z["kontrolle"]),1e-8)
        self.assertAlmostEqual(self.z["mae"]["I"],.83427294)
        self.assertFalse(self.z["freigabe"])
        self.assertIsNone(self.z["empirisch_t12"])

    def test_vergleiche(self):
        for y in t.d.FENSTER:
            z = self.z[y]
            self.assertEqual(z["eta"]["fix"],z["eta"]["I"])
            for f in j.REG:
                n = z["wechsel"]["I"][f]["jahr"]["n"]
                for k in ("J","gleich","nur_betrieb"):
                    self.assertEqual(z["wechsel"][k][f]["jahr"]["n"],n)
                    for w in j.ART:
                        self.assertEqual(z["wechsel"][k][f]["direkt"][w]["n"],
                                         z["wechsel"]["J"][f]["direkt"][w]["n"])
            for k,profile in z["profile"].items():
                for v in profile.values():
                    b = v["t12"]
                    for f,n in dict(kurz=272,teil=113,voll=335,alle=720).items():
                        self.assertAlmostEqual(b[f]["n"],n)
                    for feld in ("stunden","euro"):
                        self.assertAlmostEqual(b["alle"][feld],
                            sum(b[f]["n"]*b[f][feld] for f in t.e.FORMEN)/720)
                    for gruppen in v["fenster"].values():
                        for a in gruppen.values():
                            self.assertAlmostEqual(a["monat"],a["lohn"]+a["zeit"])
        for v in self.z["2015"]["juni"]["J"].values():
            self.assertAlmostEqual(v["voll"]["wechsel"],.0128,delta=.001)
