"""Nachrechnung der veröffentlichten Bestände und scharfe Grenzen ohne Verlaufsdaten."""
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pilot.pruefungen import minijobs as m


class Minijobs(unittest.TestCase):
    def setUp(self):
        self.daten = json.loads((m.HIER / "minijobs.json").read_bytes())

    def test_quartale(self):
        d = m.bericht()
        self.assertFalse(d["freigabe"])
        self.assertIsNone(d["austritt_aus_erwerb"])
        self.assertIsNone(d["effekt_mindestlohn"])
        self.assertEqual(len(self.daten), 12)
        for jahr, werte in d["jahre"].items():
            for s in m.SEKTOREN:
                for k in m.ZAHLEN:
                    delta = sum(werte[q][s]["aenderung"][k] for q in ("Q3","Q4"))
                    self.assertEqual(delta, self.daten[jahr+"-4"][s][k][0]
                                     - self.daten[jahr+"-2"][s][k][0])

    def test_2022(self):
        d = m.bericht()["jahre"]["2022"]
        self.assertEqual(d["Q3"]["gewerbe"]["aenderung"]["personen"], 34346)
        self.assertEqual(d["Q3"]["gewerbe"]["aenderung"]["jobs"], 27899)
        self.assertEqual(d["Q3"]["privat"]["grenzen_personen"]["austritte"], [13291,279800])
        self.assertEqual(d["Q4"]["privat"]["aenderung"]["personen"], 9993)
        self.assertEqual(d["Q4"]["privat"]["aenderung"]["frauen"], 10014)

    def test_mehrfach_belegt(self):
        for spalte in (1,2):
            falsch = deepcopy(self.daten)
            falsch["2022-4"]["privat"]["jobs"][spalte] += 1
            with self.assertRaises(ValueError):
                m.pruefe(falsch)
        del self.daten["2021-3"]
        with self.assertRaises(ValueError):
            m.pruefe(self.daten)

    def test_alle_ueberlappungen(self):
        for a in range(5):
            for b in range(5):
                vorher = set(range(a))
                moeglich = [set(x) for x in combinations(range(a+b), b)]
                for k, mengen in (("eintritte", [x-vorher for x in moeglich]),
                                  ("austritte", [vorher-x for x in moeglich]),
                                  ("an_beiden_stichtagen", [vorher & x for x in moeglich])):
                    werte = list(map(len, mengen))
                    self.assertEqual(m.wechsel(a,b)[k], [min(werte),max(werte)])
        with self.assertRaises(ValueError):
            m.wechsel(-1, 0)

    def test_quellenwechsel(self):
        with TemporaryDirectory() as d:
            (Path(d) / "2019-2.pdf").write_bytes(b"Falscher Stand")
            with self.assertRaises(ValueError):
                m.bericht(Path(d))

    def test_tabelle(self):
        zeile = " 6.552.253 6.495.570 +56.683 0,9% 6.255.319 +296.934 +4,7%"
        text = "\n".join(n+zeile for n in ("Minijobber im gewerblichen Bereich",
                         "Minijobs im gewerblichen Bereich", "davon Männer", "Frauen"))
        self.assertEqual(m.tabelle(text, "gewerbe")["personen"], [6552253,6495570,6255319])
        for falsch in (text.replace("+56.683", "+56.682"), text+"\n"+text, ""):
            with self.assertRaises(ValueError):
                m.tabelle(falsch, "gewerbe")
