"""M.1. Klassen, Gewichte, Doppelzählung, Nenner und feste Referenz."""
import json
from hashlib import sha256
from pathlib import Path
from unittest import TestCase
from types import SimpleNamespace

from pilot.pruefungen.lohnmodell import mobilitaet as m
from pilot.pruefungen.lohnmodell.mobilpfade import b, l, w, g


class Methode(TestCase):
    def test_schwellen(self):
        # Punktmassen exakt an beiden Schwellen gehören jeweils zur höheren Klasse.
        tab = ([.2,.5,.75],[-1.,0.,17.6,20.])
        self.assertEqual(b.kanten(tab,850,[850,1000]),(.2,.5))
        self.assertEqual(b.kanten(tab,100,[850,1000]),(1.,1.))
        self.assertEqual(b.kanten(tab,1500,[850,1000]),(0.,0.))
        self.assertEqual(b.kanten(([],[0.]),1000,[850,1000]),(0.,0.))

    def test_rang(self):
        for r in ((0,0),(0,.2),(.3,.3),(.25,.75),(.2,1),(1,1)):
            for gew in (b.EINS,(1,2,5)):
                s = [b.rang((i+.5)/10000,r,gew) for i in range(10000)]
                self.assertEqual(s,sorted(s))
                self.assertTrue(0<=min(s)<=max(s)<1)
                x,y,_ = b.massen(r,gew)
                self.assertLessEqual(abs(sum(t<r[0] for t in s)-10000*x),.51)
                self.assertLessEqual(abs(sum(t<r[1] for t in s)-10000*(x+y)),.51)

    def test_ziel(self):
        z = [.6,.25,.15]
        r = b.anpassen(z,[3,1,1],{(.8,.96):80,(.3,.7):15})
        for x,y in zip(r["erwartet"],z):
            self.assertAlmostEqual(x,y)
        with self.assertRaises(ValueError):
            b.anpassen(z,[0,0,50],{(.5,.8):5})

    def test_zufall(self):
        t = w.tabellen(json.loads(l.PLAN.read_bytes()))
        p = SimpleNamespace(id="test")
        ziehen = b.verteilung(t,[850,1000])
        for alt,neu in zip(l.jahre(41,p,t,34),b.lose(41,p,34)):
            monat,r = ziehen(760,neu,[b.EINS]*3)
            self.assertEqual(monat,alt[0])
            self.assertEqual(r,{k:alt[1][k] for k in r})

    def test_dauer(self):
        j = w.Job("A","kurz",750,35)
        k = w.Job("B","kurz",870,40)
        for t,typ in (((j,),"durch"),((k,),"zurueck"),((),"luecke")):
            z = {"12":[[0]*4,[0]*4],"dauer":{"12":m.p.Counter()}}
            m.p.messen(z,j,[(j,)]*5+[t]+[(j,)]*6,[850,1000])
            self.assertEqual(z["dauer"]["12"],{typ:1})
            self.assertEqual(z["12"][0],[0,1,0,0])


class Prueflauf(TestCase):
    @classmethod
    def setUpClass(cls):
        if not m.ZIEL.exists():
            from unittest import SkipTest
            raise SkipTest("Ergebnisse M.1 fehlen")
        cls.d = json.loads(m.ZIEL.read_bytes())

    def test_referenz(self):
        self.assertEqual(self.d["kontrolle"],[0.]*4)
        self.assertEqual(self.d["signatur"],m.p.signatur())
        for key,p in dict(pfade=m.p.AUS/"Pfade.json",vorher=m.p.VORHER,basis=l.alt.ZIEL,
                          mobilitaet=Path(m.__file__),auswertung=Path(m.a.__file__)).items():
            self.assertEqual(self.d["sha256"][key],sha256(p.read_bytes()).hexdigest())
        self.assertFalse(self.d["freigabe"])
        self.assertIsNone(self.d["empirisch_t12"])
        self.assertFalse(set(g.b.LERNEN)&set(g.b.STARTS))

    def test_kalibrierung(self):
        for profil,r in self.d["anpassung"].items():
            for ziel,z in zip(self.d["zielmatrix"]["ein_jahr"],r):
                self.assertGreater(min(z["gew"]),0)
                for a,c in zip(ziel,z["erwartet"]):
                    self.assertAlmostEqual(a,c)
        z = self.d["2015"]["mobilitaet"]
        self.assertLess(z["M"]["12"]["mae"],z["L"]["12"]["mae"])
        self.assertIsNone(self.d["2022"]["mobilitaet"]["M"]["12"]["mae"])

    def test_pfade(self):
        for y in ("2015","2022"):
            z = self.d[y]
            self.assertEqual(z["eta"]["fix"],z["eta"]["L"])
            for p in g.z.c.PROFILE:
                alt = z["normal"]["L"][p]
                for k,profile in z["normal"].items():
                    r = profile[p]
                    self.assertEqual(r["mini"],alt["mini"])
                    for i in (0,1):
                        self.assertEqual(r["mobil"]["12"][i][0],alt["mobil"]["12"][i][0])
                        for typ in ("wechsel","verbleib"):
                            self.assertEqual(r["mobil"][typ+str(i)]["n"],alt["mobil"][typ+str(i)]["n"])
                    for t,v in r["mobil"]["dauer"].items():
                        self.assertEqual(sum(v.values()),720*len(g.b.STARTS))
                        self.assertEqual(v["auf"],sum(r["mobil"][t][0][2:]))
                        self.assertEqual(v["aus"],r["mobil"][t][0][0])
                        self.assertEqual(sum(r["mobil"][t][1]),864*len(g.b.STARTS))
                    if k=="unten":
                        self.assertEqual(r["mobil"]["12"][1],alt["mobil"]["12"][1])

    def test_vorgeschichte(self):
        for regeln in self.d["zweijahr"].values():
            for zeile,ziel in zip(regeln,self.d["zielmatrix"]["vorher"]):
                for x,y in zip(zeile["erwartet"],ziel):
                    self.assertAlmostEqual(x,y)
        for y in ("2015","2022"):
            z = self.d[y]
            self.assertEqual(z["mobilitaet"]["M"]["12"],z["mobilitaet"]["dauer"]["12"])
            for profil in g.z.c.PROFILE:
                self.assertEqual(z["normal"]["M"][profil]["verbleib"],
                                 z["normal"]["dauer"][profil]["verbleib"])
        z = self.d["2015"]["mobilitaet"]
        self.assertLess(z["dauer"]["24"]["mae"],z["M"]["24"]["mae"])
        self.assertEqual(self.d["2022"]["mittel"]["M"]["fenster"],
                         self.d["2022"]["mittel"]["dauer"]["fenster"])

    def test_bilanzen(self):
        for y in ("2015","2022"):
            for v in self.d[y]["profile"].values():
                for p in v.values():
                    t = p["t12"]
                    for f,n in dict(kurz=272,teil=113,voll=335,alle=720).items():
                        self.assertAlmostEqual(t[f]["n"],n)
                        self.assertAlmostEqual(t[f]["mit_reform"]-t[f]["ohne_reform"],t[f]["euro"])
                    self.assertAlmostEqual(t["alle"]["euro"],sum(t[f]["n"]*t[f]["euro"] for f in m.a.e.FORMEN)/720)
                    for b_ in p["fenster"].values():
                        self.assertAlmostEqual(b_["alle"]["monat"],b_["alle"]["lohn"]+b_["alle"]["zeit"])
