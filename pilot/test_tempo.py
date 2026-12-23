"""Zeitprofil D, Messkalender und Rückvergleich gegen C."""
from unittest import TestCase

from pilot.pruefungen.lohnmodell import tempo as d, zeitpfade as z
from pilot.pruefungen.lohnmodell.regel import Regel, Angebot


class Tempo(TestCase):
    def setUp(self):
        self.plan = d.eingaben()[0]

    def test_feldverlauf(self):
        f = d.gewichte(self.plan)
        self.assertAlmostEqual(f["welle15"][1], .288)
        self.assertAlmostEqual(sum(f["welle16"][i] for i in [13,14]), .709)
        for k, v in (("welle15",2.606), ("welle16",14.029)):
            self.assertAlmostEqual(sum(f[k].values()), 1)
            self.assertAlmostEqual(sum(x*w for x,w in f[k].items()), v)
            self.assertEqual(d.gewichte(self.plan,"kontakt")[k], {i+1:w for i,w in f[k].items()})
        self.assertEqual(d.gewichte(self.plan,"juni")["welle16"], {18:1.})
        with self.assertRaises(ValueError):
            d.gewichte(dict(self.plan, feld={"2015":[0,200,100,1000]}))

    def test_alter(self):
        a, i = z.zeitachse(2015)
        self.assertEqual((a[i],a[i+12],a[-1]), ("2015-01","2016-01","2016-08"))
        self.assertEqual(a[:len(z.r.MONATE)], z.r.MONATE)
        self.assertEqual(z.zeitachse(2022)[1], 2)
        u = z.umfeld(2015,2015)
        self.assertTrue(all(u[k]==v for k,v in z.r.umgebung(2015,24).items()))

    def test_kurve(self):
        p = d.Verlauf(.1, "aufbau")
        self.assertEqual(p(-1), 0)
        self.assertAlmostEqual(p(2), .19)
        self.assertAlmostEqual(p(13), 1-.9**13)
        self.assertTrue(all(p(i) <= p(i+1) <= 1 for i in range(25)))
        self.assertEqual(d.Verlauf(.8)(13), .8)
        self.assertEqual(d.Verlauf(.8, "rueckgang")(3), .8)
        self.assertEqual(d.Verlauf(.8, "rueckgang")(13), .4)
        with self.assertRaises(ValueError):
            d.Verlauf(-.1)

    def test_wiedergewinnung(self):
        vorlage = d.Verlauf(.07,"aufbau")
        daten = [([(i,i,8.,-2.,1.,-1.)], vorlage(i)*10, 1.) for i in (1,6,13)]
        self.assertAlmostEqual(d.fit(daten,"aufbau").wert, .07, places=6)
        self.assertEqual(d.fit([(daten[0][0], 11., 1.)],"sofort").wert, 1.)
        with self.assertRaises(ValueError):
            d.fit([],"sofort")

    def test_auslassen(self):
        z = {n: [[(i,i,8.,-2.,1.,-1.)]] for i,n in [(1,"welle15"),(13,"welle16"),(1,"okt")]}
        lohn = dict(welle15=1., welle16=8., okt=6.)
        a = d.zeitprofile(z,lohn,.8)
        b = d.zeitprofile(z,dict(lohn,welle16=1.,nov=50.,dez=10.),.8)
        self.assertEqual(a["2015"]["frueh"],b["2015"]["frueh"])
        self.assertNotEqual(a["2015"]["D"],b["2015"]["D"])
        self.assertEqual(a["2022"]["D"],b["2022"]["D"])
        self.assertAlmostEqual(a["2022"]["D"](3), .6)
        self.assertEqual(a["2022"]["konstant"], a["2022"]["D"])
        self.assertAlmostEqual(a["2015"]["konstant"](1), .45)
        self.assertAlmostEqual(a["2015"]["konstant"](13), .45)

    def test_versatz_im_stundenlohn(self):
        p = dict(versatz={"1_geld":dict(voll=(10,-3),B=(8,-2)),
                          "1_zeit":dict(voll=(12,-4),B=(5,-1))})
        z = d.zeilen(p,{1:1.},"versatz")
        self.assertEqual(d.messen(z,d.Verlauf(.5,"aufbau")),dict(lohn=6.5, monat=3.5, zeit=-3.))
        self.assertEqual(d.messen(z,None),dict(lohn=7, monat=6, zeit=-1))

    def test_lineare_erwartung_t12(self):
        p = d.Verlauf(.08,"aufbau")
        j = Angebot(45000,60,True,850,45000)
        for i in (1,5,13,16):
            voll = Regel(1,.327).effekt(j,i)
            exakt = Regel(p(i),.327).effekt(j,i)
            for x,y in zip(voll,exakt):
                self.assertAlmostEqual(x*p(i),y)
        x = d.kohorte(dict(kohorte=[dict(monat=[[2.,-3.,5.,.75]]*13)]),{"D":p,"B":None})
        self.assertEqual(x[-1]["t"],13)
        self.assertAlmostEqual(x[-1]["euro"]["D"],2*p(13))
        self.assertEqual(x[-1]["euro"]["B"],5.)
