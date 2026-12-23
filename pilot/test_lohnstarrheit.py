"""O.1. Quellen, Änderungsrichtungen, Ausgangsklassen, Ergebnisse beider Reformen."""
from bisect import bisect_right
from hashlib import sha256
import json
from pathlib import Path
from unittest import TestCase, SkipTest

from pilot.pruefungen.lohnmodell import starrheit as s
from pilot.pruefungen.lohnmodell.starrpfade import o, w, b, g, l, abbildungen


class Verteilungen(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tab = w.tabellen(json.loads(l.PLAN.read_bytes()))
        cls.raw = json.loads(abbildungen.WERTE.read_bytes())
        cls.v = {k:o.verteilung(cls.raw,k,cls.tab)
                 for k in json.loads(abbildungen.PLAN.read_bytes())["varianten"]}

    def test_quellen(self):
        self.assertEqual(list(self.raw["de"]),list(map(str,range(1985,1998))))
        for h in self.raw["de"].values():
            self.assertEqual(len(h),101)
            self.assertTrue(min(h)>=0 and 99<sum(h)<101)
        for anteile,links,rechts in self.v.values():
            self.assertAlmostEqual(sum(anteile),1.)
            self.assertTrue(min(anteile)>0)
            for _,x,p in (links,rechts):
                self.assertEqual(list(x),sorted(x))
                self.assertAlmostEqual(sum(p),1.)
        self.assertEqual(self.v["O"][0],self.v["breit"][0])
        self.assertAlmostEqual(self.v["O"][0][0],.16726743,places=6)
        self.assertAlmostEqual(self.v["grund"][0][2],.6660395)
        with self.assertRaises(ValueError):
            o.verteilung(self.raw,"fehler",self.tab)

    def test_trend_und_vorzeichen(self):
        for v in self.v.values():
            (d,n,p),links,rechts = v
            ziehen = o.spaet(v)
            for s in (1045,1046,1140,1240):
                for ziel in (4.81,5.61):
                    mu = 0.
                    for (cdf,_,massen),start,breite in [(links,0,d),(rechts,1-p,p)]:
                        for a,m in zip([0.]+cdf,massen):
                            u = start+breite*(a+m/2)
                            x = ziehen(s,ziel,u)
                            self.assertGreaterEqual(round(s*(1+x/100)),1045)
                            if start:
                                self.assertGreater(x,0.)
                            elif s==1045:
                                self.assertEqual(x,0.)
                            else:
                                self.assertLess(x,0.)
                            mu += x*m*breite
                    self.assertAlmostEqual(mu,ziel)
                    self.assertEqual(ziehen(s,ziel,d+n/2),0.)

    def test_zielklassen(self):
        kanten = [850,1000]
        gewichte = [(1.,2.,4.8),(1.,1.1,1.5),b.EINS]
        alt = b.verteilung(self.tab,kanten)
        for v in self.v.values():
            neu = o.frueh(v,self.tab,kanten)
            for satz in (300,301,510,790,849,850,870,999,1000,1300):
                for i in range(120):
                    los = (3,i/120,.3)
                    a,x = alt(satz,los,gewichte)
                    t1,y = neu(satz,los,gewichte)
                    self.assertEqual((a,x["wechsel"]),(t1,y["wechsel"]))
                    def gruppe(r):
                        return bisect_right(kanten,round(satz*(1+r["verbleib"]/100)))
                    self.assertEqual(gruppe(x),gruppe(y))

    def test_quellenwiederholung(self):
        root = s.p.AUS/"quellen"
        if not (root/"bauer.pdf").is_file() or not (root/"adp.pdf").is_file():
            raise SkipTest("Optionale Originalgrafiken fehlen")
        try:
            import fitz
        except ImportError:
            raise SkipTest("PyMuPDF nur zur Kontrolle der Originalgrafiken nötig")
        plan = json.loads(abbildungen.PLAN.read_bytes())
        for k,f,j,auslesen in (("de","bauer.pdf",36,abbildungen.deutsch),("us","adp.pdf",68,abbildungen.usa)):
            self.assertEqual(auslesen(abbildungen.lesen(root/f,plan[k],j)),self.raw[k])


class Reformen(TestCase):
    @classmethod
    def setUpClass(cls):
        if not s.ZIEL.is_file():
            raise SkipTest("Auswertung O.1 fehlt")
        cls.d = json.loads(s.ZIEL.read_bytes())

    def test_stand(self):
        self.assertEqual(self.d["kontrolle"],[0.]*4)
        self.assertEqual(self.d["signatur"],s.p.signatur())
        self.assertFalse(self.d["freigabe"])
        self.assertIsNone(self.d["empirisch_t12"])
        self.assertFalse(set(g.b.LERNEN)&set(g.b.STARTS))
        for k,f in dict(starrheit=Path(s.__file__),pfade=s.p.AUS/"Pfade.json",vorher=s.p.n.ZIEL).items():
            self.assertEqual(self.d["sha256"][k],sha256(f.read_bytes()).hexdigest())

    def test_bilanzen(self):
        for y in ("2015","2022"):
            z = self.d[y]
            self.assertEqual(z["eta"]["fix"],z["eta"]["N"])
            self.assertEqual(z["normal"]["fix"],z["normal"]["O"])
            for k,profile in z["profile"].items():
                for typ in ("verbleib0","verbleib1","wechsel0","wechsel1"):
                    r = z["vergleich"][k][typ]
                    self.assertAlmostEqual(sum(r[a] for a in ("minus","null","plus")),100.)
                    self.assertEqual(r["n"],z["vergleich"]["N"][typ]["n"])
                    if typ.startswith("wechsel"):
                        self.assertEqual(r,z["vergleich"]["N"][typ])
                for p,res in profile.items():
                    a = res["t12"]["alle"]
                    self.assertAlmostEqual(a["n"],720)
                    self.assertAlmostEqual(a["mit_reform"]-a["ohne_reform"],a["euro"])
                    for f in res["fenster"].values():
                        self.assertAlmostEqual(f["alle"]["lohn"]+f["alle"]["zeit"],f["alle"]["monat"])
                    if y=="2015":
                        self.assertEqual(z["normal"][k][p]["mobil"]["12"],z["normal"]["N"][p]["mobil"]["12"])
