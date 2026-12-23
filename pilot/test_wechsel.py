"""Prüfungen zur Ergänzung von E um konkurrierende Minijobübergänge."""
import json
from math import log
from types import SimpleNamespace
from unittest import TestCase

from pilot.pruefungen.lohnmodell import wechsel as f, wechselpfade as w


class Wechsel(TestCase):
    def setUp(self):
        self.plan=json.loads(f.PLAN.read_bytes())
        self.jobs=f.zieljobs(self.plan,"2015")
        self.q=f.d.Verlauf(1.)
        self.eta=dict.fromkeys(f.e.FORMEN,0.)
        self.p=dict(sv=.2,ohne=.1,bleibt=.7)

    def test_pfad_und_ende(self):
        j=SimpleNamespace(form="kurz",betrieb="B",satz=800,zeit=50,zulage=0)
        b=(j,)
        for ende in [(), (j,j), (SimpleNamespace(form="teil"),),
                     (SimpleNamespace(form="kurz",betrieb="A"),)]:
            self.assertEqual(w.teilpfad([b,b,ende,b],b,1,int,2015),[[40000,50]])
        self.assertEqual(w.teilpfad([(),b],b,1,int,2015),[])
        self.assertEqual(w.teilpfad([b,b],b,1,lambda x:1200,2022),[])

    def test_jahresziel_kein_monatsrisiko(self):
        z=dict(n=dict(unten=100),kandidaten=[("kurz",[1]*6)]*50)
        p=f.wahrscheinlichkeiten(z,self.plan,"2015")
        self.assertAlmostEqual(p["sv"],.074)
        self.assertAlmostEqual(p["ohne"],.064)
        z["ziel"]={"unten":dict(kurz=65,teil=15,voll=10,ohne=10)}
        c=f.schnitt(z,"2015",self.plan,p,f.teilquote(self.plan))
        self.assertAlmostEqual(sum(c["nachher"].values()),1.)
        self.assertAlmostEqual(c["standardisiert"]["ohne"],.032*.432)
        self.assertAlmostEqual(c["standardisiert"]["voll"]+c["standardisiert"]["teil"],.037*.432)
        with self.assertRaises(ValueError):
            f.wahrscheinlichkeiten(z,self.plan,"2015",skala=10.)

    def test_zieljobs(self):
        self.assertAlmostEqual(f.teilquote(self.plan),51196/56406)
        for jahr in ("2015","2022"):
            for name in ("teil_euro","tief","hoch"):
                z=f.zieljobs(self.plan,jahr,name)
                self.assertAlmostEqual(sum(x for x,_,_ in z),1.)
                self.assertAlmostEqual(sum(x for x,h,_ in z if h<130),f.teilquote(self.plan))
                self.assertAlmostEqual(sum(x for x,_,weg in z if weg=="intern"),34/37)

    def test_log_nur_verbleibende(self):
        z=dict(kandidaten=[("kurz",[(40000,50)])])
        g=100*log(8.5/8)
        x,y=f.aenderung(z,"2015",self.q,self.eta,self.p,[(1.,100,"intern")],1,(2,g,0.))
        self.assertAlmostEqual(x,g*.9/1.9-g/2)
        self.assertAlmostEqual(y,20*log(2)/1.9)
        self.assertEqual(f.aenderung(z,"2022",self.q,self.eta,dict(sv=0.,ohne=0.),[],2,(2,0.,0.)),(0.,0.))

    def test_extern_im_betriebsvergleich_entfernt(self):
        z=dict(kandidaten=[("kurz",[(44000,40)])])
        g=100*log(12/11)
        x,y=f.aenderung(z,"2022",self.q,self.eta,self.p,[(1.,100,"extern")],1,(2,g,0.))
        self.assertAlmostEqual(x,g*.7/1.7-g/2)
        self.assertEqual(y,0.)

    def test_feste_gruppe_inklusive_null(self):
        z=dict(kandidaten=[("kurz",[(40000,50)]*13)]*16)
        m=f.matrix([("kurz","kurz",40000,50,720*16)])
        alt={"alle":dict(n=720*16,euro=25.,stunden=0.)}
        a=f.t12(z,alt,m,"2015",self.q,self.eta,self.p,[(1.,100,"intern")],1.)
        self.assertAlmostEqual(a["werte"]["alle"]["euro"],25+(.2*(850-425)-.1*425)/720)
        self.assertAlmostEqual(sum(a["matrix"]["kurz"].values()),720)
        self.assertAlmostEqual(a["matrix"]["kurz"]["ohne"],.1)
        self.assertEqual(m["kurz"]["kurz"],720)
        with self.assertRaises(ValueError):
            f.matrix([("kurz","kurz",40000,50,719*16)])

    def test_hintergrund_haelt_personenzahl(self):
        z=[("kurz","kurz",40000,50,360*16),("kurz","voll",160000,160,360*16)]
        alt=dict(matrix=f.matrix(z),werte=dict(alle=dict(euro=12.5,stunden=0.)))
        x=f.hintergrund(z,"2015",self.plan,self.q,self.eta,alt)
        self.assertAlmostEqual(sum(x["reihe_neu"].values()),720)
        self.assertAlmostEqual(x["reihe_neu"]["voll"]/720,x["sv_szenario"])
        self.assertAlmostEqual(x["euro"],25*(1-x["sv_szenario"]))

    def test_referenz_e(self):
        w.eingaben()
        self.assertEqual(f.REGEL,"zwei")
