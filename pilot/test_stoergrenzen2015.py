"""Gegenproben zu Ereignisgrenzen und synthetischer Empfindlichkeit."""
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import stoergrenzen as g


class Grenzen(TestCase):
    def test_vier_gruppen(self):
        for p in (g.BEISPIEL, (5000,)*4, (0, 10000, 0, 10000), (1, 0, 1, 1)):
            for gemeinsam in (True, False):
                ecken = [(x,)*4 for x in (-37, 37)] if gemeinsam else product((-37, 37), repeat=4)
                extrem = max(abs(a*p[0]-b*p[1]-c*p[2]+d*p[3]) for a, b, c, d in ecken)
                r = g.radius(p, 37, gemeinsam)
                self.assertTrue((r-1)*10000 < extrem <= r*10000)
        self.assertEqual(g.radius(g.BEISPIEL, g.BETRAG, True), 1000)
        self.assertEqual(g.radius(g.BEISPIEL, g.BETRAG, False), 6000)

    def test_unbelegt_ist_keine_null(self):
        self.assertIsNone(g.radius(g.BEISPIEL, None, True))
        for p, c, f in [((0,)*3, 10, True), ((10001,)*4, 10, False), ((False,)*4, 10, True),
                        (g.BEISPIEL, -1, True), (g.BEISPIEL, True, True), (g.BEISPIEL, 10, 1)]:
            with self.assertRaises(ValueError):
                g.radius(p, c, f)

    def test_referenz_und_monotonie(self):
        s = g.s
        protokoll = s.festlegen(40, s.UMGEBUNG["gesamt"])
        ref = s.pruefen(protokoll, s.UMGEBUNG["gesamt"])["wirkung"]
        for m, reihen in g.rechnen(protokoll).items():
            for w in g.WELTEN:
                self.assertEqual(reihen[0]["welten"][w], ref[m]["eng"][w])
                self.assertEqual(reihen[-1]["welten"][w], ref[m]["weit"][w])
                offen = [r["welten"][w]["offen_trotz_wahl"] for r in reihen]
                self.assertEqual(offen, sorted(offen))
            for r in reihen:
                welt = r["welten"]
                self.assertEqual(welt["plus"]["richtig"], welt["zwilling"]["falsch"])

    def test_veto_bleibt_veto(self):
        for reihen in g.rechnen([(None, False, None)]).values():
            for r in reihen:
                for w in r["welten"].values():
                    self.assertEqual(w["gesperrt"], 1)
                    self.assertIsNone(w["unter_zugelassenen"])

    def test_register_und_auswahl_gebunden(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp)
            d = g.laufen(pfad, True)
            self.assertEqual(d["register"], g.ereignisse.audit())
            self.assertIsNone(d["historischer_radius_cent"])
            self.assertFalse(d["freigabe"])
            self.assertEqual(d, g.laufen(pfad, True))
            (pfad/"auswahl.json").write_text("[]")
            with patch.object(g, "rechnen") as auswertung, self.assertRaises(ValueError):
                g.laufen(pfad, True)
            auswertung.assert_not_called()
