"""Gegenproben zur rückblickenden Übertragung der Gruppenregel B."""
from dataclasses import replace
from math import exp
import unittest
from unittest.mock import patch

from pilot.pruefungen.lohn2022 import transfer as t


class Transfer(unittest.TestCase):
    def setUp(self):
        self.plan, self.d, self.paar = t.eingaben()
        self.h = t.m.Job("H", "A", "kurz", 750, 36)

    def test_eingefroren(self):
        self.assertEqual(self.paar, ((4.57/100, -2.54/100), (15.51/100, -13.47/100)))
        self.assertEqual(t.MONATE[2], t.m.T)
        self.assertEqual(t.MONATE[14], t.m.ZIEL)
        with patch.object(t, "PLAN", "0"*64), self.assertRaises(ValueError):
            t.eingaben()

    def test_baender(self):
        for skala in ("band", "proportional"):
            self.assertTrue(all(1045 <= t.cent(w, skala) < 1200 for w in range(300, 850)))
            self.assertEqual(t.cent(850, skala), 1200)
        self.assertTrue(all(1200 <= t.cent(w, "band") < 1300 for w in range(850, 1000)))
        self.assertEqual(t.cent(1000, "band"), 1300)
        self.assertEqual(t.cent(1045, "proportional"), 1475)

    def test_minijob_am_start(self):
        p = t.m.Person("A", 0, "A", ((replace(self.h, zeit=55),),)*12)
        j = t.basis([p], "band")[0].vor[-1][0]
        self.assertLessEqual(j.zeit*t.cent(j.satz, "band"), 45000)
        self.assertGreater((j.zeit+1)*t.cent(j.satz, "band"), 45000)
        self.assertEqual(p.vor[-1][0].zeit, 55)

    def test_ausgangsform_und_betrieb(self):
        neu = replace(self.h, form="voll", satz=1500, zeit=160)
        w, y, h, boden, mini, tief = t.vergleich(self.h, (neu,), self.paar, "band")
        self.assertAlmostEqual(y, 2.04)
        self.assertAlmostEqual(w+h, y)
        self.assertEqual((boden, mini, tief), (0., 1, 0))
        self.assertIsNone(t.vergleich(self.h, (replace(neu, betrieb="B"),), self.paar, "band"))
        self.assertIsNone(t.vergleich(self.h, (), self.paar, "band"))
        self.assertEqual(t.vergleich(replace(self.h, satz=850), (self.h,), self.paar, "band")[:3],
                         (0., 0., 0.))

    def test_alle_jobs_bei_t12(self):
        self.assertEqual(t.person(self.h, (), self.paar, "band"), (0., 0., 1, 0.))
        jobs = (replace(self.h, betrieb="B"), replace(self.h, id="N", zeit=12))
        euro, zeit, aus, brutto = t.person(self.h, jobs, self.paar, "band")
        self.assertAlmostEqual(euro, t.cent(750, "band")*36*(exp(.0204)-1)/100)
        self.assertAlmostEqual(zeit, 36*(exp(-.1347)-1))
        self.assertEqual(aus, 0)
        self.assertAlmostEqual(brutto, t.cent(750, "band")*48/100)

    def test_kein_fit_und_keine_pruefwerte_im_modelllauf(self):
        # Kleiner Ausschnitt, beide Lohnklassen und beide Formen besetzen.
        ps = [t.m.Person(str(i), 0, "A", ((replace(self.h, satz=w, form=f),),)*12)
              for i, (w, f) in enumerate([(750, "kurz"), (800, "voll"),
                                           (860, "kurz"), (870, "voll")]*4)]
        with patch.object(t.r, "anpassen", side_effect=AssertionError), \
             patch.object(t, "studie", side_effect=AssertionError), \
             patch.object(t, "bandprobe", side_effect=AssertionError), \
             patch.object(t.b, "aufbau", return_value=ps):
            sim = t.simulation()
        self.assertFalse(sim["freigabe"])
        self.assertIsNone(sim["empirisch_t12"])
        for x in sim["modelle"].values():
            w, y, h, v = x["regeln"]["B"]
            self.assertAlmostEqual(y, w+h)
            self.assertAlmostEqual(y, 2.03+.01*x["mini"])
            self.assertEqual(v, 0.)
            self.assertEqual(len(x["laeufe"]), 16)
        fehler = t.pruefen(sim)["abweichung"]["band_bonin"]["B"]
        self.assertAlmostEqual(fehler["mae_je_ziel"][1], 4.45-sim["modelle"]["band_bonin"]["regeln"]["B"][1])

    def test_studie(self):
        self.assertEqual(t.studie()["oktober"], [5.65, 4.54, -1.11, -1.33])
        self.assertEqual(t.studie()["november"], [5.21, 4.13, -1.08, .36])
        self.assertEqual(t.studie()["dezember"], [5.49, 4.68, -.81, -.87])
        for _, monat, zeit, _ in t.studie().values():
            self.assertTrue(all(100*(w+h) < monat and 100*h < zeit for w, h in self.paar))

    def test_destatis(self):
        b = t.bandprobe(self.paar)
        self.assertAlmostEqual(b["jobs"]["Minijob"]["stunden_B"], 340*12/10.45*exp(-.1347))
        self.assertEqual(round(b["mae"]["konstant"], 2), 12.15)
        self.assertEqual(round(b["mae"]["stunden_B"], 2), 36.53)
