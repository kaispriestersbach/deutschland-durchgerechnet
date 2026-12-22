"""Gegenproben für zeitlich verbundene Branchen- und Regionalmittel."""
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import schocktest as s


def konstant(x):
    return [x]*8, [x]*8


class Schocktest(TestCase):
    def test_persistenz_bei_identischen_innovationen(self):
        vorher = {m: konstant(600) for m in s.FAKTOR}
        struktur = s.UMGEBUNG["gesamt"]
        roh = s.ziehen(Random(31), struktur)
        folge = s.ziehen(Random(31), struktur, vorher, 100)
        for markt in roh:
            for a, b in zip(roh[markt], folge[markt]):
                for x, y in zip(a, b):
                    self.assertAlmostEqual(y, 400+.6*x)
            s.momente(folge[markt])

    def test_mittelwerte_und_achsen(self):
        self.assertEqual(s.momente(([-7, 7]*4, [-14, 14]*4)), (0., 7., 28.))
        for paar in [([1]*7, [1]*8), ([1]*8, [0]*8), konstant(float("nan"))]:
            with self.assertRaises(ValueError):
                s.momente(paar)

    def test_schockort(self):
        werte = {}
        for w in ("krise", "branchenbruch", "regionalbruch"):
            paar = s.beobachtung(konstant(0), s.WELTEN[w])
            self.assertEqual(s.momente(paar)[0], 3500)
            werte[w] = s.intervalle(paar, konstant(0), s.UMGEBUNG["kreuz"], "A")
        self.assertEqual(werte["krise"]["branche"], werte["regionalbruch"]["branche"])
        self.assertLess(werte["regionalbruch"]["kreuz"][0], 0)
        self.assertEqual(werte["regionalbruch"]["kreuz"], werte["branchenbruch"]["kreuz"])
        self.assertEqual(werte["krise"]["kreuz"], (3500., 3500.))

    def test_zeitliche_bereinigung(self):
        werte = s.intervalle(konstant(1000), konstant(600), s.UMGEBUNG["gesamt"], "A")
        self.assertEqual(werte["zeit"], (120., 920.))
        breite = s.Z*.6*sqrt(1200**2+(800**2+1600**2)/8)
        self.assertAlmostEqual(werte["referenz"][0], 600-breite)
        self.assertAlmostEqual(werte["referenz"][1], 600+breite)
        self.assertLess(werte["huelle"][0], 120)
        self.assertGreater(werte["huelle"][1], 1000)

    def test_keine_wahl(self):
        with patch.object(s.v, "AKTEN", {i: s.v.Nachweise() for i in s.FAKTOR}):
            wahl = s.festlegen(3, s.UMGEBUNG["serie"])
        r = s.pruefen(wahl, s.UMGEBUNG["serie"])
        self.assertEqual(r["wahl"], {"keine": 3})
        self.assertEqual(r["zugelassen"], 0)
        self.assertIsNone(r["kontrast_null"]["branche"]["unter_zugelassenen"])

    def test_bilanzen_und_zwillinge(self):
        for struktur in s.UMGEBUNG.values():
            r = s.pruefen(s.festlegen(30, struktur), struktur)
            self.assertNotIn("D", r["wahl"])
            self.assertEqual(sum(r["wahl"].values()), 30)
            for m, regeln in r["wirkung"].items():
                for welten in regeln.values():
                    self.assertEqual(welten["plus"]["richtig"], welten["zwilling"]["falsch"])
                    self.assertEqual(welten["plus"]["falsch"], welten["zwilling"]["richtig"])
                    for bilanz in [*welten.values(), r["kontrast_null"][m]]:
                        self.assertEqual(bilanz["gesperrt"]+r["zugelassen"], 30)
                        self.assertEqual(bilanz["richtig"]+bilanz["falsch"]+bilanz["offen_trotz_wahl"],
                                         r["zugelassen"])

    def test_vorfestlegung_und_wiederholung(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp)
            r = s.laufen(pfad, True)
            self.assertFalse(r["freigabe"])
            self.assertIsNone(r["empirisch"])
            self.assertEqual(s.laufen(pfad, True), json.loads((pfad/"ergebnis.json").read_text()))
            for name in ("plan", "auswahl"):
                datei = pfad/(name+".json")
                original = datei.read_bytes()
                self.assertEqual(sha256(original).hexdigest(), r[name+"_sha256"])
                datei.write_bytes(original+b" ")
                with patch.object(s, "pruefen") as auswertung, self.assertRaises(ValueError):
                    s.laufen(pfad, True)
                auswertung.assert_not_called()
                datei.write_bytes(original)
