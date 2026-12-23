from dataclasses import replace
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from machbarkeit.pruefen import fehlende_daten, pruefen
from machbarkeit.studie import Haushalt, kunstfaelle, probe, verteilung, wirkung


class Machbarkeit(unittest.TestCase):
    def test_quelle_und_tabelle(self):
        pruefen()

    def test_handrechnung_und_kontengleichheit(self):
        self.assertEqual(wirkung(10700, 10000), (200, 0, 200))
        self.assertEqual(wirkung(10700, 5000), (100, 95, 195))
        self.assertEqual(wirkung(10700, 0), (0, 190, 190))
        self.assertEqual(wirkung(0, 10000), (0, 0, 0))
        for q in (0, 5000, 10000):
            z = list(probe(kunstfaelle(), q))
            self.assertEqual(sum(r["rest_gruppe_cent"]+r["gewicht"]*r["mehrerloes_cent"]
                                 for r in z), 0)

    def test_unbekannt_ist_keine_null(self):
        a = kunstfaelle()[0]
        fehlt = replace(a, beguenstigt=None)
        self.assertEqual(dict(verteilung([fehlt], ("typ",)))[(a.typ,)]["fehlt"], 2)
        for daten in [[], [a, a], [fehlt]]:
            with self.assertRaises(ValueError):
                list(probe(daten, 10000))
        for feld, wert in [("dezil", 11), ("gewicht", 0), ("korb", 5),
                           ("beguenstigt", -1), ("beguenstigt", True)]:
            with self.assertRaises(ValueError):
                replace(a, **{feld: wert})
        for q in (-1, 10001, 0.1):
            with self.assertRaises(ValueError):
                wirkung(10000, q)

    def test_gleiche_raender_andere_gemeinsame_verteilung(self):
        a = Haushalt("1", 1, "Single", 1, 10700, 10700)
        b = Haushalt("2", 10, "Paar", 1, 21400, 21400)
        links = [a, b]
        rechts = [replace(a, typ=b.typ), replace(b, typ=a.typ)]
        for feld in ("dezil", "typ", "korb"):
            self.assertEqual(sorted(getattr(h, feld) for h in links),
                             sorted(getattr(h, feld) for h in rechts))
        self.assertNotEqual(dict(verteilung(links, ("dezil", "typ"))),
                            dict(verteilung(rechts, ("dezil", "typ"))))
        gesamt = dict(verteilung(kunstfaelle(), ()))[()]
        self.assertEqual(gesamt["korb"], 32000)
        self.assertEqual(gesamt["groesster_anteil"], Fraction(1, 2))

    def test_m1_ohne_daten_gesperrt(self):
        with TemporaryDirectory() as tmp:
            fehlt = fehlende_daten(Path(tmp).resolve())
            self.assertIn("pilot/test_mobilitaet.py", fehlt)
            self.assertIn("output/forschung/lohnmobilitaet/Ergebnisse.json", fehlt)
