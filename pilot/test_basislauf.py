"""Q.2 – technische Tests der regulären Erwerbsverläufe und ihrer Nenner."""
from copy import deepcopy
from dataclasses import replace
import json
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohnmodell import basis as b, basislauf as lauf
from pilot.pruefungen.lohnmodell.kern import Ereignis, Stelle, Zustand


class BasisTest(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = b.kalibrieren()
        cls.s, _ = b.q.ausgang(2015)
        cls.m = b.Basis(2015, cls.s, cls.p)
        cls.a = Stelle("A", 700, 160)
        cls.e = Ereignis(cls.a, .1, .9, .5, .1, .5, .5)

    def test_jahreszeilen(self):
        for name, n in (("form", 8), ("lohn", 3)):
            matrix = self.p[name+"_monat"]
            self.assertEqual(len(matrix), n)
            for row in matrix:
                self.assertEqual(len(row), n)
                self.assertGreaterEqual(min(row), 0)
                self.assertAlmostEqual(sum(row), 1)
            for ziel, ist in zip(self.p[name], b.B.potenz(matrix, 12)):
                for x,y in zip(ziel, ist):
                    self.assertAlmostEqual(x, y, places=8)
        self.assertAlmostEqual(self.p["form"][2][1], 80/492)
        self.assertAlmostEqual(self.p["lohn"][0][0], 59.19/(59.19+17.88+16.37))
        self.assertAlmostEqual(1-(1-self.p["wechsel_monat"])**12, 3772/56483)

    def test_keine_pruefwerte_beim_lernen(self):
        daten = json.loads(b.B.DATEN.read_bytes())
        del daten["bonin"]["vorher"], daten["burauel"]
        plan = deepcopy(b.PLAN)
        del plan["transfer"], plan["zusatz"], plan["wechsel"]["wachstum_pruefung"]
        del plan["form"]["mini_brutto_pruefung"]
        with patch.object(b, "PLAN", plan), patch.object(b.B, "DATEN") as datei:
            datei.read_bytes.return_value = json.dumps(daten).encode()
            self.assertEqual(b.kalibrieren(), self.p)

    def test_zustandseigene_fortschreibung(self):
        z = b.Verlauf(Zustand(self.a), 0)
        job = self.m.monat(z, self.e, 1)
        self.assertEqual(job.job, Zustand(self.a, 2))
        ende = self.m.monat(z, replace(self.e, abgang=.9999), 1)
        self.assertEqual(ende.status, 7)
        self.assertIsNone(ende.job.stelle)
        rueck = self.m.monat(ende, replace(self.e, abgang=.0001), 2)
        self.assertEqual(rueck.status, 0)
        self.assertNotEqual(rueck.job.stelle.betrieb, self.a.betrieb)
        self.assertEqual(rueck.job.dauer, 1)
        self.assertEqual(rueck.job.brutto, rueck.job.stelle.brutto)

    def test_status_ohne_hauptjob_ist_relevant(self):
        e = replace(self.e, abgang=.017)
        a = self.m.monat(b.Verlauf(Zustand(None), 3), e, 1)
        b1 = self.m.monat(b.Verlauf(Zustand(None), 4), e, 1)
        self.assertIsNone(a.job.stelle)
        self.assertIsNotNone(b1.job.stelle)
        with self.assertRaises(ValueError):
            b.Verlauf(Zustand(self.a), 5)

    def test_erste_rueckkehr_und_stichtag(self):
        d = lauf.diagnose(self.p)["erste_rueckkehr_prozent"]
        for i,k in enumerate(b.FORMEN[3:], 3):
            self.assertAlmostEqual(d[1][k], 100*sum(self.p["form_monat"][i][:3]))
            self.assertGreaterEqual(d[12][k], 100*sum(self.p["form"][i][:3]))
            self.assertEqual(sorted(row[k] for row in d.values()), [row[k] for row in d.values()])

    def test_zeitgrenzen_und_konflikt(self):
        z = b.Verlauf(Zustand(Stelle("A", 310, 80)), 2)
        mini = self.m.monat(z, replace(self.e, abgang=.5, plus=.999), 1)
        self.assertEqual(mini.status, 2)
        self.assertLessEqual(mini.job.brutto, 45000)
        self.assertLess(mini.stundenkorrektur, 0)
        teil = self.m.monat(z, replace(self.e, abgang=.012), 1)
        self.assertTrue(teil.formkonflikt)
        self.assertEqual(teil.status, self.m.status(teil.job.stelle))

    def test_transfer_keine_reform_und_keine_voraussicht(self):
        s, _ = b.q.ausgang(2022)
        m = b.Basis(2022, s, self.p)
        self.assertEqual((m.politik.boden,m.politik.grenze), (1045,45000))
        self.assertEqual([m.band(w) for w in (1199,1200,1299,1300)], [0,1,1,2])
        band = b.q.lose(2022, 11, "fall", tuple(s.values()))
        start = next(iter(s.values()))
        lang = list(m.pfad(start,band))
        self.assertEqual(lang[:3], list(m.pfad(start,band[:3])))
        self.assertTrue(all(x.job.stelle.lohn >= 1045 for x in lang if x.job.stelle))

    def test_nenner_und_sensitivitaet(self):
        d = lauf.rechnen(2015, self.p, [11])
        for r in d.values():
            a = r["gesamt"]
            self.assertEqual(sum(row["n"] for row in a["formen"]["zeilen"]), 1584)
            self.assertEqual(a["alle_unten24"]["n"], 720)
            self.assertLess(a["lohn24"]["zeilen"][0]["n"], 720)
            self.assertAlmostEqual(a["alle_unten24"]["unter"] +
                                   a["alle_unten24"]["ab_schwelle"] +
                                   a["alle_unten24"]["ohne"]["ist"], 100)
        self.assertEqual(d["Q.2"]["gesamt"]["lohn12"], d["breit"]["gesamt"]["lohn12"])
        self.assertNotEqual(d["Q.2"]["gesamt"]["euro_unter"], d["breit"]["gesamt"]["euro_unter"])
