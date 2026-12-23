"""Q.3 – mechanische Prüfungen der Lohnvorgeschichte und der Nenner."""
from dataclasses import replace
import json
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohnmodell import persistenz as p, persistenzlauf as lauf
from pilot.pruefungen.lohnmodell.kern import Ereignis, Stelle

b = p.b


class PersistenzTest(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.param = p.kalibrieren()
        cls.s, _ = b.q.ausgang(2015)
        cls.m = p.Persistenz(2015, cls.s, cls.param)
        cls.a = Stelle("A", 700, 160)
        cls.e = Ereignis(cls.a, .1, .9, .5, .99, .5, .5)

    def test_jahresziele_bei_festem_profil(self):
        zwei = json.loads(b.B.DATEN.read_bytes())["bonin"]["vorher"]
        for i, profil in enumerate(self.param["profile"]):
            matrix = profil["monat"]
            for row in matrix:
                self.assertAlmostEqual(sum(row), 1)
                self.assertGreaterEqual(min(row), 0)
            for x,y in zip(self.param["lohn"][i], b.B.potenz(matrix, 12)[i]):
                self.assertAlmostEqual(x, y)
            self.assertAlmostEqual(b.anteile(zwei[i+1][1:])[i], b.B.potenz(matrix, 24)[i][i])

    def test_lernen_ohne_externe_vergleichswerte(self):
        with patch.object(p, "PLAN", {}):
            self.assertEqual(p.kalibrieren(), self.param)

    def test_ungueltige_parameter(self):
        for wert in (.95, .1):
            with self.assertRaises(ValueError):
                p.profil(0, [.6,.2,.2], wert)
        with self.assertRaises(ValueError):
            p.Persistenz(2015, self.s, self.param, 1.01)

    def test_eintritt_und_wechseldatum(self):
        g = self.m.start(self.a)
        z = self.m.schritt(g, self.e, 1)
        self.assertEqual((z.anfang, z.eintritt), (0,0))
        self.assertEqual(self.m.band(z.zustand.job.stelle.lohn), 2)
        wechsel = self.m.schritt(g, replace(self.e, kontakt=0), 1)
        self.assertEqual((wechsel.anfang, wechsel.eintritt), (0,2))
        self.assertEqual(wechsel.zustand.job.stelle.lohn, z.zustand.job.stelle.lohn)
        # Derselbe aktuelle Lohn und dasselbe Los bei anderer Eintrittsklasse.
        los = replace(self.e, plus=.05)
        a = self.m.schritt(z, los, 2)
        c = self.m.schritt(wechsel, los, 2)
        self.assertNotEqual(a.zustand.job.stelle.lohn, c.zustand.job.stelle.lohn)

    def test_eintritt_nach_unterbrechung(self):
        weg = self.m.schritt(self.m.start(self.a), replace(self.e, abgang=.9999), 1)
        self.assertEqual((weg.anfang, weg.eintritt, weg.zustand.job.brutto), (0,None,0))
        neu = self.m.schritt(weg, replace(self.e, abgang=0), 2)
        self.assertEqual((neu.anfang, neu.eintritt), (0,2))
        self.assertEqual(neu.zustand.job.dauer, 1)

    def test_termin_und_zeitfolge(self):
        m = p.Persistenz(2015, self.s, self.param, jahrestermin=True)
        ereignisse = [self.e]*60
        weg = list(m.pfad(self.a, ereignisse))
        self.assertEqual(list(m.pfad(self.a, ereignisse[:12])), weg[:12])
        self.assertEqual([x.job.stelle.lohn for x in weg[:6]], [700]*6)
        self.assertEqual(m.band(weg[6].job.stelle.lohn), 2)
        self.assertTrue(all(x.job.stelle.lohn == weg[6].job.stelle.lohn for x in weg[7:18]))

    def test_messung_nur_am_ende(self):
        self.assertAlmostEqual(p.messlohn(self.a, .05), 700/1.05)
        self.assertEqual(self.a.brutto, 112000)
        with self.assertRaises(ValueError):
            p.messlohn(self.a, -1)

    def test_doppelstart_braucht_beide_vollzeitjahre(self):
        r = lauf.sammler()
        weg = list(self.m.pfad(self.a, [replace(self.e,plus=.1)]*60))
        grenze = p.PLAN["fuenf"]["hauptgrenze_cent"]
        lauf.erfasse(r, self.m, self.a, weg)
        self.assertEqual(r["fuenf_lohn",grenze], [100])
        weg[11] = self.m.start(Stelle("T",700,100)).zustand
        lauf.erfasse(r, self.m, self.a, weg)
        self.assertEqual(r["fuenf_job",grenze], [100])
        self.assertEqual(len(r["drei_job"]), 2)

    def test_nenner_und_kompatibilitaet(self):
        d = lauf.rechnen([11])["laeufe"]
        alt = lauf.alt.rechnen(2015, self.param, [11])["Q.2"]["gesamt"]
        self.assertEqual(d["Q.2"]["gesamt"]["basis"], alt)
        for k,r in d.items():
            z = r["gesamt"]
            self.assertEqual(z["jahre"][60]["n"], 720)
            self.assertEqual(z["drei"]["job"]["n"], 1103)
            self.assertLessEqual(z["drei"]["niedrig"]["n"], z["drei"]["job"]["n"])
            for gruppe in z["fuenf"].values():
                self.assertLessEqual(gruppe["niedrig"]["n"], gruppe["vollzeit"]["n"])
        self.assertEqual(d["jahrestermin"]["gesamt"]["mehrfach_stabil"]["prozent"], 0)
