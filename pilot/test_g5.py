"""Handrechnungen, Bilanzidentitäten und Sperren für G5."""
from fractions import Fraction
import json
from unittest import TestCase
from unittest.mock import patch

from pilot.g1.pruefen import aussenpfad
from pilot.g5 import modell as m
from pilot.g5.pruefen import bericht, pruefe


class Makroprobe(TestCase):
    def setUp(self):
        self.p = aussenpfad("W2", "konstant")
        self.f = m.lauf(self.p, self.p, "festpreis")

    def test_handrechnung_und_geschlossene_loesung(self):
        x = self.f["2026"]["reform"]
        self.assertEqual((x["erstkonsum_cent"], x["erstimporte_cent"]), (60000, 12000))
        self.assertEqual((x["zusatzimporte_cent"], x["steuer_rueckfluss_cent"]), (14423, 5769))
        self.assertEqual((x["kredit_cent"], x["schuld_ende_cent"]), (94231, 94231))
        self.assertEqual(self.f["2027"]["reform"]["zins_cent"], 1885)
        self.assertEqual(x["konten"], {"haushalte": 578077, "betriebe": 1478846,
                                       "staat": 0, "sozialkasse": 172885, "ausland": -2229808})
        # Kontinuierliche Lösung ohne die einzelnen Cent-Rundungen.
        for struktur, q in (("niedrig", 40), ("festpreis", 60), ("hoch", 80)):
            loesung = Fraction(q * 1000, 1 - Fraction(q * 28, 10000))
            d = m.lauf(self.p, self.p, struktur)["2026"]["differenz"]
            self.assertLessEqual(abs(loesung - d["konsum_cent"]), 1)

    def test_engpass(self):
        x = m.lauf(self.p, self.p, "engpass")["2026"]
        self.assertEqual(x["differenz"]["stunden"], 5)
        self.assertEqual(x["differenz"]["konsum_cent"], 64200)
        self.assertEqual(x["reform"]["menge_zusatz_cent_2025"], 20000)
        self.assertEqual(x["reform"]["preisindex_bp"], 10306)
        self.assertEqual(x["differenz"]["reallohn_cent_je_stunde"], -59)

    def test_finanzierungsweg_und_bruch(self):
        bruch = aussenpfad("W2", "bruch")
        a = m.lauf(self.p, self.p, "statisch")
        b = m.lauf(bruch, bruch, "statisch")
        self.assertEqual(a["2029"], b["2029"])
        self.assertEqual(a["2030"]["reform"]["zins_cent"], 8243)
        self.assertEqual(b["2030"]["reform"]["zins_cent"], 12365)
        self.assertEqual(b["2030"]["basis"]["investition_cent"], 156750)
        self.assertEqual(b["2045"]["reform"]["schuld_ende_cent"], 2677088)
        self.assertEqual(a["2045"]["reform"]["schuld_ende_cent"], 2429737)
        self.assertEqual(a["2045"]["differenz"]["konsum_cent"], 0)

    def test_bilanzen(self):
        for pfad in bericht()["pfade"].values():
            for folge in pfad["varianten"].values():
                self.assertEqual(len(folge), 21)
                self.assertEqual(folge["2025"]["basis"], folge["2025"]["reform"])
                for arm in ("basis", "reform"):
                    vorher = dict.fromkeys(m.KONTEN, 0)
                    for z in folge.values():
                        d = z[arm]
                        self.assertEqual(d["schuld_anfang_cent"], -vorher["staat"])
                        ende = d["geldvermoegen_ende_cent"]
                        self.assertEqual(sum(ende.values()), 0)
                        self.assertEqual(sum(d["konten"].values()), 0)
                        self.assertEqual(ende["staat"], -d["schuld_ende_cent"])
                        self.assertEqual(ende["haushalte"] - vorher["haushalte"],
                                         d["einkommen_cent"] - d["konsum_cent"])
                        self.assertEqual(ende["ausland"] - vorher["ausland"],
                                         d["importe_cent"] + d["zins_cent"] - d["export_cent"])
                        self.assertLessEqual(abs(d["residuum_cent"]), 1)
                        self.assertLessEqual(d["iterationen"], 20)
                        vorher = ende

    def test_doppelte_nachfrage_und_einheiten(self):
        posten = list(self.f["2026"]["reform"]["zahlungen_cent"].items())
        for test in (posten[:-1], posten + [("konsum_inland", 60000)],
                     posten + [("G6", 12000)], posten[:-1] + [("kredit", True)],
                     posten[:-1] + [("kredit", 94230)]):
            with self.assertRaises(ValueError):
                m.buche(test)
        for wert in (None, True, 1.0, -1):
            with self.assertRaises(ValueError):
                m.runde(wert, 2)
        self.assertEqual(m.runde(5, 2), 3)

    def test_abbruch_ohne_teilergebnis(self):
        self.assertEqual(m.fixpunkt(lambda x: 1), (1, 1, 0))
        for funktion in (lambda x: 1 - x, lambda x: 2 - x, lambda x: x + 2, lambda x: None,
                         lambda x: 1 if x == 0 else 5):
            with self.assertRaises(ValueError):
                m.fixpunkt(funktion)
        with patch.object(m, "GRENZE", 1), self.assertRaises(ValueError):
            m.lauf(self.p, self.p, "festpreis")
        self.assertEqual(m.lauf(self.p, self.p, "statisch")["2026"]["reform"]["iterationen"], 0)

    def test_kopplung_und_aussenannahmen(self):
        for v in ("G4", "G6", "G7"):
            with self.assertRaises(ValueError):
                m.lauf(self.p, self.p, "festpreis", zusaetze=(v,))
        for p in (aussenpfad("W1", "konstant"), aussenpfad("W2", "bruch")):
            with self.assertRaises(ValueError):
                m.lauf(self.p, p, "festpreis")
        with self.assertRaises(ValueError):
            m.lauf(self.p, self.p, "unbekannt")

    def test_keine_freigabe(self):
        d = bericht()
        self.assertEqual(pruefe(json.loads(json.dumps(d))), d)
        self.assertEqual(set(d["module"]), {f"G{i}" for i in range(1, 8)})
        self.assertIsNone(d["bip"])
        for feld in ("freigabe", "kopplung", "bip", "votum"):
            with self.assertRaises(ValueError):
                pruefe(dict(d, **{feld: True}))
        d["module"]["G7"]["freigabe"] = True
        with self.assertRaises(ValueError):
            pruefe(d)
