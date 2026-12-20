"""G2 · Gegenrechnungen für Kunstbiografien, Haushalt und Finanzierung."""
from itertools import product
import json
from unittest import TestCase

from pilot.g2 import modell as m
from pilot.g2 import pruefen as g2


class Verlaeufe(TestCase):
    def test_persoenliche_zeit_und_ueberschneidung(self):
        for weg, a, b in (("A", 1200, 0), ("B", 0, 1200), ("geteilt", 600, 600)):
            d = m.lauf(weg, "mit_lohn", True, 67, 2046)
            for jahr in ("2026", "2027", "2028"):
                v = d[jahr]
                self.assertEqual(v["kohorten"]["1968"]["pflege_minuten_woche"], a)
                self.assertEqual(v["kohorten"]["1978"]["pflege_minuten_woche"], b)
                self.assertEqual(v["personen"]["A"]["lohn"], 3600000 - 3000*a)
                self.assertEqual(v["personen"]["B"]["lohn"], 3000000 - 2500*b)
                self.assertEqual(v["personen"]["T"]["pflege_minuten_woche"], 0)
            for jahr in ("2025", "2029"):
                self.assertFalse(any(z["pflege_minuten_woche"] for z in d[jahr]["personen"].values()))

    def test_beitragsjahre_sind_keine_erwerbsjahre(self):
        for kredit, beitrag, rente in ((False, 44, 1584000), (True, 47, 1638000)):
            a = m.biografie("A", "A", "mit_lohn", kredit, 67, 2046)
            self.assertEqual(a[2034]["rente"], 0)
            self.assertTrue(a[2035]["rentenzugang"])
            self.assertFalse(a[2036]["rentenzugang"])
            self.assertEqual(a[2035]["erwerbsjahre"], 44)
            self.assertEqual(a[2035]["beitragsjahre"], beitrag)
            self.assertEqual(a[2035]["rente"], rente)
            self.assertEqual(a[2035]["lohn"], 0)
        geteilt = m.biografie("A", "geteilt", "mit_lohn", True, 67, 2046)
        self.assertEqual(geteilt[2035]["beitragsjahre"], 47)
        self.assertEqual(geteilt[2035]["rente"], 1665000)

    def test_querschnitt_unvollstaendig(self):
        for h, rente, quote in (("mit_lohn", 1269000, [0, 2]), ("ohne_lohn", 999000, [1, 2])):
            d = m.lauf("A", h, True, 67, 2046)
            self.assertEqual(d["2025"]["personen"]["D"]["lohn"], 2700000)
            v = d["2045"]
            self.assertEqual(v["personen"]["D"]["rente"], rente)
            self.assertEqual(v["kohorten"]["1968"]["beweglich"]["risiko"], quote)
            self.assertEqual(v["kohorten"]["1968"]["fest"]["risiko"], [1, 2])
            self.assertEqual([v["fest"], v["beweglich"]], [1944000, 1219200])
            self.assertEqual(v["haushalte"]["H1"]["aequivalenz_cent"], 2032000)
            self.assertIsNone(v["kohorten"]["1990"]["fest"]["risiko"])

    def test_sterbejahr_und_zugangsalter(self):
        for tod, zuschuss, reserve in ((2033, 0, 10083000), (2046, 4581000, 0)):
            d = m.lauf("A", "mit_lohn", True, 65, tod)
            self.assertTrue(d["2033"]["personen"]["A"]["rentenzugang"])
            self.assertIn("T", d["2032"]["personen"])
            self.assertEqual("T" in d["2033"]["personen"], tod == 2046)
            self.assertEqual(d["2045"]["bilanz"]["zuschuss"], zuschuss)
            self.assertEqual(d["2045"]["bilanz"]["reserve_ende"], reserve)
            risiko = d["2045"]["kohorten"]["1955"]["fest"]["risiko"]
            self.assertEqual(risiko, None if tod == 2033 else [1, 1])

    def test_buchungen(self):
        d = m.lauf("A", "mit_lohn", True, 67, 2046)["2026"]
        self.assertEqual(d["bilanz"]["konten"], {"betriebe": -18150000, "haushalte": 15978000,
                                                 "staat": -360000, "kasse": 2532000})
        self.assertEqual(d["bilanz"]["reserve_ende"], 5424000)
        with self.assertRaises(ValueError):
            m.bilanz(d["personen"], -1)
        d["personen"]["A"]["einkommen"] += 1
        with self.assertRaises(ValueError):
            m.bilanz(d["personen"], 2892000)

    def test_falsche_finanzierung(self):
        for p, feld in (("T", "rente"), ("A", "pflegebeitrag_staat"), ("B", "ag")):
            personen = m.lauf("A", "mit_lohn", True, 67, 2046)["2026"]["personen"]
            personen[p][feld] += 1
            if feld == "rente":
                personen[p]["einkommen"] += 1
            with self.assertRaises(ValueError):
                m.bilanz(personen, 2892000)

    def test_bedingungen(self):
        richtig = ["A", "mit_lohn", True, 67, 2046]
        for i, wert in enumerate(("niemand", None, 1, 67.0, False)):
            falsch = richtig.copy()
            falsch[i] = wert
            with self.assertRaises(ValueError):
                m.lauf(*falsch)

    def test_alle_varianten(self):
        d = g2.bericht()
        erwartet = set(product(m.WEGE, m.HISTORIEN, (True, False), (65, 67), m.TOD))
        self.assertEqual(len(d["varianten"]), 48)
        self.assertEqual({tuple(v["annahmen"].values()) for v in d["varianten"]}, erwartet)
        self.assertEqual(g2.pruefe(json.loads(json.dumps(d))), d)
        self.assertFalse(d["rahmen"]["aussenpfad"]["kopplung"])
        for feld in ("freigabe", "national", "unabhaengige_abnahme", "gesetzlicher_anspruch"):
            with self.assertRaises(ValueError):
                g2.pruefe(dict(d, **{feld: True}))
        d["varianten"].pop()
        with self.assertRaises(ValueError):
            g2.pruefe(d)
