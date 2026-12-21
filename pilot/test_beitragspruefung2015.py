"""Selbständige Offline-Tests des historischen Abgleichs der Arbeitnehmerbeiträge."""
from decimal import localcontext
from io import StringIO
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import beitragspruefung as b


class Beitragspruefung(TestCase):
    def test_quellen(self):
        z = b.beispiele()
        self.assertEqual(len(z), 5)
        self.assertEqual(sum(x["abweichungen"] for x in z.values()), 0)
        self.assertEqual(sum(z["lohninfo_januar"]["projekt"]), 9513)
        self.assertEqual(z["muster_2"]["dezimal"][0], 30113+3713)
        with patch.object(b.abgaben, "sozial", return_value=(0, 0, 0, 0)):
            self.assertEqual(b.beispiele()["muster_2"]["abweichungen"], 4)

    def test_zwischenrundungen(self):
        with localcontext() as ctx:
            ctx.prec = 4
            self.assertEqual(b.gegenrechnung(2015, 47400, False, 90)[0], 2305)
            self.assertEqual(b.gegenrechnung(2016, 10001, False, 110), (0, 0, 1773, 0))
            self.assertEqual(b.gegenrechnung(2015, 412500, True, 90)[0], 33826)
            self.assertEqual(b.gegenrechnung(2016, 700000, False, 110)[2:], (57970, 9300))

    def test_bereich(self):
        for arg in ((2014, 10000, True, 90), (2016, 700001, False, 110),
                    (2016, 50000, 0, 90), (2015, 50000, True, -1)):
            with self.assertRaises(ValueError):
                b.gegenrechnung(*arg)
        with self.assertRaises(ValueError):
            b.muster_pdf(Path(__file__))

    def test_kleines_raster(self):
        self.assertEqual(len(b.raster()), 7023)
        header = "datum;regel;eingaben;eigen_cent_oder_bool;gettsim_euro_oder_bool;vergleich_cent_oder_bool;befund\n"
        zeilen = [f"{datum};{zweig};(10001, {kind});"+(
            "1773;17.7235;1772;abweichung\n" if zweig == "RV" else "0;0.0;0;gleich\n")
            for datum in ("2015-12-01", "2016-01-01")
            for kind in (False, True) for zweig in b.ZWEIGE]
        daten = header+"".join(zeilen)
        with patch.object(b, "raster", return_value=[10001]):
            t = b.pruefe_csv(StringIO(daten))["2016-01-01"]["mini"]
            self.assertEqual((t["n"], t["projekt_abweichungen"], t["gettsim_abweichungen"]), (8, 0, 2))
            for schlecht in (daten+zeilen[-1], daten+ "x\n", header+"".join(zeilen[1:]),
                             daten.replace("1773", "1772"), daten.replace("1772", "1773"),
                             daten.replace("abweichung", "gleich")):
                with self.assertRaises(ValueError):
                    b.pruefe_csv(StringIO(schlecht))
