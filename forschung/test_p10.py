"""P10 · Prüfkriterien und ausschließlich konstruierte Zielwerte."""

from copy import deepcopy
from unittest import TestCase

from p09.vergleich import ausgabe
from p10.pruefen import gegenprobe, lade, pruefe, rechenproben
from p10.validierung import (auswerten, gemeinsame_ziehung, guete, kontrast, priorprobe,
                             pruefstatus, szenariospanne, trenne, vorhersage)


class TestPlan(TestCase):
    def setUp(self):
        self.matrix = lade("p10/matrix.json")

    def test_plan_und_rechenproben(self):
        pruefe(self.matrix)
        rechenproben()

    def test_kein_auslassen_einer_stufe(self):
        self.matrix["tests"] = [x for x in self.matrix["tests"] if x["id"] != "L22J"]
        with self.assertRaises(ValueError):
            pruefe(self.matrix)

    def test_keine_stillschweigende_aenderung(self):
        for feld, wert in (("toleranz", 0), ("mindestdifferenz", 0),
                           ("freigabe", True), ("referenz", " ")):
            m = deepcopy(self.matrix)
            m["tests"][-1][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                pruefe(m)
        self.matrix["prognose"]["abgabe"] = "2029-01-02"
        with self.assertRaises(ValueError):
            pruefe(self.matrix)

    def test_ein_cent_stoppt(self):
        paar = ausgabe()
        paar["varianten"]["bestand"]["ergebnisse"]["L1"]["reform"] += 1
        with self.assertRaisesRegex(ValueError, "L1"):
            gegenprobe(paar)

    def test_getrennte_verbuende(self):
        trenne(["A"], ["B"], ["C"])
        for pruefung in (["B"], ["A", "B"], [], ["C", "C"], [None]):
            with self.assertRaises(ValueError):
                trenne(["A"], ["B"], pruefung)

    def test_toleranz_und_mindestgewinn(self):
        self.assertEqual(pruefstatus(2, 1, 1, 2), "Rechenkriterium erfüllt")
        for a in ((0, 1, None, 2), (0, 1, 1, None), (3, 10, 1, 2), (0, 0, 1, 2)):
            self.assertEqual(pruefstatus(*a), "gesperrt")
        with self.assertRaises(ValueError):
            pruefstatus(float("nan"), 1, 1, 2)


class TestPrognose(TestCase):
    def setUp(self):
        self.p = lade("p10/matrix.json")["prognose"]
        self.h = {g: {f"{j}-Q{q}": j - 1900 + q for j in range(2008, 2029)
                      for q in (1, 2, 3)} for g in self.p["gruppen"]}
        self.y = {g: {"2029-Q1": 130, "2029-Q2": 131, "2029-Q3": 132}
                  for g in self.p["gruppen"]}

    def test_handrechnung_und_randtreffer(self):
        res = guete([10, 20, 30], [(11, 10, 12), (18, 17, 19), (30, 30, 30)], 0.9)
        self.assertEqual(res["mae"], 1)
        self.assertAlmostEqual(res["bias"], -1 / 3)
        self.assertAlmostEqual(res["trefferrate"], 2 / 3)
        self.assertAlmostEqual(res["winkler"], 8)
        breit = guete([10], [(10, 0, 20)], 0.9)
        self.assertGreater(breit["winkler"], res["winkler"])

    def test_alle_gruppen_bleiben_getrennt(self):
        prognosen = vorhersage(self.p, self.h, "2028-11-30")
        self.y["Teilzeit"]["2029-Q1"] = 121
        bericht = auswerten(self.p, prognosen, self.y)
        self.assertEqual(bericht["Vollzeit"]["mae_gewinn"], 1)
        self.assertEqual(bericht["Teilzeit"]["trend"]["bias"], 3)
        self.assertFalse(bericht["Teilzeit"]["freigabe"])

    def test_keine_zukunft_im_training(self):
        for stand in (None, "2028-12-01"):
            with self.assertRaises(ValueError):
                vorhersage(self.p, self.h, stand)
        self.h["Teilzeit"]["2029-Q1"] = 121
        with self.assertRaises(ValueError):
            vorhersage(self.p, self.h, "2028-10-01")

    def test_keine_auswahl_nach_erfolg(self):
        prognosen = vorhersage(self.p, self.h, "2028-11-30")
        self.y["Teilzeit"].pop("2029-Q3")
        with self.assertRaises(ValueError):
            auswerten(self.p, prognosen, self.y)
        self.y.pop("Teilzeit")
        with self.assertRaises(ValueError):
            auswerten(self.p, prognosen, self.y)

    def test_fehlerhafte_intervalle(self):
        for fehler in ([], [(1, 3, 4)], [(4, None, 9)], [(2, 3)], [(3, 4, 2)]):
            with self.assertRaises(ValueError):
                guete([1], fehler, 0.9)


class TestRobustheit(TestCase):
    def test_juliband_ist_im_oktober_exponiert(self):
        # Modellfall mit konstantem Ausgangslohn in Cent und durchgehender Berechtigung.
        band = [c for c in range(1045, 1201) if 100 * c < 110 * 1045]
        self.assertEqual((min(band), max(band)), (1045, 1149))
        self.assertTrue(all(c < 1200 for c in band))

    def test_trendbruch(self):
        self.assertEqual(kontrast(1350, 1440, 1600, 1660, 0), 30)
        self.assertEqual(kontrast(1350, 1440, 1600, 1660, 30), 0)
        self.assertEqual(kontrast(1350, 1440, 1600, 1660, 40), -10)

    def test_paarung_bleibt_erhalten(self):
        paare = [(10, 120), (12, 100)]
        zuege = gemeinsame_ziehung(paare, 37, 100)
        self.assertEqual(zuege, gemeinsame_ziehung(paare, 37, 100))
        self.assertEqual({a * b for a, b in zuege}, {1200})
        self.assertEqual({a * b for a, _ in paare for _, b in paare}, {1000, 1200, 1440})

    def test_prior_aendert_richtung(self):
        effekte = priorprobe({"neutral": (0, 1), "negativ": (-2, 1)}, 1, 1)
        self.assertEqual(effekte["neutral"]["posterior"][0], 0.5)
        self.assertEqual(effekte["negativ"]["posterior"][0], -0.5)
        self.assertAlmostEqual(effekte["neutral"]["nachher"][1] ** 2, 1.5)
        with self.assertRaises(ValueError):
            priorprobe({"eng": (0, 0), "breit": (0, 5)}, 1, 1)

    def test_spannweite_ohne_wahrscheinlichkeiten(self):
        delta, spanne = szenariospanne({"A": (100, 110), "B": (200, 190)})
        self.assertEqual(delta, {"A": 10, "B": -10})
        self.assertEqual(spanne, (-10, 10))
        with self.assertRaises(ValueError):
            szenariospanne({"A": (100, 110), "B": (200, None)})
