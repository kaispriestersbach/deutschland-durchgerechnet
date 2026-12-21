"""Reform 2016, centgenaue Prüfung der Einkommensgrenzen für den Rücktest 2015."""
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import wohngeldgrenzen as w


class Wohngeldgrenzen(TestCase):
    def test_sprung(self):
        self.assertEqual(w.grenze(1, 1), 85626)
        self.assertEqual(w.grenze(1, 1, 1000), 85534)
        self.assertEqual([w.basis(1, 312, y) for y in (85500, 85600, 85626, 85627)], [10, 10, 10, 9])

    def test_alle_uebergaenge(self):
        z = w.pruefen()
        self.assertFalse(z["freigabe"])
        self.assertIsNone(z["gettsim_basis"])
        self.assertEqual(z["projekt"], dict(n=10818, abweichungen=0, beispiele=[]))
        self.assertEqual(len(z["grenzen"]), 18)
        mit, ohne = set(), set()
        for x in z["grenzen"]:
            s, n, y = x["stufe"], x["personen"], x["einkommensgrenze_cent"]
            self.assertEqual(x["basis_tabelle_euro"], 10)
            self.assertEqual(x["basis_folge_euro"], 9+x["differenz_euro"])
            self.assertEqual(w.transfers.wohngeld(2016, n, s, 100000, y), 1000)
            self.assertEqual(w.transfers.wohngeld(2016, n, s, 100000, y+1), 0)
            if x["differenz_euro"]:
                mit.add((s, n))
            if x["ohne_rundung_cent"]//100 != x["tabelle_euro"]:
                ohne.add((s, n))
        self.assertEqual(mit, {(1, 1), (1, 2), (2, 2), (3, 3), (5, 1), (5, 2), (6, 3)})
        self.assertEqual(len(ohne), 7)
        self.assertFalse(mit & ohne)

    def test_fehlende_werte(self):
        for args in [(0, 1), (1, 7), (1, 0), (1, 1, 999), (True, 1)]:
            with self.assertRaises(ValueError):
                w.grenze(*args)
        for wert in ([], [float("nan")]*10818, [9.5]*10818):
            with self.assertRaises(ValueError):
                w.pruefen(lambda *args: {"WG": wert})

    def test_fehler_werden_gezaehlt(self):
        with patch.object(w.transfers, "wohngeld", return_value=0):
            z = w.pruefen(lambda datum, regeln, daten: {"WG": [0]*len(daten)})
        self.assertEqual(z["gettsim_basis"]["abweichungen"], 10818)
        self.assertEqual(z["projekt"]["abweichungen"], 18*301)
