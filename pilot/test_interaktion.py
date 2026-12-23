"""I.1. Auswahl, Wahrscheinlichkeiten, Einzelbeiträge und Ergebnisidentitäten."""
from hashlib import sha256
import json
from types import SimpleNamespace
from unittest import TestCase

from pilot.pruefungen.lohnmodell import interaktion as m
from pilot.pruefungen.lohnmodell import interaktionspfade as i


class Regeln(TestCase):
    def test_schwelle(self):
        for cents,h,typ in [(749,52,"frei2"),(750,53,"bindet3"),(349,55,"rest"),(550,35,"frei1")]:
            self.assertEqual(i.klasse(SimpleNamespace(brutto=cents*h,zeit=h)),typ)

    def test_verlauf(self):
        a,b,c = (SimpleNamespace(form=x,betrieb=y) for x,y in
                 [("kurz",1),("teil",1),("kurz",2)])
        for weg,typ in [([(a,)],"stabil"),([(b,),(a,)],"zurueck"),([(b,)],"form"),
                        ([(c,)],"betrieb"),([()],"ohne")]:
            self.assertEqual(i.art(a,weg),typ)

    def test_zielquoten(self):
        n = dict(basis_voll=100,aktiv_voll=50,stunden_75=1,stunden_85=1,bindet3=50,
                 frei3=50,aktiv_bindet3=30,aktiv_frei3=20)
        ip,fp = [json.loads(p.read_bytes()) for p in (i.PLAN,m.f.PLAN)]
        r = m.kalibrieren(n,ip,fp)
        a = m.juni(n,r)
        self.assertAlmostEqual(a["alle"]["wechsel"],.037)
        self.assertAlmostEqual(a["alle"]["abgang"],.032)
        self.assertAlmostEqual(a["voll"]["wechsel"],.0128)
        self.assertAlmostEqual(r["p"]["bindet3"][0]/r["p"]["frei3"][0],.0343/.0047)
        self.assertEqual(r["stunden"],80)
        with self.assertRaises(ValueError):
            m.kalibrieren(dict(n,aktiv_voll=1),ip,fp)

    def test_konkurrenz(self):
        r = dict(p=dict(voll=[.1,0.],frei2=[.2,.1]),stunden=80)
        self.assertEqual(m.quote(r,"frei2",3),(.1,.05))
        self.assertEqual(m.quote(r,"frei2",12),(.2,.1))
        def rechnen(form,std,k,eta):
            return list(m.optionen((form,std*700,std,k,"stabil"),"2015",6,lambda t:.6,
                                     dict.fromkeys(m.e.FORMEN,eta),r,(90,4.5)))
        for form,std,k in [("voll",160,"voll"),("kurz",40,"frei2")]:
            alt,neu = [rechnen(form,std,k,eta) for eta in (.1,.9)]
            self.assertAlmostEqual(sum(z[1] for z in neu),1.)
            self.assertEqual(alt[1:],neu[1:])
            self.assertNotEqual(alt[0],neu[0])
        self.assertEqual(rechnen("voll",160,"voll",.2)[1][-2:],(-440.,-80.))
        self.assertEqual(rechnen("kurz",40,"frei2",.2)[1][-2:],(-280.,-40.))

    def test_auswahl(self):
        rows = [["kurz",True,"kurz",32000,40,"frei3","stabil",3],
                ["kurz",False,"kurz",36000,40,"","stabil",2]]
        for k in ("teil","voll"):
            rows.extend([[k,u,k,160000,160,"","stabil",1] for u in (True,False)])
        def messung(p):
            return m.studie(rows,"2015",6,lambda t:.5,dict.fromkeys(m.e.FORMEN,.4),
                            dict(p=dict(frei3=[p,.1])),(90,4.5),False)["kurz"]
        self.assertAlmostEqual(messung(.2)["stabil_zeit"],messung(0)["stabil_zeit"])
        self.assertGreater(messung(.2)["zeit"],messung(0)["zeit"])


class Ausgabe(TestCase):
    def setUp(self):
        if not m.ZIEL.exists():
            self.skipTest("I.1 noch nicht berechnet")
        self.z = json.loads(m.ZIEL.read_bytes())

    def test_referenzen(self):
        z = self.z
        self.assertEqual(z["plan"],json.loads(i.PLAN.read_bytes()))
        self.assertEqual(z["sha256"]["referenz"],sha256(m.h.ZIEL.read_bytes()).hexdigest())
        self.assertEqual(len(z["kontrolle"]),8)
        self.assertLess(max(z["kontrolle"]),1e-8)
        self.assertAlmostEqual(z["mae"]["I"],.83427294)
        def gleiche_werte(a,b):
            if isinstance(a,dict):
                self.assertEqual(set(a),set(b))
                for k,v in a.items():
                    gleiche_werte(v,b[k])
            else:
                self.assertAlmostEqual(a,b,places=10)
        gleiche_werte(z["2022"]["mittel"]["H"],z["2022"]["mittel"]["I"])
        self.assertFalse(z["freigabe"])
        self.assertIsNone(z["empirisch_t12"])

    def test_bilanzen(self):
        for y in m.d.FENSTER:
            for k,profile in self.z[y]["profile"].items():
                for v in profile.values():
                    b = v["t12"]
                    for name,n in dict(kurz=272,teil=113,voll=335,alle=720).items():
                        self.assertAlmostEqual(b[name]["n"],n)
                        for a in b[name]["anteile"].values():
                            self.assertGreaterEqual(a["n"],0)
                    for feld in ("stunden","euro"):
                        self.assertAlmostEqual(b["alle"][feld],sum(b[f]["n"]*b[f][feld]
                                               for f in m.e.FORMEN)/720)
                    for gruppen in v["fenster"].values():
                        for a in gruppen.values():
                            self.assertAlmostEqual(sum(a[w] for w in m.ART),a["zeit"])
                            self.assertAlmostEqual(a["monat"],a["lohn"]+a["zeit"])

    def test_zusatzwechsel(self):
        z = self.z["2015"]
        for a in z["juni"]["I"].values():
            self.assertGreater(a["bindet"]["wechsel"],a["frei"]["wechsel"])
            self.assertAlmostEqual(a["voll"]["wechsel"],.0128,places=4)
        self.assertEqual(z["regeln"]["H"],z["regeln"]["I_alt"])
        self.assertEqual(z["regeln"]["I"],z["regeln"]["H_wechsel"])
        self.assertEqual(z["eta"]["I"],z["eta"]["I_alt"])
        self.assertEqual(z["eta"]["H"],z["eta"]["H_wechsel"])
        self.assertLess(z["mittel"]["I"]["t12"]["alle"]["euro"],
                        z["mittel"]["nur_minijob"]["t12"]["alle"]["euro"])

    def test_interaktion_und_grenze(self):
        a = self.z["2015"]["mittel"]
        def wert(k):
            return a[k]["t12"]["alle"]["euro"]
        kreuz = (wert("I")-wert("I_alt"))-(wert("H_wechsel")-wert("H"))
        self.assertAlmostEqual(kreuz,self.z["kreuz"]["alle"]["euro"])
        self.assertAlmostEqual(kreuz,-.00089118)
        self.assertAlmostEqual(a["nur_grenze"]["fenster"]["welle16"]["kurz"]["stabil_zeit"],-5.5068,places=4)
        self.assertAlmostEqual(self.z["2022"]["mittel"]["nur_grenze"]["fenster"]["okt"]["kurz"]["stabil_zeit"],0)
