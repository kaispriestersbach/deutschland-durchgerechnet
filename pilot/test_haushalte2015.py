"""Rechenproben zum synthetischen Haushaltsversuch."""
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import gruppen as g, haushalte as h, modell as m


def allein(z, bezug="hoch", tarif="stunden"):
    return h.konto(z, "ein_elternteil", bezug, tarif)


class Einzelrechnung(TestCase):
    def test_handrechnung_und_vorzeichenwechsel(self):
        a, b = allein((100000, 100)), allein((90000, 90))
        self.assertEqual((a.beitrag_cent, a.steuer_cent, a.zahlung_cent,
                          a.verfuegbar_cent, a.wege_cent, a.betreuung_cent, a.budget_cent),
                         (20000, 4000, 54200, 130200, 5200, 25425, 24575))
        self.assertEqual(b.budget_cent, 26250)
        self.assertEqual(b.budget_cent-a.budget_cent, 1675)
        self.assertEqual(allein((90000, 90), tarif="pauschale").budget_cent
                         - allein((100000, 100), tarif="pauschale").budget_cent, -800)
        self.assertEqual(b.rest_min-a.rest_min, 165)

    def test_auszahlung_kann_fehlen(self):
        a, b = allein((100000, 100)), allein((100000, 100), "kein")
        self.assertEqual(a.anspruch_cent, b.anspruch_cent)
        self.assertEqual(b.zahlung_cent, 0)
        self.assertEqual(a.budget_cent-b.budget_cent, a.zahlung_cent)
        self.assertLess(b.budget_cent, 0)
        self.assertEqual(allein((100000, 100), "niedrig").zahlung_cent, 84600)

    def test_nullverdienst_und_fehlender_bestand(self):
        self.assertEqual(h.zustand(()), (0, 0))
        a = allein(h.zustand(()))
        self.assertEqual(a.budget_cent, 40000)
        self.assertEqual((a.sorge_min, a.extern_min, a.weg_min), (14400, 0, 0))
        self.assertEqual(allein((0, 0), tarif="pauschale").budget_cent, 16000)
        with self.assertRaises(ValueError):
            h.zustand(None)

    def test_zwei_jobs_nur_ein_freibetrag(self):
        j = m.Job("H", "A", "teil", 800, 100)
        neben = m.Job("N", "B", "kurz", 1000, 10)
        self.assertEqual(allein(h.zustand((j, neben))).steuer_cent, 2000)
        with self.assertRaises(ValueError):
            h.zustand((j, j))

    def test_beide_personen_eigene_abzuege(self):
        a = h.konto((60000, 60), "paar_teil", "hoch", "stunden")
        self.assertEqual(a.steuer_cent, 4000)
        self.assertEqual(a.beitrag_cent, 32000)
        self.assertEqual(a.wege_cent, 8000)
        self.assertEqual(a.extern_min, 0)
        self.assertEqual(a.anspruch_cent, 45800)
        b = h.konto((160000, 160), "paar_voll", "hoch", "stunden")
        self.assertEqual(b.anspruch_cent, 0)

    def test_minutenerhaltung(self):
        for typ, t in h.TYPEN.items():
            for zeit in (0, 1, 8, 9, 100, 180):
                a = h.konto((850*zeit, zeit), typ, "hoch", "stunden")
                self.assertEqual(a.sorge_min+a.extern_min+a.zweit_sorge_min, 14400*t.kind)
                self.assertEqual(a.arbeit_min+a.weg_min+a.sorge_min+a.rest_min, 31*13*60)
                self.assertEqual(a.zweit_arbeit_min+a.zweit_weg_min+a.zweit_sorge_min
                                 +a.zweit_rest_min, 31*13*60*bool(t.zweit_stunden))
                if not t.kind:
                    self.assertEqual(a, h.konto((850*zeit, zeit), typ, "hoch", "pauschale"))

    def test_rundung_und_grenzen(self):
        self.assertEqual(h.anteil(5, 10), 1)
        self.assertEqual(allein((80000, 100)).steuer_cent, 0)
        self.assertEqual(allein((80003, 100)).steuer_cent, 1)
        for z in [(None, 1), (False, 1), (-1, 0), (1, -1), (100, 500)]:
            with self.assertRaises(ValueError):
                allein(z)
        with self.assertRaises(ValueError):
            allein((1, 1), "offen")

    def test_unvollstaendige_paare(self):
        for laeufe in [[], [[{}], []], [[{"ohne": (0, 0)}]]*2]:
            with self.assertRaises(ValueError):
                h.auswerten([(0, 0)], laeufe, ["zeit"])


class Haushaltspanel(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = g.gruppenversuch(17, 2, 3, mit_haushalten=True)
        cls.h = cls.g["haushalte"]

    def test_rueckwirkungsfrei_und_reproduzierbar(self):
        self.assertEqual({k: v for k, v in self.g.items() if k != "haushalte"},
                         g.gruppenversuch(17, 2, 3))
        self.assertEqual(self.g, g.gruppenversuch(17, 2, 3, mit_haushalten=True))
        self.assertEqual(self.h["n"], 96)
        self.assertEqual(self.h["laeufe"], 3)
        self.assertFalse(self.h["freigabe"])
        self.assertIsNone(self.h["rechtsstand"])
        self.assertIsNone(self.h["empirisch"])

    def test_aggregation_und_gepaarte_differenzen(self):
        self.assertEqual(len(self.h["varianten"]), 6)
        for typen in self.h["varianten"].values():
            self.assertEqual(set(typen), set(h.TYPEN))
            for typ, werte in typen.items():
                a = werte["ohne"]
                for k, p in werte["pfade"].items():
                    b = p["mit"]
                    self.assertAlmostEqual(b["brutto_cent"]-a["brutto_cent"],
                        self.g["gruppen"]["alle_0"]["pfade"][k]["brutto_cent"]["mittel"])
                    self.assertAlmostEqual(b["budget_cent"]-a["budget_cent"], p["delta_cent"]["mittel"])
                    ref = typen["ein_elternteil"]["pfade"][k]
                    self.assertAlmostEqual(p["abstand_zu_alleinerziehend_cent"]["mittel"],
                                           p["delta_cent"]["mittel"]-ref["delta_cent"]["mittel"])
                    if typ == "ein_elternteil":
                        self.assertEqual(p["abstand_zu_alleinerziehend_cent"]["mcse"], 0)
                    self.assertAlmostEqual(sum(p[i+"_prozent"] for i in ("mehr","gleich","weniger")), 100)
                    self.assertEqual(len(p["dezile_cent"]), 9)
                    self.assertEqual(p["dezile_cent"], sorted(p["dezile_cent"]))
                    if k == "anhebung":
                        self.assertEqual(p["weniger_prozent"], 0)
                        self.assertEqual(b["rest_min"], a["rest_min"])

    def test_simulationsfehler_aus_laeufen(self):
        a, b = allein((100000, 100)), allein((90000, 90))
        v, serie = h.vergleich([a]*4, [a, a, b, b], 2)
        self.assertEqual(serie, [0, 1675])
        self.assertEqual(v["delta_cent"]["mittel"], 837.5)
        self.assertAlmostEqual(v["delta_cent"]["mcse"], 837.5)
        self.assertEqual(v["gegenlaeufig_prozent"], 50)
        self.assertEqual(v["dezile_cent"][4], 0)
