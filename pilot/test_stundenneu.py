"""Prüfungen zur Stundenrechnung auf den G-Pfaden."""
import json
from hashlib import sha256
from math import log
from statistics import mean
from unittest import TestCase

from pilot.pruefungen.lohnmodell import stundenneu as h


class Reaktion(TestCase):
    def test_quelle_und_fenster(self):
        plan = json.loads(h.PLAN.read_bytes())
        for n,x in zip(("okt","nov","dez"),(-1.11,-1.08,-.81)):
            self.assertAlmostEqual(h.stunden2022(plan)[n],x)
        self.assertEqual(plan["vertrag"]["welle15"]["sv"],[-3.75,1.56])
        self.assertTrue(set(h.g.b.LERNEN).isdisjoint(h.g.b.STARTS))

    def test_kandidat_ersetzt_und_abgang_nur_im_nenner(self):
        z = dict(studie={"6":[["kurz",True,"kurz",32000,40,2],
                              ["kurz",False,"kurz",36000,40,1]]},
                 kandidaten=[["kurz",[[32000,40]]*6]])
        q = h.d.Verlauf(.5)
        zeile = h.monat(z,"2015",6,"kurz",q,dict(sv=.4,ohne=.2),[(1.,80,"intern")])
        a = zeile.effekt(dict.fromkeys(h.e.FORMEN,.25))
        self.assertAlmostEqual(a["lohn"],100*(1.4*.5+.4)*log(850/800)/1.8)
        self.assertAlmostEqual(a["zeit"],100*(-1.4*.5*.25*log(850/800)+.4*log(2))/1.8)
        self.assertAlmostEqual(a["monat"],a["lohn"]+a["zeit"])
        with self.assertRaises(ValueError):
            h.monat(z,"2022",6,"kurz",q,dict(sv=.4,ohne=0),[])

    def test_zeitliche_gewichtung(self):
        eta = dict(frueh=dict(kurz=.4,teil=.8,voll=.8),spaet=dict(kurz=.4,teil=.2,voll=.2))
        anker = [4,13]
        self.assertEqual(h.faktor(eta,1,anker),eta["frueh"])
        self.assertEqual(h.faktor(eta,16,anker),eta["spaet"])
        self.assertAlmostEqual(h.faktor(eta,7,anker)["voll"],.6)
        g = {2:.3,7:.2,16:.5}
        r = {t:h.Zeile(h.e.Kontrast(dict(kurz=.5,teil=t,voll=2),{.6:.3}),.7,.4) for t in g}
        test = h.buendeln(r,g,anker).effekt(dict(kurz=.4,teil=.8,voll=.2))
        for k,v in h.fenster({"alle":r},g,eta,anker)["alle"].items():
            self.assertAlmostEqual(test[k],v)
        with self.assertRaises(ValueError):
            h.anteil(2,[4,4])

    def test_oktober_ohne_spaetere_ziele(self):
        ep = json.loads(h.e.PLAN.read_bytes())
        plan = json.loads(h.PLAN.read_bytes())
        daten = {"profil":{k:{1:h.Zeile(h.e.Kontrast(dict(kurz=m,teil=1,voll=v),{}))}
                           for k,m,v in (("kurz",6,0),("alle",2,3))}}
        a = h.schaetzen(daten,"2022",{},plan,ep)
        plan["stunden_2022"].update(nov=20,dez=90)
        plan["brutto_se"] = None
        self.assertEqual(a,h.schaetzen(daten,"2022",{},plan,ep))
        for k,ziel in (("alle",-1.11),("kurz",-2.)):
            self.assertAlmostEqual(daten["profil"][k][1].effekt(a["H"]["frueh"])["zeit"],ziel,places=4)


class Ergebnis(TestCase):
    def setUp(self):
        if not h.ZIEL.is_file():
            self.skipTest("H noch nicht berechnet")
        self.z = json.loads(h.ZIEL.read_bytes())

    def test_referenz(self):
        z = self.z
        self.assertEqual(z["plan"],json.loads(h.PLAN.read_bytes()))
        self.assertFalse(z["freigabe"])
        self.assertIsNone(z["empirisch_t12"])
        self.assertLess(max(z["kontrolle"]),1e-8)
        self.assertEqual(len(z["kontrolle"]),4)
        self.assertEqual(z["sha256"]["referenz"],sha256((h.g.AUS/"Ergebnisse.json").read_bytes()).hexdigest())
        self.assertAlmostEqual(z["mae"]["G"],.7952461,places=6)
        self.assertAlmostEqual(z["mae"]["H"],.9082786,places=6)

    def test_bilanzen_jeder_variante(self):
        for y,namen in h.d.FENSTER.items():
            a = self.z[y]
            for k,profile in a["profile"].items():
                for eta in a["eta"][k].values():
                    self.assertTrue(all(0<=v<=1 for v in eta.values()))
                for p,v in profile.items():
                    for n,gruppen in v["fenster"].items():
                        for gruppe,b in gruppen.items():
                            self.assertAlmostEqual(b["lohn"],a["profile"]["G"][p]["fenster"][n][gruppe]["lohn"])
                            self.assertAlmostEqual(b["lohn"]+b["zeit"],b["monat"])
                    for feld in ("euro","stunden"):
                        self.assertAlmostEqual(sum(v["t12"][k][feld]*n for k,n in
                            [("kurz",272),("teil",113),("voll",335)])/720,v["t12"]["alle"][feld])
                    for b in v["t12"].values():
                        self.assertAlmostEqual(b["vorher"]+b["umwandlung"]+b["abgang"],b["euro"])
                self.assertAlmostEqual(a["mae"][k],mean(abs(v["fenster"][n]["alle"]["monat"]-
                    self.z["ziele"][n]["monat"]) for v in profile.values() for n in namen))

    def test_diagnose(self):
        y = self.z["2015"]
        self.assertLess(y["zeitfehler"]["H"]["vertrag"],y["zeitfehler"]["G"]["vertrag"])
        self.assertGreater(y["eta"]["H"]["frueh"]["kurz"],.98)
        self.assertLess(y["eta"]["pfade"]["frueh"]["kurz"],.01)
        self.assertAlmostEqual(y["mittel"]["H"]["t12"]["alle"]["euro"],23.912,places=3)
        self.assertAlmostEqual(self.z["2022"]["mittel"]["H"]["t12"]["alle"]["euro"],36.699,places=3)
