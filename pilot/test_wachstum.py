"""L.1. Verteilung, Ereigniszeit, feste Nenner und historische Referenz."""
from hashlib import sha256
import json
from math import sqrt
from types import SimpleNamespace
from unittest import TestCase

from pilot.pruefungen.lohnmodell import wachstum as a
from pilot.pruefungen.lohnmodell.wachstumspfade import w, g, k


class Wachstum(TestCase):
    def setUp(self):
        self.plan = json.loads(w.PLAN.read_bytes())
        self.t = w.tabellen(self.plan)

    def test_momente(self):
        for name,(cdf,v) in self.t.items():
            gew = [b-a for a,b in zip([0.]+cdf,cdf+[1.])]
            self.assertGreater(min(gew),0)
            self.assertGreater(min(v),-100)
            mu = sum(p*x for p,x in zip(gew,v))
            sd = sqrt(sum(p*(x-mu)**2 for p,x in zip(gew,v)))
            ziel = self.plan["rwi"]["wechsel" if name=="wechsel" else "verbleib"]
            self.assertAlmostEqual(mu,ziel["mittel"])
            self.assertAlmostEqual(sd,ziel["sd"]*dict(halb=.5,mittel=0).get(name,1))
            if name=="wdn":
                self.assertAlmostEqual(gew[v.index(0.)],1-w.anteil(self.plan["wdn"]))
        self.assertAlmostEqual(w.anteil(self.plan["wdn"]),.6866666666666666)

    def test_fehler(self):
        with self.assertRaises(ValueError):
            w.verteilung(self.plan["rwi"]["verbleib"],p=0)
        with self.assertRaises(ValueError):
            w.verteilung(dict(pixel=[1,2,3]))

    def test_lose(self):
        p = SimpleNamespace(id="abc")
        self.assertEqual(list(a.l.jahre(3,p,self.t,12)),list(a.l.jahre(3,p,self.t,34))[:1])
        self.assertEqual(len(list(a.l.jahre(3,p,self.t,34))),3)

    def beispiel(self,wechsel=None,jahr=2015,wachstum=5):
        h = w.Job("A","voll",800,160)
        p = SimpleNamespace(vor=[(h,)],region=1,id="id")
        cent = int if jahr==2015 else lambda x:1045+(x-300)//5
        markt = SimpleNamespace(cent=cent,basis=SimpleNamespace(grenzen=[850,1000]),
                                angebot=lambda *args:(850,160))
        liste = [(str(m),.1,10,10,0 if m==wechsel else 9999,500,700,400,0,0,0) for m in range(12)]
        param = (dict(voll=dict(voll=.01)),{},dict(unten=dict(voll=[1.])),{})
        lose = [(3,dict(verbleib=wachstum,wechsel=12))]
        return [v[0].satz for v in w.verlauf(p,markt,{(1,str(m)):0 for m in range(12)},liste,param,lose,"L")]

    def test_lohntermin(self):
        self.assertEqual(self.beispiel(),[800]*3+[840]*9)
        self.assertEqual(self.beispiel(2),[800]*2+[896]*10)
        self.assertEqual(self.beispiel(6),[800]*3+[840]*3+[896]*6)
        self.assertEqual(self.beispiel(jahr=2022,wachstum=-50),[1145]*3+[1045]*9)

    def test_luecke(self):
        n = len(g.b.STARTS)*240
        rows = [("voll",form,c,t,"","",n) for form,c,t in
                [("voll",80000,100),("voll",130000,100),("ohne",0,0)]]
        self.assertAlmostEqual(a.luecke(rows,"2015")["unten"],100/3)
        self.assertAlmostEqual(a.luecke(rows,"2015")["luecke"],50/3)
        self.assertAlmostEqual(a.luecke(rows,"2022")["luecke"],400/3)
        with self.assertRaises(ValueError):
            a.luecke(rows[:-1],"2022")

    def test_verteilung(self):
        d = a.l.verteilung([-20.,-2.,0.,1.,20.])
        for key,z in dict(minus=40,plus20=20,minus20=20,nahe=60,null=20).items():
            self.assertEqual(d[key],z)


class Ergebnis(TestCase):
    def setUp(self):
        if not a.ZIEL.exists():
            self.skipTest("Ergebnisse L.1 fehlen")
        self.z = json.loads(a.ZIEL.read_bytes())

    def test_referenz(self):
        self.assertEqual(len(self.z["kontrolle"]),4)
        self.assertLess(max(self.z["kontrolle"]),1e-8)
        self.assertEqual(self.z["signatur"],a.l.signatur())
        for key,p in [("vorher",a.l.alt.ZIEL),("pfade",a.l.AUS/"Pfade.json"),("referenz",a.h.ZIEL)]:
            self.assertEqual(self.z["sha256"][key],sha256(p.read_bytes()).hexdigest())
        self.assertAlmostEqual(self.z["mae"]["K"],.81484463)
        self.assertFalse(self.z["freigabe"])
        self.assertIsNone(self.z["empirisch_t12"])

    def test_wege(self):
        for y in a.d.FENSTER:
            z = self.z[y]
            self.assertEqual(z["eta"]["fix"],z["eta"]["K"])
            for p in g.z.c.PROFILE:
                basis = z["normal"]["K"][p]
                for name,werte in z["normal"].items():
                    r = werte[p]
                    if name!="betrieb":
                        for k in ("verbleib","wechsel","voll","teil"):
                            self.assertEqual(r[k]["n"],basis[k]["n"])
                    if y=="2015":
                        for band in ("unten","nah"):
                            self.assertAlmostEqual(sum(r[band]["bedingt"]),100)
                            self.assertEqual(r[band]["n"][0],basis[band]["n"][0])
                for name in ("intern","L","halb","wdn","mini"):
                    if name!="mini":
                        self.assertEqual(z["normal"][name][p]["mini"],basis["mini"])
                self.assertEqual(z["normal"]["intern"][p]["verbleib"],z["normal"]["L"][p]["verbleib"])
                self.assertEqual(z["normal"]["halb"][p]["wechsel"],z["normal"]["L"][p]["wechsel"])

    def test_bilanzen(self):
        for y in a.d.FENSTER:
            for profile in self.z[y]["profile"].values():
                for z in profile.values():
                    for form,n in dict(kurz=272,teil=113,voll=335,alle=720).items():
                        b = z["t12"][form]
                        self.assertAlmostEqual(b["n"],n)
                        self.assertAlmostEqual(b["mit_reform"]-b["ohne_reform"],b["euro"])
                    for name in ("ohne_reform","mit_reform","euro","stunden"):
                        self.assertAlmostEqual(z["t12"]["alle"][name],
                            sum(z["t12"][f]["n"]*z["t12"][f][name] for f in a.e.FORMEN)/720)
                    for werte in z["fenster"].values():
                        for b in werte.values():
                            self.assertAlmostEqual(b["monat"],b["lohn"]+b["zeit"])
