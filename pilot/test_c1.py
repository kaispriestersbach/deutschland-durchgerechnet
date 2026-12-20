"""C1 · Gegenbuchungen, Sperren, Finanzierung und Kalender für künstliche Haushalte."""
import unittest
from copy import deepcopy

from pilot.b4.faelle import haushalte
from pilot.c1.pruefen import bericht, pruefe
from pilot.c1.rechnung import (auftrag, bilanz, buchen, einzelpunkt, jahressumme,
                               paar, profil, regelpunkte)


class Konten(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = bericht()
        cls.h = {p["id"]: p for p in cls.daten["haushalte"]}
        cls.arme = cls.daten["paare"]["H04"]

    def test_alle_haushalte(self):
        self.assertEqual(len(self.h), 24)
        self.assertEqual(sum(len(h["b2"]) for h in self.h.values()), 58)
        self.assertEqual([k for k, h in self.h.items() if not h["b2"]], ["H01", "H02", "H22", "H23"])
        for h in self.h.values():
            self.assertIsNone(h["netto_cent"])
            self.assertIsNone(h["budget_nach_kosten_cent"])
        self.assertIsNone(self.h["H20"]["brutto_cent"])
        self.assertIsNone(self.h["H22"]["kosten_summe_cent"])
        self.assertEqual(self.h["H21"]["brutto_cent"], 0)

    def test_zeitstand(self):
        self.assertEqual(self.h["H24"]["wissensgrenze"], "2024-07-01")
        self.assertEqual({r["regel"]: r["wert"] for r in self.h["H24"]["b2"]},
                         {"Mini": True, "KG": 50000})
        h = haushalte()[3]
        h["wissensgrenze"] = "2025-02-23"
        with self.assertRaises(ValueError):
            profil(h, regelpunkte())
        with self.assertRaises(ValueError):
            einzelpunkt(self.h["H01"], {"regel": "RV", "eingabe": "1350"}, regelpunkte())

    def test_nahe_ist_keine_entsprechung(self):
        with self.assertRaises(ValueError):
            einzelpunkt(self.h["H04"], {"regel": "KV", "eingabe": "3200.01"}, regelpunkte())
        h = haushalte()[3]
        h["sv"]["sachsen"] = True
        with self.assertRaises(ValueError):
            profil(h, regelpunkte())

    def test_gruppensperre(self):
        gesperrt = [(k, r["regel"], r["wert"]) for k, h in self.h.items()
                    for r in h["b2"] if r["gesperrt"]]
        self.assertEqual(gesperrt, [(f"H{i:02}", "RV", None) for i in range(8, 13)])
        with self.assertRaises(ValueError):
            auftrag(self.h["H08"], "basis", 1)

    def test_basisformel_kein_geldfluss(self):
        for key, antrag, wert in [("H17", True, 36300), ("H18", False, 31400)]:
            p = self.h[key]
            self.assertIs(p["wg_beantragt"], antrag)
            self.assertEqual(next(r["wert"] for r in p["b2"] if r["regel"] == "WG"), wert)
            self.assertIsNone(p["wg_zahlung_cent"])
            self.assertNotIn(key, self.daten["paare"])

    def test_zwei_seiten_und_konsolidierung(self):
        plan = auftrag(self.h["H04"], "offen", 7)
        journal = buchen(plan)
        self.assertEqual([z[2:] for z in journal if z[0] == "zuschuss"],
                         [("Kommune", -3333), ("Haushalt", 3333)])
        summen = bilanz(plan, journal)
        self.assertEqual(summen["intern_cent"], 3333)
        self.assertEqual(summen["einnahmen_cent"], 67040 + 1000)
        self.assertEqual(summen["ausgaben_cent"], 25500 + 5000 + 3333)
        self.assertEqual(summen["konten_cent"]["Kommune"], 0)
        self.assertEqual(summen["konten_cent"]["Haushalt"], 129833)
        self.assertEqual(summen["staat_cent"], 34207)
        self.assertEqual(summen["rest_cent"], 0)

    def test_doppelte_ausgeglichene_zahlung(self):
        plan = auftrag(self.h["H04"], "offen", 7)
        journal = buchen(plan)
        doppelt = journal + [z for z in journal if z[0] == "KG"]
        self.assertEqual(sum(z[-1] for z in doppelt), 0)
        with self.assertRaisesRegex(ValueError, "doppelte"):
            bilanz(plan, doppelt)
        with self.assertRaises(ValueError):
            bilanz(plan, journal[:-2])
        with self.assertRaises(ValueError):
            bilanz(plan, [("eingang", "Rückwirkung", "Betrieb", -210000)] + journal[1:])

    def test_zweite_quelle_und_falsche_einheit(self):
        plan = auftrag(self.h["H04"], "offen", 7)
        for fremd in ({"zusatzlohn": 1000}, {"eingang": 2100.0}, {"KG": True}, {"buchkauf": -1}):
            with self.assertRaises(ValueError):
                buchen({**plan, **fremd})

    def test_unterjaehrig_und_rundung(self):
        lauf = self.arme["offen"]
        self.assertEqual([m["haushalt_cent"] for m in lauf["delta_monate"]], [0]*6 + [3333]*6)
        self.assertEqual(lauf["jahr"]["zahlungen_cent"]["zuschuss"], 19998)
        self.assertEqual(lauf["jahr"]["zahlungen_cent"]["zuschuss"] - 6 * 10000 // 3, -2)
        self.assertEqual(lauf["jahr"]["modellrest_haushalt_cent"], 1537998)
        self.assertEqual(lauf["jahr"]["staat_cent"], 424482)
        with self.assertRaises(ValueError):
            jahressumme(lauf["monate"][:11])

    def test_alle_deckungen(self):
        for arm, staat, fonds, kauf in [("offen", -13998, -6000, 0),
                                       ("abgabe", 0, -19998, 0),
                                       ("kuerzung", 0, -6000, -13998)]:
            self.assertEqual(self.arme[arm]["delta_jahr"],
                             {"haushalt_cent": 19998, "staat_cent": staat, "ungedeckt_cent": -staat,
                              "buchkauf_cent": kauf, "fondsmitglied_cent": fonds})
            self.assertEqual(self.daten["paare"]["H05"][arm]["delta_jahr"]["haushalt_cent"], 19998)

    def test_leerlauf_und_wiederholung(self):
        gleich = self.daten["paare"]["H03"]
        self.assertEqual(gleich["basis"], gleich["offen"])
        self.assertEqual(paar(self.h["H04"]), self.arme)
        self.assertEqual(pruefe(self.daten), bericht())

    def test_fremde_impulse(self):
        for key, wert in (("rueckwirkung", True), ("index", 104), ("startmonat", 6)):
            neu = deepcopy(self.daten)
            neu["annahmen"][key] = wert
            with self.assertRaises(ValueError):
                pruefe(neu)
        neu = deepcopy(self.daten)
        neu["paare"]["H04"]["offen"]["monate"][6]["zahlungen_cent"]["zuschuss"] *= 2
        with self.assertRaises(ValueError):
            pruefe(neu)
