"""Eignung, Auswahl und Widerlegung mit bekannten synthetischen Verläufen."""
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import vergleichsgruppen as v


def konst(x):
    return [x]*8


def fenster():
    return [(konst(0), {"C": konst(100), "A": [500, -500]*4,
                       "B": konst(100), "D": konst(0)}) for _ in range(3)]


class Vergleichsgruppen(TestCase):
    def test_rang_inkl_gleichstand_und_perfect_fit_mit_reform(self):
        a = v.auswahl(v.AKTEN, fenster())
        self.assertEqual(a["sperren"], {"D": ["ohne_eigene_reformwirkung"]})
        self.assertEqual(a["abstand_cent"]["block"], {"A": 500, "B": 100, "C": 100})
        self.assertEqual(a["wahl"], {"block": "B", "mittel": "A"})

    def test_kein_gesicherter_kandidat(self):
        for feld in vars(v.Nachweise()):
            akten = {i: replace(a, **{feld: None}) for i, a in v.AKTEN.items()}
            self.assertEqual(v.auswahl(akten, fenster())["wahl"], {"block": None, "mittel": None})
        with patch.object(v, "AKTEN", {i: v.Nachweise() for i in v.AKTEN}):
            r = v.pruefen(v.festlegen(3))["block"]
            self.assertEqual(r["wahl"], {"keine": 3})
            self.assertEqual(r["zugelassen"]["ruhig"], 0)
            self.assertIsNone(r["ziel"]["eng"]["plus"]["unter_zugelassenen"])

    def test_fenster_vollstaendig_keine_zusatzwerte(self):
        for daten in [fenster()[:2], fenster()*2]:
            with self.assertRaises(ValueError):
                v.auswahl(v.AKTEN, daten)
        for wert in [[float("nan")]*8, konst(5)[:-1]]:
            daten = fenster()
            daten[2][1]["B"] = wert
            with self.assertRaises(ValueError):
                v.auswahl(v.AKTEN, daten)

    def test_placebo_inkl_praezision(self):
        for x in (-2000, 2000):
            self.assertFalse(v.placebo((konst(0), konst(x))))
        self.assertTrue(v.placebo((konst(0), konst(1999))))
        self.assertFalse(v.placebo((konst(0), [2500, -2500]*4)))

    def test_nach_veto_rueckt_niemand_nach(self):
        def probe(rng, d=0, p=0):
            if d:
                return fenster()[0]
            return konst(0), {"A": konst(0), "B": konst(5000), "C": konst(0), "D": konst(0)}

        with patch.object(v, "ziehen", side_effect=probe):
            lauf = v.festlegen(1)[0]
            self.assertEqual(lauf["block"]["markt"], "B")
            self.assertFalse(lauf["block"]["ruhig"])
            self.assertTrue(lauf["mittel"]["ruhig"])

    def test_wirkungsbereich(self):
        paar = konst(4000), konst(0)
        self.assertIsNone(v.bereich(paar, None))
        self.assertIsNone(v.bereich(paar, v.GRENZEN["weit"])["richtung"])
        self.assertEqual(v.bereich(paar, v.GRENZEN["eng"]),
                         dict(unten_cent=2000, oben_cent=9000, richtung="positiv"))

    def test_bilanzen_und_zwillinge(self):
        for m in v.pruefen(v.festlegen(40)).values():
            self.assertEqual(sum(m["wahl"].values()), 40)
            self.assertNotIn("D", m["wahl"])
            for gruppe in m["ziel"].values():
                self.assertEqual(gruppe["plus"]["richtig"], gruppe["zwilling"]["falsch"])
                self.assertEqual(gruppe["plus"]["falsch"], gruppe["zwilling"]["richtig"])
                for r in gruppe.values():
                    self.assertEqual(r["richtig"]+r["falsch"]+r["offen_trotz_wahl"],
                                     m["zugelassen"]["ruhig"])
                    self.assertEqual(r["gesperrt"]+m["zugelassen"]["ruhig"], 40)

    def test_auswahl_vor_ziel_und_unveraenderlich(self):
        with TemporaryDirectory() as t:
            pfad = Path(t)
            erste = v.laufen(pfad, True)
            self.assertFalse(erste["freigabe"])
            self.assertIsNone(erste["empirisch"])
            wahl = pfad/"auswahl.json"
            self.assertEqual(erste["auswahl_sha256"], sha256(wahl.read_bytes()).hexdigest())
            self.assertEqual(json.loads((pfad/"ergebnis.json").read_text()), v.laufen(pfad, True))
            wahl.write_text("[]")
            with patch.object(v, "pruefen") as pruefen:
                with self.assertRaises(ValueError):
                    v.laufen(pfad, True)
                pruefen.assert_not_called()
