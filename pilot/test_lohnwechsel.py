"""K.1. Randsummen, bedingte Verteilungen, Jahreshorizont und Gegenproben."""
from collections import Counter
from hashlib import sha256
import json
from statistics import NormalDist
from unittest import TestCase

from pilot.pruefungen.lohnmodell import lohnwechsel as k, lohnwechselbasis as b
from pilot.pruefungen.lohnmodell.lohnwechselpfade import messen, Job


class Kalibrierung(TestCase):
    def setUp(self):
        plan,normal,jp = [json.loads(p.read_bytes()) for p in (b.PLAN,b.g.PLAN,b.j.PLAN)]
        self.mat = b.g.matrizen(normal,"niedrig")["monat"]
        self.ref = b.j.parameter(jp,self.mat,"2015","J")
        self.w = [335/886,113/263,272/435]
        self.band = b.baender(plan,self.ref,self.w)

    def test_jahresziele(self):
        for v in self.band.values():
            for row in v["monat"]:
                self.assertGreaterEqual(min(row),0)
                self.assertAlmostEqual(sum(row),1)
        for a,w in enumerate(self.w):
            x,y = (v["jahr"][a] for v in self.band.values())
            for i,z in enumerate(self.ref["jahr"][a]):
                self.assertAlmostEqual(w*x[i]+(1-w)*y[i],z,places=9)
            inv = NormalDist().inv_cdf
            self.assertAlmostEqual(inv(1-x[3])-inv(1-y[3]),-.19)
        tief = self.band["unten"]
        intern = tief["intern"][0]
        self.assertAlmostEqual(intern[1]/sum(intern),.02)
        self.assertAlmostEqual(sum(tief["jahr"][2][:2]),.10)
        self.assertLess(tief["jahr"][0][1],.03)
        self.assertGreater(self.band["nah"]["jahr"][0][1],.07)

    def test_lohnklassen_erhalten(self):
        for r in (0,.12,1):
            for q in (.004,.09):
                cdf = [.3,.97,.999]
                a,z = b.verteilung(cdf,q,r)
                for x,y,p in zip(a,z,cdf):
                    self.assertAlmostEqual(x*(1-q)+y*q,p)
                    self.assertLessEqual(y,x+1e-12)
                for v in (a,z):
                    self.assertGreaterEqual(min(b.wahrscheinlichkeiten(v)),-1e-12)
        with self.assertRaises(ValueError):
            b.anpassen(lambda r:dict(r=r,abstand=r),3)

    def test_jahreswechsel_ohne_luecke(self):
        a = Job("A","voll",800,150)
        z = Job("B","teil",880,100)
        c = Counter()
        messen(a,[(a,)]*3+[(z,)]*9,c,int)
        self.assertAlmostEqual(c["lohn","unten","wechsel","summe"],10)
        messen(a,[()]+[(z,)]*11,c,int)
        messen(a,[(Job("B","kurz",800,40),)]+[(z,)]*11,c,int)
        self.assertEqual(c["lohn","unten","wechsel","n"],1)
        self.assertEqual(c["form","unten","voll","teil"],3)
        self.assertFalse(any(row[0]=="betrieb" for row in c))

    def test_betriebsverbleib_drei_monate(self):
        a = Job("A","voll",800,150)
        z = Job("B","voll",900,150)
        c = Counter()
        messen(a,[(a,),(z,),(a,),(),(z,)]+[()]*7,c,lambda w: w+350)
        self.assertEqual(c["betrieb","unten","1","bleibt"],1)
        self.assertEqual(c["betrieb","unten","2","bleibt"],0)
        self.assertEqual(c["betrieb","nah","3","bleibt"],1)


class Rechnung(TestCase):
    def setUp(self):
        if not k.ZIEL.is_file():
            self.skipTest("K.1 fehlt")
        self.z = json.loads(k.ZIEL.read_bytes())

    def test_reproduktion(self):
        for key,p in [("vorher",k.t.ZIEL),("pfade",k.l.ROH),("referenz",k.h.ZIEL)]:
            self.assertEqual(self.z["sha256"][key],sha256(p.read_bytes()).hexdigest())
        self.assertEqual(len(self.z["kontrolle"]),4)
        self.assertLess(max(self.z["kontrolle"]),1e-8)
        self.assertAlmostEqual(self.z["mae"]["J"],.85027045)
        self.assertFalse(self.z["freigabe"])
        self.assertIsNone(self.z["empirisch_t12"])

    def test_kopplung(self):
        for y in k.d.FENSTER:
            z = self.z[y]
            self.assertEqual(z["eta"]["fix"],z["eta"]["J"])
            for p,regeln in self.z["param"][y]["lohn"].items():
                for name,v in regeln.items():
                    if name in ("J","form"):
                        self.assertEqual(v["r"],0)
                    else:
                        self.assertAlmostEqual(v["abstand"],3.868 if name=="bereinigt" else 5.938,delta=1e-5)
                for a,c in [("J","lohn"),("form","K"),("K","bereinigt")]:
                    for band in ("unten","nah"):
                        rows = [z["wechsel"][m][p][band] for m in (a,c)]
                        self.assertEqual(rows[0]["form"],rows[1]["form"])
                        self.assertEqual(rows[0]["wechsel"]["n"],rows[1]["wechsel"]["n"])
                        self.assertEqual(len(rows[0]["betrieb"]),3 if y=="2022" else 0)

    def test_bruttobilanz(self):
        for y in k.d.FENSTER:
            for profile in self.z[y]["profile"].values():
                for z in profile.values():
                    for form,n in dict(kurz=272,teil=113,voll=335,alle=720).items():
                        a = z["t12"][form]
                        self.assertAlmostEqual(a["n"],n)
                        self.assertAlmostEqual(a["mit_reform"]-a["ohne_reform"],a["euro"])
                    for name in ("ohne_reform","mit_reform","euro","stunden"):
                        self.assertAlmostEqual(z["t12"]["alle"][name],
                            sum(z["t12"][f]["n"]*z["t12"][f][name] for f in k.e.FORMEN)/720)
                    for werte in z["fenster"].values():
                        for a in werte.values():
                            self.assertAlmostEqual(a["monat"],a["lohn"]+a["zeit"])

    def test_verbleib22(self):
        from pilot.pruefungen.lohnmodell import verbleib22 as v
        if not v.ZIEL.is_file():
            self.skipTest("Verbleibsprobe fehlt")
        p = json.loads(v.ZIEL.read_bytes())
        self.assertAlmostEqual(p["ist"],(-.0168-.013-.0148)/3)
        self.assertLess(p["haupt"],p["ist"])
        self.assertAlmostEqual(p["mittel"]["t12"]["alle"]["n"],720)
        for wert in p["lohn"].values():
            self.assertAlmostEqual(wert["abstand"],5.938,delta=1e-5)
        for a,w in enumerate(self.z["gewichte"]):
            x,y = (r["jahr"][a] for r in p["band"].values())
            for i,z in enumerate(self.z["param"]["2022"]["ref"]["jahr"][a]):
                self.assertAlmostEqual(w*x[i]+(1-w)*y[i],z)
        self.assertFalse(p["freigabe"])
