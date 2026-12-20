"""E4 · Grenzfälle, Sperren und Gegenrechnungen für den Ersatzweg."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch

from pilot.e4 import pruefen as e4


class E4(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = e4.pruefe(e4.bericht())
        cls.m = cls.d["modell"]
        cls.faelle = {z["fall"]: z for z in cls.m["faelle"]}

    def test_rang_und_bezugsgruppe(self):
        alle = self.m["gruppen"]["alle"]
        self.assertEqual(alle["ist"]["basis_cent"], [900000, 2000000, 4000000])
        self.assertEqual(alle["ist"]["folge_cent"], [990000, 2420000, 4400000])
        self.assertEqual(alle["quoten"], {"basis": [4, 18], "beweglich": [7, 18], "fest": [4, 18]})
        self.assertEqual(self.m["gruppen"]["unter"]["quoten"]["beweglich"], [7, 8])
        self.assertEqual(self.m["gruppen"]["ab"]["quoten"]["beweglich"], [0, 10])

    def test_genau_auf_schwelle(self):
        self.assertEqual(self.m["schwellen_cent"], {"basis": 1200000, "beweglich": 1452000, "fest": 1320000})
        self.assertFalse(self.faelle["M03"]["unter_schwelle"]["basis"])
        self.assertFalse(self.faelle["M02"]["unter_schwelle"]["fest"])
        self.assertTrue(self.faelle["M02"]["unter_schwelle"]["beweglich"])
        self.assertTrue(self.faelle["M04"]["unter_schwelle"]["fest"])

    def test_rangwechsel_und_kaufkraft(self):
        self.assertEqual(self.faelle["M05"]["ausgangsgruppe"], "unter")
        self.assertEqual(self.faelle["M07"]["ausgangsgruppe"], "ab")
        self.assertGreater(self.faelle["M05"]["folge_cent"], self.faelle["M07"]["folge_cent"])
        self.assertEqual(self.faelle["M06"]["ausgangsgruppe"], "ab")
        self.assertEqual(self.faelle["M07"]["aenderung_real_cent"], -100000)
        self.assertEqual(self.faelle["M08"]["aenderung_real_cent"], 0)
        for k, zahlen in [("unter", [4, 2, 2]), ("ab", [2, 6, 2]), ("alle", [6, 8, 4])]:
            ist = self.m["gruppen"][k]["ist"]
            self.assertEqual([ist[x] for x in ("gewinn", "gleich", "verlust")], zahlen)
            self.assertEqual(sum(zahlen), ist["personenmasse"])

    def test_alter_und_gewicht(self):
        self.assertEqual(e4.skala_zehntel([33, 13, 14]), 18)
        self.assertEqual(self.faelle["M04"]["basis_cent"], 1350000)
        self.assertEqual(self.faelle["M10"]["personenmasse"], 4)
        f = {"fall": "Test", "alter_basis": [36, 13], "gewicht": 1,
             "basis_cent": 1300000, "folge_cent": 1500000}
        self.assertEqual(e4.person(f, [100, 100])["aenderung_real_cent"], 0)
        for a in ([], [14, 14], [20, None]):
            with self.assertRaises(ValueError):
                e4.skala_zehntel(a)
        with self.assertRaises(ValueError):
            e4.person(f, [100, 0])

    def test_keine_kleine_oder_dominierte_gruppe(self):
        z = self.m["faelle"]
        for auswahl in ([], z[:2], [z[0]] * 4, z[:3], [z[2], z[4], z[6], z[-1]]):
            with self.assertRaises(ValueError):
                e4.pruefe_groesse(auswahl, self.d["plan"]["testgrenzen"])

    def test_veraenderte_sollwerte(self):
        plan = deepcopy(self.d["plan"])
        plan["soll"]["unter"]["verlust"] = 1
        with self.assertRaises(ValueError):
            e4.modell(plan)
        with self.assertRaises(ValueError):
            e4.lade("../e2/muster.json")
        with patch.object(e4.Path, "read_bytes", return_value=b"[]"):
            with self.assertRaises(ValueError):
                e4.lade("faelle.json")

    def test_e2_zellen(self):
        g = self.d["e2"]
        self.assertEqual(len(g), 8)
        self.assertEqual([k for k in sorted(g) if g[k]["quantile_cent"]], ["N-A-T", "N-A-V"])
        self.assertEqual(g["N-A-V"]["abweichung"]["quantile_absolut_cent"], [1000, 0, 0])
        self.assertIn("Keine Überlappung", g["S-F-V"]["sperrgruende"])
        for x in g.values():
            self.assertIsNone(x["armutsgefaehrdung"])
            self.assertIsNone(x["aenderung"])
            if x["sperrgruende"]:
                self.assertIsNone(x["abweichung"])
                self.assertIsNone(x["quantile_cent"])
                self.assertEqual(x["freigabe"], "gesperrt")

    def test_e2_sperren_nicht_aufhebbar(self):
        weg = e4.e2.fuer_e4()
        weg["gruppen"]["S-A-V"]["werte"] = weg["gruppen"]["N-A-T"]["werte"]
        with patch.object(e4.e2, "fuer_e4", return_value=weg):
            with self.assertRaises(ValueError):
                e4.bericht()

    def test_kein_empirischer_weg(self):
        for k in ("empirisch", "e2"):
            for g in self.d[k].values():
                self.assertFalse(g["hochrechnung"])
                self.assertIsNone(g["stichprobenunsicherheit"])
                self.assertIsNone(g["externe_pruefung"])
        self.assertEqual(self.d["p10_toleranzen"], {"STRUKTUR": None, "WOHNEN": None})
        for zweck in ("Nationale Summe", "E2 mit E3", "Anonymisierte Mikrodaten"):
            with self.assertRaises(ValueError):
                e4.bericht(zweck)

    def test_referenzen_nie_als_validierung(self):
        refs = self.d["referenzen"]
        self.assertFalse(refs["zur_validierung"])
        self.assertEqual(refs["wohngeld"]["bestand_31_12_2023"]["alle_haushalte"], 1173550)
        self.assertEqual(refs["armutsgefaehrdung"]["wert"], 14.3)
        self.assertNotIn("H17", json.dumps(self.d))

    def test_ausgabe_genau(self):
        self.assertEqual(e4.pruefe(json.loads(json.dumps(self.d))), self.d)
        for feld, wert in (("hochrechnung", True), ("verknuepfung", True), ("ausgaben_cent", 0)):
            with self.assertRaises(ValueError):
                e4.pruefe({**self.d, feld: wert})


if __name__ == "__main__":
    unittest.main()
