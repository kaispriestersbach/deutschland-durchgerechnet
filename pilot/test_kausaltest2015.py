"""Trendgrenzen und zusätzliche Vergleiche unter vollständig gesetzten Kunstbedingungen."""
from hashlib import sha256
import json
from math import pi, sqrt
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import kausaltest as k


def konstant(a, b):
    return [a]*8, [b]*8


class Kausaltest(TestCase):
    def test_t_quantile_zweite_rechnung(self):
        self.assertAlmostEqual(k.kritisch(1), k.T[7], places=12)
        # Trapezintegration der Dichte auf der Originalskala, unabhängig vom Winkel.
        n = 20000
        dx = k.T_SIM/n
        def dicht(x):
            return 16/(5*pi*sqrt(7))*(1+x*x/7)**-4
        innen = sum(dicht(dx*i) for i in range(1, n))
        self.assertAlmostEqual(dx*(dicht(0)+2*innen+dicht(k.T_SIM)), 1-.025/4, places=9)

    def test_paarung_vor_standardfehler(self):
        roh, korr = k.messen((list(range(8)), list(range(-3, 5))))
        self.assertEqual(roh.mittel, 3.5)
        self.assertAlmostEqual(roh.fehler, sqrt(.75))
        self.assertEqual(korr, k.Messung(3, 0))

    def test_kalibrierung_nutzt_ausschliesslich_vorwerte_und_unsicherheit(self):
        vor = [konstant(500,400), konstant(-800,-700), konstant(600,500)]
        kal = k.kalibrieren(vor)
        self.assertEqual(kal, (800,100))
        k.auswerten(konstant(200000,0), kal)
        self.assertEqual(kal, k.kalibrieren(vor))
        vor[1][0][0] -= 100
        neu = k.kalibrieren(vor)
        self.assertGreater(neu[0], 812.5)
        self.assertGreater(neu[1], 112.5)

    def test_auswertung_von_hand(self):
        r = k.auswerten(konstant(4000, 1000), (800, 100))
        erwartet = {"naiv": (4000,4000), "weit": (-4000,15000),
                    "relativ_1": (3200,7800), "relativ_2": (2400,8600),
                    "parallel_1": (2900,6100), "parallel_2": (2800,6200),
                    "parallel_ohne_spill": (2900,3100)}
        for methode, zahlen in erwartet.items():
            self.assertEqual((r[methode]["unten_cent"], r[methode]["oben_cent"]), zahlen)
        rand = k.auswerten(konstant(800, 0), (800, 100))
        self.assertIsNone(rand["relativ_1"]["richtung"])

    def test_placebo_und_uebertragung(self):
        fall = konstant(-3500,0)
        placebo = k.auswerten(fall, (1000, 700), placebo=True)
        ziel = k.auswerten(fall, (1000, 700))
        self.assertEqual(placebo["parallel_1"]["richtung"], "negativ")
        self.assertIsNone(ziel["parallel_1"]["richtung"])
        self.assertEqual(ziel["parallel_ohne_spill"], placebo["parallel_1"])

    def test_beobachtungen_gleich_urteil_kann_nicht_beide_treffen(self):
        noise = k.rauschen(k.Random(11))
        paar = k.beobachtung(noise, *k.ZIELE["plus"])
        self.assertEqual(paar, k.beobachtung(noise, *k.ZIELE["zwilling"]))
        d = k.simulieren(40)["ziele"]
        for m, plus in d["plus"].items():
            gegenteil = d["zwilling"][m]
            self.assertEqual(plus["richtig"], gegenteil["falsch"])
            self.assertEqual(plus["offen"], gegenteil["offen"])
            self.assertEqual(plus["falsch"], gegenteil["richtig"])

    def test_bei_null_ist_jede_entscheidung_falsch(self):
        b = k.Bilanz()
        for wert in (0,-1,1):
            b.addieren(k.auswerten(konstant(wert,0), (0,0))["naiv"], 0)
        r = b.bericht()
        self.assertEqual(r["richtig"]["anzahl"], 0)
        self.assertEqual(r["falsch"]["anzahl"], 2)
        self.assertEqual(r["offen"]["anzahl"], 1)
        self.assertEqual(r["fehler_unter_entscheidungen"], 1)
        b = k.Bilanz()
        b.addieren(k.auswerten(konstant(500,0), (0,0))["weit"], 0)
        self.assertIsNone(b.bericht()["fehler_unter_entscheidungen"])

    def test_luecken_und_ungueltige_eingaben(self):
        with self.assertRaises(ValueError):
            k.kalibrieren([konstant(0,0)]*2)
        for wert in (None, float("nan"), True, "0"):
            with self.assertRaises(ValueError):
                k.messen(konstant(1, wert))
        with self.assertRaises(ValueError):
            k.messen(([0]*7, [0]*8))
        with self.assertRaises(ValueError):
            k.auswerten(konstant(0,0), (1,-1))
        with self.assertRaises(ValueError):
            k.simulieren(0)

    def test_plan_pruefsumme_und_wiederholung(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp)
            d = k.laufen(pfad, kurz=True)
            self.assertEqual(d, k.laufen(pfad, kurz=True))
            plan = (pfad/"plan.json").read_bytes()
            self.assertEqual(d["plan_sha256"], sha256(plan).hexdigest())
            self.assertEqual(json.loads(plan)["n"], 20)
            self.assertFalse(d["freigabe"])
            self.assertIsNone(d["empirisch"])
            self.assertEqual(len(d["ziele"]), 9)
            self.assertEqual(len(d["placebos"]), 2)
            with self.assertRaises(ValueError):
                k.laufen(pfad)
