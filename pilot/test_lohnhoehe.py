"""Bedingte Lohnbeträge P.1, Sicherung der Richtungen und beider Reformvergleiche."""
from bisect import bisect_right
from hashlib import sha256
import json
from pathlib import Path
from unittest import TestCase, SkipTest

from pilot.pruefungen.lohnmodell import hoehe as s, lohnhoehe as h


class Betraege(TestCase):
    def test_quellen(self):
        v = h.o.verteilung(json.loads(h.abbildungen.WERTE.read_bytes()),"O",None)
        for k,x in [("P",5.15931),("spanien",3.89352)]:
            p = h.abwaerts(v,k)
            self.assertAlmostEqual(h.kuerzung(850,300,p),x,places=5)
            self.assertEqual(h.kuerzung(1045,1045,p),0)
            a = [h.kuerzung(i,1045,p) for i in range(1046,1300)]
            self.assertLess(a[54],a[204])
            for i,z in enumerate(a,1046):
                self.assertTrue(0<z<=100*(i-1045)/i)
        with self.assertRaises(ValueError):
            h.kuerzung(1044,1045,p)

    def test_auslesung(self):
        quelle = s.p.prev.p.AUS/"quellen/oecd.pdf"
        if not quelle.exists():
            raise SkipTest("Optionale OECD-Grafik fehlt")
        try:
            import fitz
        except ImportError:
            raise SkipTest("PyMuPDF nur für die PDF-Kontrolle erforderlich")
        self.assertEqual(json.loads(h.WERTE.read_bytes()),h.spanien(quelle))

    def test_grenzen_und_richtung(self):
        for frueh,satz in [(True,[300,305,650,849,850,899,999,1000,1220]),
                            (False,[1045,1046,1100,1199,1200,1299,1490])]:
            for f in (0,.4,1,1.9,8):
                for start in satz:
                    for alt in satz:
                        neu = h.wert(start,alt,f,frueh)
                        self.assertEqual((alt>start,alt<start),(neu>start,neu<start))
                        self.assertGreaterEqual(neu,satz[0])
                        if frueh:
                            self.assertEqual(bisect_right([850,1000],alt),bisect_right([850,1000],neu))
                        if f==1:
                            self.assertEqual(neu,alt)

    def test_klasse(self):
        profil = [(3.,1),(8.,1),(15.,1)]
        self.assertEqual(h.ziel_minus(900,860,True,profil,True),3.)
        self.assertEqual(h.ziel_minus(900,820,True,profil,True),11.5)
        self.assertAlmostEqual(h.ziel_minus(900,820,True,profil,False),26/3)
        self.assertEqual(h.ziel_minus(1100,1050,False,profil,True),3.)

    def test_nenner(self):
        rows = [(1100,1100,True),(1100,1155,True),(1100,1078,True),(1100,1700,False)]
        v, = h.bilanz(rows,[1200],False)
        self.assertEqual((v["n"],v["null"]),(3,1))
        self.assertAlmostEqual(v["mittel"],1)
        self.assertAlmostEqual(v["minus"]["prozent"],-2)
        self.assertAlmostEqual(v["plus"]["euro"],.55)

    def test_zeitpunkt_und_wechsel(self):
        def alt(s,t):
            return t,dict(wechsel=3,verbleib=10)
        neu = h.angebot(alt,[dict(bis=1200,plus=.5,minus=1)],False)
        self.assertEqual(neu(1200,4),alt(1200,4))
        self.assertEqual(neu(None,3),alt(None,3))
        t,a = neu(1100,5)
        self.assertEqual((t,a["wechsel"]),(5,3))
        self.assertAlmostEqual(a["verbleib"],5)


class Reformen(TestCase):
    @classmethod
    def setUpClass(cls):
        if not s.ZIEL.is_file():
            raise SkipTest("Ergebnisse P.1 fehlen")
        cls.d = json.loads(s.ZIEL.read_bytes())

    def test_stand(self):
        self.assertEqual(self.d["kontrolle"],[0.]*4)
        self.assertEqual(self.d["signatur"],s.p.signatur())
        self.assertFalse(self.d["freigabe"])
        self.assertIsNone(self.d["empirisch_t12"])
        self.assertFalse(set(s.p.g.b.LERNEN)&set(s.p.g.b.STARTS))
        for k,f in dict(hoehe=Path(s.__file__),pfade=s.p.AUS/"Pfade.json",vorher=s.p.prev.ZIEL).items():
            self.assertEqual(self.d["sha256"][k],sha256(f.read_bytes()).hexdigest())

    def test_lernziele(self):
        for y,profile in self.d["lernen"].items():
            for fit in profile.values():
                for k,regeln in fit.items():
                    for r in regeln:
                        self.assertLess(abs(r["ist"]-r["ziel"]),.01)
                        if abs(r["ist_minus"]-r["kuerzung"])>.01:
                            self.assertEqual((y,k),("2015","sockel"))
                            self.assertGreater(r["bis"],850)
                            self.assertGreater(r["ist_minus"],r["kuerzung"])
                            self.assertLess(r["minus"],.01)

    def test_grenzhaeufung(self):
        z = self.d["2015"]["normal"]
        for p in z["P"]:
            v,w = [z[key][p]["betraege"][1] for key in ("P","sockel")]
            self.assertEqual(v["abstieg"],w["abstieg"])
            self.assertLess(v["kante"],w["kante"])
            self.assertEqual(w["abstieg"],w["kante"])

    def test_gegenrechnung(self):
        for y in ("2015","2022"):
            z = self.d[y]
            self.assertEqual(z["eta"]["fix"],z["eta"]["O"])
            self.assertEqual(z["normal"]["fix"],z["normal"]["P"])
            for k,profile in z["profile"].items():
                for p,res in profile.items():
                    a = res["t12"]["alle"]
                    self.assertAlmostEqual(a["n"],720)
                    self.assertAlmostEqual(a["mit_reform"]-a["ohne_reform"],a["euro"])
                    for f in res["fenster"].values():
                        self.assertAlmostEqual(f["alle"]["lohn"]+f["alle"]["zeit"],f["alle"]["monat"])
                    neu,alt = [z["normal"][key][p] for key in (k,"O")]
                    if y=="2015":
                        # Burauel nutzt beim Wechsel in einen Minijob 10,50 und
                        # 12 Euro als weitere Grenzen. Die 10-Euro-Auswertung
                        # kann sich deshalb nach dem regulären Angebot ändern.
                        for x,y0 in zip(neu["mobil"]["12"],alt["mobil"]["12"]):
                            self.assertEqual(x[:2],y0[:2])
                            self.assertEqual(sum(x[2:]),sum(y0[2:]))
                            if p=="bonin":
                                self.assertEqual(x,y0)
                        self.assertEqual(neu["betraege"][1]["abstieg"],alt["betraege"][1]["abstieg"])
                    for v,ref in zip(neu["betraege"],alt["betraege"]):
                        self.assertEqual(v["n"],v["plus"]["n"]+v["minus"]["n"]+v["null"])
                        for art in ("plus","minus"):
                            self.assertEqual(v[art]["n"],ref[art]["n"])
                            self.assertEqual(v[art]["prozent"]>0,art=="plus")
