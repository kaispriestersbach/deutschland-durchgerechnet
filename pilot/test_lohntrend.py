"""N.1. Zeitprofile, Lohnuntergrenze, Referenzen und Reformbilanzen."""
from hashlib import sha256
import json
from pathlib import Path
from unittest import TestCase, SkipTest

from pilot.pruefungen.lohnmodell import trend as n
from pilot.pruefungen.lohnmodell.trendpfade import t, w, g, l


class Zeitprofil(TestCase):
    def setUp(self):
        self.plan = json.loads(t.PLAN.read_bytes())
        quelle = json.loads(l.PLAN.read_bytes())
        self.plan["rwi"] = quelle["rwi"]
        self.tab = w.tabellen(quelle)

    def test_jahresrate(self):
        unten,nah = t.ziel(self.plan,"N")
        self.assertAlmostEqual(nah[12],100*((19.56/18.75)*(106/103.5)/(105.2/103.2)-1))
        self.assertAlmostEqual((100+unten[3])/(100+nah[3]),(100+unten[12])/(100+nah[12]))
        self.assertAlmostEqual(t.ziel(self.plan,"tarif")[0][12],100*(106/103.5-1))
        self.assertAlmostEqual(t.ziel(self.plan,"soep")[0][12],13)
        self.assertEqual(t.ziel(self.plan,"ohne")[0],nah)

    def test_termine(self):
        for k in self.plan["varianten"]:
            for a in t.ziel(self.plan,k):
                x,y = t.kalender(a)
                self.assertEqual(len(x),12)
                self.assertEqual(len(y),3)
                self.assertEqual(x[-1],1.)
                self.assertTrue(0<y[-1]<1)
                for i,v in enumerate(x):
                    self.assertAlmostEqual(a[12]*v,a[i+1])
                for i,v in enumerate(y):
                    self.assertAlmostEqual((1+a[12]*v/100)*(100+a[12]),100+a[13+i])
        with self.assertRaises(ValueError):
            t.kalender(list(reversed(range(16))))

    def test_sockel(self):
        for art in ("wechsel","verbleib"):
            tab = self.tab[art]
            c = [0.]+tab[0]+[1.]
            for breite in (1.,.5):
                ziehen = t.verteilung(tab,breite)
                for s in (1045,1117,1250,1800):
                    for ziel in (2.4,5.61,13.):
                        werte = [max(1045,s*(1+ziehen(s,ziel,(u+v)/2)/100)) for u,v in zip(c,c[1:])]
                        self.assertEqual(werte,sorted(werte))
                        self.assertAlmostEqual(sum(x*(v-u) for u,v,x in zip(c,c[1:],werte)),s*(1+ziel/100))

    def test_starr(self):
        tab = self.tab["verbleib"]
        c = [0.]+tab[0]+[1.]
        ziehen = t.verteilung(tab,1.,starr=True)
        for s in (1045,1117,1250):
            werte = [ziehen(s,5.61,(u+v)/2) for u,v in zip(c,c[1:])]
            self.assertEqual(min(werte),0)
            self.assertAlmostEqual(sum(x*(v-u) for u,v,x in zip(c,c[1:],werte)),5.61)

    def test_preise(self):
        z = n.preise(self.plan)
        self.assertAlmostEqual(z["deflator"],113.5/117.8)
        self.assertAlmostEqual(z["juli"],100*(117.1/110.3-1))
        self.plan["vpi"]["werte"].pop()
        with self.assertRaises(ValueError):
            n.preise(self.plan)

    def test_altvertrag(self):
        ps = g.b.aufbau(list(g.m.panel(2015,24)),g.w.eingaben()[2])
        self.assertEqual(sum(bool(p.vor[-1][0].tarif) for p in ps),72)
        for p in ps:
            andere = t.ohne_tarif(p)
            h = andere.vor[-1][0]
            self.assertEqual(h.tarif,0)
            self.assertEqual(h.satz,p.vor[-1][0].satz)
            self.assertEqual(h.zeit,p.vor[-1][0].zeit)
        self.assertEqual(sum(bool(p.vor[-1][0].tarif) for p in ps),72)


class Ergebnisse(TestCase):
    @classmethod
    def setUpClass(cls):
        if not n.ZIEL.exists():
            raise SkipTest("Ergebnisse N.1 fehlen")
        cls.d = json.loads(n.ZIEL.read_bytes())

    def test_kontrolle(self):
        self.assertEqual(self.d["kontrolle"],[0.]*4)
        self.assertEqual(self.d["signatur"],n.p.signatur())
        for key,p in dict(pfade=n.p.AUS/"Pfade.json",vorher=n.p.m.ZIEL,basis=l.alt.ZIEL,
                          trend=Path(n.__file__),auswertung=Path(n.a.__file__)).items():
            self.assertEqual(self.d["sha256"][key],sha256(p.read_bytes()).hexdigest())
        self.assertFalse(self.d["freigabe"])
        self.assertIsNone(self.d["empirisch_t12"])
        self.assertFalse(set(g.b.LERNEN)&set(g.b.STARTS))

    def test_unveraendert(self):
        z = self.d["2015"]
        self.assertEqual(z["profile"]["N"],z["profile"]["dauer"])
        for y in ("2015","2022"):
            z = self.d[y]
            self.assertEqual(z["eta"]["fix"],z["eta"]["dauer"])
            self.assertEqual(z["normal"]["fix"],z["normal"]["N"])

    def test_pfade(self):
        z = self.d["2022"]
        for p in g.z.c.PROFILE:
            ref = z["normal"]["dauer"][p]
            for k,profile in z["normal"].items():
                r = profile[p]
                for i in (0,1):
                    self.assertEqual(r["mobil"]["12"][i][0],ref["mobil"]["12"][i][0])
                    for typ in ("wechsel","verbleib"):
                        self.assertEqual(r["mobil"][typ+str(i)]["n"],ref["mobil"][typ+str(i)]["n"])
                if k!="dauer":
                    for i in ("0","1"):
                        self.assertEqual(r["mobil"]["verbleib"+i]["n"],r["trend"][i+"_12"]["n"])
                        self.assertAlmostEqual(r["mobil"]["verbleib"+i]["mittel"],r["trend"][i+"_12"]["mittel"])

    def test_gegenproben(self):
        z = self.d["2022"]["vergleich"]
        for k in ("starr","gleich","halb"):
            self.assertEqual(self.d["trendziel"][k],self.d["trendziel"]["N"])
        for i in ("0","1"):
            self.assertEqual(z["starr"]["verbleib"+i]["minus"],0)
            self.assertEqual(z["gleich"]["verbleib"+i],z["N"]["verbleib"+i])

    def test_bilanzen(self):
        for y in ("2015","2022"):
            for v in self.d[y]["profile"].values():
                for p in v.values():
                    t = p["t12"]
                    for f,count in dict(kurz=272,teil=113,voll=335,alle=720).items():
                        self.assertAlmostEqual(t[f]["n"],count)
                        self.assertAlmostEqual(t[f]["mit_reform"]-t[f]["ohne_reform"],t[f]["euro"])
                    self.assertAlmostEqual(t["alle"]["euro"],sum(t[f]["n"]*t[f]["euro"] for f in n.a.e.FORMEN)/720)
                    for b in p["fenster"].values():
                        self.assertAlmostEqual(b["alle"]["monat"],b["alle"]["lohn"]+b["alle"]["zeit"])
