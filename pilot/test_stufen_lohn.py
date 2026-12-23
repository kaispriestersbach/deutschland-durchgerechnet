"""Rechentests für Ziel, Erfüllung, Beschäftigungswechsel und Gegenwelt in Q.4."""
from dataclasses import replace
import unittest
from unittest.mock import patch

try:
    import numpy as np
except ModuleNotFoundError as e:
    raise unittest.SkipTest("Q.4 benötigt NumPy") from e

from .pruefungen.lohnmodell.robustpfade import Lauf, Panel, Probe
from .pruefungen.lohnmodell.stufen import Stufenlauf, Stufenprobe
from .pruefungen.lohnmodell.stufenlauf import DAUERN, auswerten, messen, varianten


class TestStufen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.laeufe = {g:Stufenlauf(Panel(y,[11]),"Q.3") for y,g in ((2015,45000),(2022,52000))}

    def muster(self, angebote, monate=3, eta=1.):
        # Eine Stelle in allen Spalten. Die tatsächliche Monatsregel bleibt aktiv.
        lauf = self.laeufe[52000]
        z = lauf.basis[lauf.panel.vor-1]
        z = replace(z, status=np.ones_like(z.status))
        p = Stufenprobe(grenze=52000,sofort=True,monate=monate,einheitlich=True,stunden=eta)
        s = {k:np.array([[v]]) for k,v in vars(p).items() if k != "basis"}
        pfad = []
        for i,(form,w,h,extern) in enumerate(angebote):
            form = np.full_like(z.status,form)
            w = np.full_like(z.lohn,w)
            h = z.bezahlt if h is None else np.full_like(z.bezahlt,h)
            extern = np.full_like(z.gekuerzt,extern)
            with patch.object(lauf,"normal",return_value=(form,w,h,extern)):
                z = lauf.schritt(z,lauf.panel.vor+i,s)
            pfad.append(z)
        return pfad

    def test_ein_ziel_trotz_neuer_luecken(self):
        # 108 × 11/12 = 99 Stunden. Auch ohne erneute Lücke läuft der Plan.
        pfad = self.muster([(1,1100,108.,False),(1,1200,None,False),
                            (1,1050,None,False),(1,1100,None,False)])
        self.assertEqual([z.bezahlt.item(0) for z in pfad],[105,102,99,99])
        self.assertEqual([z.beginn.item(0) for z in pfad],[True,False,False,False])
        self.assertEqual(sum(z.rate.item(0) for z in pfad),9.)

    def test_vorzeitige_kuerzung_anrechnen(self):
        pfad = self.muster([(1,1100,108.,False),(1,1200,100.,False),(1,1200,None,False)])
        self.assertEqual([z.rate.item(0) for z in pfad],[3.,0.,1.])
        self.assertEqual(pfad[-1].bezahlt.item(0),99.)

    def test_deckel_erfuellt_ziel(self):
        pfad = self.muster([(2,1100,46.,False)]+[(2,1200,None,False)]*3,eta=.2)
        for z in pfad:
            self.assertFalse(z.rate.any())
            self.assertAlmostEqual(z.bezahlt.item(0),520/12)
        self.assertGreater(pfad[0].ziel.item(0),0.)

    def test_intern_extern_und_wiedereinstieg(self):
        pfad = self.muster([(1,1100,108.,False),(0,1100,162.,False),
                            (0,1100,162.,True),(5,1100,162.,False),(1,1100,108.,True)])
        self.assertEqual([z.beginn.item(0) for z in pfad],[True,False,True,False,True])
        self.assertEqual(pfad[1].verworfen.item(0),6.)
        self.assertEqual(pfad[1].bezahlt.item(0),162.)
        self.assertEqual(pfad[3].bezahlt.item(0),0.)
        self.assertFalse(pfad[3].gekuerzt.any())

    def test_volle_einmalprobe_und_placebo(self):
        for g,l in self.laeufe.items():
            alt = Lauf(l.panel,l.name)
            p = Stufenprobe(grenze=g,mini_grenze=45000)
            for (b,z),(_,r) in zip(l.paar([p,Stufenprobe(lohn=False)]),
                                   alt.paar([Probe(grenze=g,einmal=True)])):
                for key in vars(b):
                    np.testing.assert_array_equal(getattr(z,key)[0],getattr(r,key)[0])
                    np.testing.assert_array_equal(getattr(z,key)[1],getattr(b,key))

    def test_angebot_nur_minijobs(self):
        l = self.laeufe[52000]
        z = l.basis[l.panel.vor-1]
        t = l.panel.vor
        neu,w,h,_ = l.normal(z,t)
        _,_,h2,_ = l.normal(z,t,45000,52000)
        np.testing.assert_array_equal(h2[neu != 2],h[neu != 2])
        self.assertTrue((h2 >= h).all())
        self.assertTrue((h2[neu == 2]*w[neu == 2] <= 52000+1e-8).all())

    def test_bilanz_und_reihenfolge(self):
        for g,l in self.laeufe.items():
            proben = [varianten(g)[str(d)] for d in DAUERN]
            daten = list(auswerten(l,proben))
            self.assertEqual(daten,list(auswerten(l,proben[::-1]))[::-1])
            for p,r in zip(proben,daten):
                a = messen(l,p)
                self.assertEqual(a["ereignisse"]["unter"]["plan"]["mindestens_zwei"],0)
                self.assertAlmostEqual(a["monate"][-1]["euro"],r["alle"]["mittel"])
                b = a["stundenbilanz"]
                self.assertAlmostEqual(b["bedarf"],b["raten"]+b["angerechnet"]+b["verworfen"]+b["rest"])
                self.assertEqual(r["wiederholt"],0.)
                if p.monate == 1:
                    self.assertEqual(b["rest"],0.)

    def test_falsche_konfiguration(self):
        for d in (0,-1,1.5,True):
            with self.assertRaises(ValueError):
                Stufenprobe(monate=d)
        with self.assertRaises(ValueError):
            Stufenprobe(fortschreiben=False)
        with self.assertRaises(ValueError):
            self.laeufe[45000].paar([Probe()])
