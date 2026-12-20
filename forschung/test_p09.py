"""Synthetische Schnittstellen- und Abbruchtests für P09."""

import unittest
from copy import deepcopy

from p09.modell import bilanz, fixpunkt, lauf, marktprobe, vergleich
from p09.pruefen import lade, pruefe_vertrag


class TestUebergaben(unittest.TestCase):
    def setUp(self):
        self.v = lade()

    def test_vertrag(self):
        pruefe_vertrag(self.v)

    def test_vorlauf_und_abgang(self):
        monate = lauf(self.v, "reform", "bestand")
        self.assertEqual(monate[3]["bestand"], (8, 4))
        self.assertEqual(monate[4]["bestand"], (12, 0))
        self.assertEqual(monate[6]["K1"], 120)
        self.assertEqual(monate[6]["netto_plaetze"], 8)
        self.assertEqual(monate[6]["dritte"], 1200)
        self.assertEqual(monate[12]["L1"], 150000)

    def test_los_und_direkte_rechnung(self):
        einfach = lauf(self.v, "reform", "einfach")
        odd = lauf(self.v, "reform", "odd")
        self.assertEqual(odd, lauf(self.v, "reform", "odd"))
        self.assertNotEqual(set(einfach[6]["zuteilung"]), set(odd[6]["zuteilung"]))
        self.assertTrue(set(odd[3]["zuteilung"]) < set(odd[4]["zuteilung"]))
        self.assertEqual(vergleich(self.v, "odd"), vergleich(self.v, "einfach"))

    def test_leerlauf(self):
        self.v["regeln"]["reform"] = deepcopy(self.v["regeln"]["basis"])
        self.assertEqual(set(vergleich(self.v, "bestand").values()), {0})

    def test_bilanz_und_doppelbuchung(self):
        belege = [("L1", "Verdienst", 150000, 150000),
                  ("zuschuss", "Förderstelle", 120000, 120000),
                  ("restetat", "Haushaltsplanung", 0, 0)]
        self.assertEqual(sum(bilanz(belege, 120000).values()), 0)
        for fehler in (belege + belege[:1], belege[1:], [("L1", "Verdienst", 1, 0)] + belege[1:],
                       [("L1", "Ausland", 150000, 150000)] + belege[1:]):
            with self.assertRaises(ValueError):
                bilanz(fehler, 120000)

    def test_kopplung_und_finanzierung(self):
        for feld, wert in (("aussenpfad", {}), ("zuschuss_cent", 10001),
                           ("untergrenze_cent", -1), ("lohnimpuls_cent", 1)):
            v = deepcopy(self.v)
            v["regeln"]["reform"][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                lauf(v, "reform", "odd")

    def test_eingaben(self):
        for feld, wert in (("kinder", 0), ("neu_minuten", [480, 900.5]), ("nachbarplaetze", 3)):
            v = deepcopy(self.v)
            v["gemeinsam"][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                lauf(v, "reform", "bestand")
        self.v["monatsabstaende"][4] += 1
        with self.assertRaises(ValueError):
            lauf(self.v, "reform", "einfach")

    def test_keine_empirischen_rueckwirkungen(self):
        for name in ("nachfrage", "gleichgewicht"):
            self.assertEqual(set(vergleich(self.v, name).values()), {None})
        self.v["rueckkopplung"]["aktiv"] = True
        with self.assertRaises(ValueError):
            vergleich(self.v, "bestand")

    def test_einheiten(self):
        for key in ("L1", "K1"):
            v = deepcopy(self.v)
            v["schnittstellen"][key][1] = "Unbekannt"
            with self.assertRaisesRegex(ValueError, "einheit"):
                pruefe_vertrag(v)

    def test_aussenpfad(self):
        self.v["gemeinsam"]["aussenpfad"]["partnerreaktion"] = "geschätzt"
        with self.assertRaisesRegex(ValueError, "Außenpfad"):
            lauf(self.v, "reform", "odd")

    def test_fixpunkt_abbruch(self):
        grenzen = self.v["rueckkopplung"]
        self.assertEqual(fixpunkt(20, lambda x: 100, grenzen), 100)
        with self.assertRaisesRegex(ValueError, "Konvergenz"):
            fixpunkt(0, lambda x: 100 - x, grenzen)

    def test_marktprobe(self):
        for name, menge, preis, rest, verdraengt in (
            ("statisch", 0, 0, 12, 0), ("nachfrage", 4, 0, 8, 0), ("gleichgewicht", 4, 800, 0, 8)
        ):
            m = marktprobe(self.v, name, 4)
            self.assertEqual((m["marktmenge"], m["marktpreis"], m["ueberhang"], m["verdraengt"]),
                             (menge, preis, rest, verdraengt))
            self.assertEqual((m["zuschuss"], m["restetat"], m["alternativmenge"]), (120000, -120000, -12))
            self.assertEqual(marktprobe(self.v, name, 12)["marktpreis"], 0)


if __name__ == "__main__":
    unittest.main()
