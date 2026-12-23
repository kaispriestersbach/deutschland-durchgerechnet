"""Reaktion E. Wechsel, Deckel, Normierung, Identifikation und Schätzung."""
import json
from math import log
from unittest import TestCase

from pilot.pruefungen.lohnmodell import arbeitszeit as a


class Arbeitszeit(TestCase):
    def setUp(self):
        self.plan = json.loads(a.PLAN.read_bytes())
        self.q = a.s.d.Verlauf(1.)
        self.eta = dict(kurz=.2, teil=.1, voll=.5)

    def test_interaktionen(self):
        f = a.faktoren(self.plan["ohlert"]["niedrig"])
        self.assertAlmostEqual(f["voll"], 6/10.8)
        self.assertAlmostEqual(f["teil"], 1.1/13.2)
        self.assertAlmostEqual(f["kurz"], 8.7/17.1)
        self.assertAlmostEqual(f["teil"]/f["voll"], .15)

    def test_vorher_gruppieren_nachher_reagieren(self):
        z = {"1":[["teil",True,"voll",160000,160,1],["teil",False,"teil",130000,100,2],
                  ["voll",True,"teil",90000,90,1],["voll",False,"voll",192000,160,1]]}
        for vorher,f in [("teil","voll"),("voll","teil")]:
            k = a.kontrast(z,{1:1},self.q,"2022",vorher)
            v = k.effekt(self.eta)
            self.assertAlmostEqual(v["lohn"],100*log(1.2))
            self.assertAlmostEqual(v["zeit"],-self.eta[f]*v["lohn"])
            self.assertAlmostEqual(v["monat"],v["lohn"]+v["zeit"])
        with self.assertRaises(ValueError):
            a.kontrast(z,{1:1},self.q,"2022","kurz")

    def test_grenze_nur_einmal(self):
        daten = {"1":[["kurz",True,"kurz",44935,43,3],["kurz",False,"kurz",39000,30,1]]}
        for alt in (True,False):
            k = a.kontrast(daten,{1:1},self.q,"2022","kurz",alt)
            v = k.effekt(self.eta)
            self.assertAlmostEqual(v["monat"],100*log(45000/44935) if alt else 80*log(12/10.45))

    def test_kontrollgruppe_mit_luecke_und_kalender(self):
        z = {"1":[["kurz",True,"kurz",40000,60,1],["kurz",False,"kurz",44100,56,1]],
             "2":[["kurz",True,"teil",75000,100,4],["kurz",False,"voll",160000,160,6]]}
        q = a.s.d.Verlauf(.5,"aufbau")
        k = a.kontrast(z,{1:.2,2:.8},q,"2015","alle")
        self.assertAlmostEqual(k.effekt(self.eta)["zeit"],
            -10*(log(510/450)-log(476/450))-60*.1*log(8.5/7.5))

    def test_ausgangsgruppe_ohne_job(self):
        z = [["teil","ohne",0,0,1],["teil","voll",160000,160,1],["kurz","ohne",0,0,2]]
        c = a.kohorte(z,"2022",self.eta,self.q)
        self.assertEqual(c["alle"]["n"],4)
        self.assertEqual(c["kurz"]["euro"],0)
        self.assertAlmostEqual(c["alle"]["euro"],400*(1.2**.5-1))
        self.assertAlmostEqual(c["teil"]["stunden"],80*(1.2**(-.5)-1))

    def test_schaetzung(self):
        z = [(a.Kontrast({f:10.*(f==k) for f in a.FORMEN},{}),10*v,1.) for k,v in self.eta.items()]
        for k,v in a.anpassen(z,3).items():
            self.assertAlmostEqual(v,self.eta[k],places=5)
        self.assertAlmostEqual(a.anpassen(z,2)["voll"],.3)
        self.assertAlmostEqual(a.anpassen(z,1)["kurz"],.8/3,places=5)
        with self.assertRaises(ValueError):
            a.anpassen(z[:2],3)
        e = a.anpassen(z,3,.15)
        self.assertAlmostEqual(e["teil"],.15*e["voll"])

    def test_referenz(self):
        dp, *_ = a.s.eingaben()
        self.assertEqual(dp["c_eta"],.327)
        self.assertAlmostEqual(a.s.d.Verlauf(**self.plan["d"]["2015"])(13),.6056515863)
        self.assertAlmostEqual(a.s.d.Verlauf(**self.plan["d"]["2022"])(13),.95541024)
