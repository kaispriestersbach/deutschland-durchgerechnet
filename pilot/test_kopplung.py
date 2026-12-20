"""G5 bis G7 behalten eigene Gegenwelten, Zeiteinheiten und Freigabegrenzen."""
from copy import deepcopy
from unittest import TestCase

from pilot import kopplung as k


class Kopplung(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.a, cls.g = (f.bericht() for f in (k.g5, k.g6, k.g7))
        cls.d = k.abgleich(cls.m, cls.a, cls.g)

    def test_reformbeginn(self):
        for p in self.d["paare"].values():
            jahre = p["jahre"]
            self.assertEqual(len(jahre), 21)
            self.assertEqual(jahre["2025"]["abgleich"]["transfer_cent"], 0)
            for j in range(2026, 2046):
                probe = jahre[str(j)]["abgleich"]
                self.assertEqual(probe["transfer_cent"], 100000)
                self.assertEqual(probe["importe_erste_runde_cent"], 12000)
            self.assertEqual(jahre["2026"]["abgleich"]["zinsen_ohne_rueckfluss_cent"], 0)
            self.assertEqual(jahre["2027"]["abgleich"]["zinsen_ohne_rueckfluss_cent"], 2000)

    def test_schock_und_gegenwelt(self):
        a,b = (self.d["paare"][p]["jahre"] for p in ("konstant", "bruch"))
        self.assertEqual(a["2029"], b["2029"])
        self.assertNotEqual(a["2030"], b["2030"])
        self.assertEqual(a["2030"]["abgleich"]["transfer_cent"],
                         b["2030"]["abgleich"]["transfer_cent"])
        self.assertIsNone(self.d["bip"])
        self.assertIsNone(self.d["gesamtwirkung"])
        self.assertFalse(self.d["kopplung"])

    def test_zwei_orte(self):
        m = self.d["G7_monatsstaende"]
        self.assertEqual(len(m), 13)
        self.assertEqual(m["2026-07"]["agenten"]["wert"]["entlastung_minuten"], 2400)
        self.assertEqual(m["2026-07"]["warteschlange"]["wert"]["luecke_minuten"], 120)
        self.assertNotIn("2030-01", m)

    def test_falsche_annahmen_und_doppelte_buchung(self):
        for schluessel in ("aussenpfad", "g4", "strukturen"):
            a = deepcopy(self.a)
            feld = a["paare"]["bruch"]["jahre"]["2030"][schluessel]
            if schluessel == "aussenpfad":
                feld["energiepreis_index"] = 100
            elif schluessel == "g4":
                feld["erneut_gebucht_cent"] = 19000
            else:
                feld["einfach"]["reform"]["zusatzimporte_cent"] *= 2
            with self.assertRaises(ValueError):
                k.abgleich(self.m, a, self.g)

    def test_keine_stille_freigabe(self):
        with self.assertRaises(ValueError):
            k.abgleich({**self.m, "freigabe": True}, self.a, self.g)
        with self.assertRaises(ValueError):
            k.pruefe({**self.d, "bip": 0})

    def test_keine_vorgezogene_wirkung(self):
        with self.assertRaises(ValueError):
            k.abgleich(self.m, self.a, {**self.g, "monate": self.g["monate"][1:]})
        pfade = {p: k.g1.aussenpfad("W2",p) for p in ("konstant", "bruch")}
        pfade["bruch"]["jahre"]["2026"]["energiepreis_index"] = 120
        with self.assertRaises(ValueError):
            k.kapazitaet(self.g["monate"], pfade)
