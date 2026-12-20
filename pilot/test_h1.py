"""H1 · Prüfrechte, alternative Rechnung und isolierte Wiederholung."""
from fractions import Fraction
import json
import subprocess
import sys
import unittest

from pilot.h1 import pruefen as h
from pilot.h1.gegenprobe import gegenprobe, vergabe, vorzeichen


class Teamprobe(unittest.TestCase):
    def test_blindauftrag(self):
        roh = subprocess.check_output([sys.executable, "-B", str(h.ROOT / "pilot/h1/pruefen.py"),
                                       "--auftrag", "--json"])
        self.assertEqual(h.sha256(roh).hexdigest(), h.AUFTRAG)
        d = json.loads(roh)
        self.assertEqual(d, h.auftrag())
        self.assertTrue(all(v is None for v in d["vorbelegung"].values()))
        self.assertTrue({"probe", "ausgaben", "mehrere_fixpunkte_cent"}.isdisjoint(d))

    def test_fassung(self):
        m, dateien = h.bestand()
        self.assertEqual(len(dateien), 92)
        self.assertIn("pilot/kopplung.py", dateien)
        self.assertEqual(m["quelle"], "a9554f5a793b296fb37b84def651aa363c3e1fc5")
        with self.assertRaises(ValueError):
            h.lese(h.ROOT, "../auftrag.json", h.AUFTRAG)
        with self.assertRaises(ValueError):
            h.lese(h.ROOT, "pilot/h1/auftrag.json", h.MANIFEST)
        for fehler in ({}, dict(dateien, fremd=b""), dict(dateien, **{"pilot/kopplung.py": b""})):
            with self.assertRaises(ValueError):
                h.neu_rechnen(fehler)

    def test_wiederholung(self):
        r = h.bericht(wiederholen=True)
        self.assertTrue(r["vergleich_im_neulauf"])
        self.assertFalse(r["extern_repliziert"])
        self.assertIsNone(r["votum"])

    def test_rundungsfenster(self):
        q = Fraction(4, 5)
        l = q*q*Fraction(7, 10)*Fraction(50, 98)
        e = Fraction(1, 2) + q*(2 + Fraction(7, 10)*(1 + Fraction(25, 98)))
        self.assertEqual(e/(1-l), Fraction(109, 30))
        self.assertLess((1+e)/(1-l) + Fraction(1, 2), 6)
        d = h.bericht()["mehrere_fixpunkte_cent"]
        self.assertEqual([len(d[p]) for p in ("konstant", "bruch")], [21, 5])
        self.assertEqual(d["konstant"]["2025"], [0, 1])
        self.assertEqual(d["konstant"]["2035"], [72115, 72116])

    def test_differenzen_und_niveaus(self):
        probe = gegenprobe(h.auftrag())
        z = probe["pfade"]["bruch"]["2035"]
        self.assertEqual(z["G5"]["engpass"]["wert"]["reallohn_cent_je_stunde"], -57)
        self.assertEqual(z["G6"]["beide"]["basis"]["investition_cent"], 665000)
        self.assertEqual(z["G6"]["beide"]["reform_minus_basis"]["investition_cent"], 0)
        self.assertEqual(z["G5"]["statisch"]["wert"]["schuld_ende_cent"], 1138984)

    def test_vorzeichen(self):
        self.assertEqual(vorzeichen(-1, 0), "Nullübergang")
        self.assertEqual(vorzeichen(0, 0), "gleiches Vorzeichen")
        self.assertEqual(vorzeichen(1, -1), "Wechsel")
        with self.assertRaises(ValueError):
            vorzeichen(None, 1)
        r = h.bericht()
        self.assertEqual(r["gruppenluecke_monate"], {"haupt": 8, "knapp": 56, "zusatz": -16})
        self.assertEqual(r["richtungen"]["G5"]["reallohn_cent_je_stunde"]["Wechsel"], 0)
        self.assertEqual(r["richtungen"]["G5"]["reallohn_cent_je_stunde"]["Nullübergang"], 40)
        with self.assertRaises(ValueError):
            vergabe(list(range(19))+[0], 10, "agenten")

    def test_sperren(self):
        r = h.bericht()
        self.assertEqual(h.pruefe(json.loads(json.dumps(r))), r)
        for feld in ("gewichtung", "bip", "freigabe", "extern_repliziert", "votum"):
            with self.assertRaises(ValueError):
                h.pruefe(dict(r, **{feld: True}))
