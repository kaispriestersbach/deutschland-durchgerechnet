"""G3 · Keine Doppelzählung, keine Wirkung aus Beobachtung oder fehlender Evidenz."""
from copy import deepcopy
import json
import unittest

from pilot.g3 import pruefen as g3, zeit


class G3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = g3.pruefe(g3.bericht())
        cls.tag = cls.d["zeit"]
        cls.person = cls.tag["varianten"]["basis"]["Mutter"]

    def test_tagesbudgets(self):
        for v, personen in self.tag["varianten"].items():
            for p, zeile in personen.items():
                konto = zeile["konto"]
                self.assertEqual(sum(konto.values()), 1440)
                self.assertEqual(konto["Z4"], 480)
                self.assertEqual(zeile["parallel_minuten"], 30 if p == "Mutter" else 0)
                self.assertEqual(zeile["sorge_eindeutig"], konto["Z3"] + zeile["parallel_minuten"])
            self.assertEqual(personen["Mutter"]["konto"]["Z1"], 300)
            self.assertEqual(personen["Mutter"]["konto"]["Z5"], 180 if v == "wechsel" else 240)

    def test_verschiebung(self):
        transfer = self.tag["transferfenster"]
        for v, t in transfer.items():
            self.assertEqual(t["kindminuten"], 105)
            self.assertEqual(t["private_personenminuten"], 0 if v == "kita" else 60)
        self.assertEqual(transfer["wechsel"]["formelle_luecke_je_kind"], {"Kind 1": 60, "Kind 2": 45})
        self.assertEqual(transfer["kita"]["formelle_luecke_je_kind"], {"Kind 1": 0, "Kind 2": 0})
        self.assertEqual(self.tag["entlastung_minuten"]["wechsel"], {"Mutter": -60, "Großmutter": 60})
        self.assertEqual(self.tag["entlastung_minuten"]["kita"], {"Mutter": 0, "Großmutter": 60})

    def test_zeitumstellung(self):
        for tag in ("2026-03-28", "2026-10-24"):
            with self.assertRaises(ValueError):
                zeit.tagebuch(tag, self.person["haupt"], [])

    def test_hauptfehler(self):
        h = self.person["haupt"]
        for fehler in (None, h[:-1], h + [[0, 5, "Z4"]], h + [[0, 1, "Z1"]],
                       h + [[1440, 1450, "Z2"]], h + [[100, 120, "Z0"]]):
            with self.assertRaises(ValueError):
                zeit.tagebuch(self.tag["tag"], fehler, [])

    def test_parallel(self):
        h = self.person["haupt"]
        for fehler in (None, [[900, 915, "Z3"]], [[100, 200, "Z2"]]):
            with self.assertRaises(ValueError):
                zeit.tagebuch(self.tag["tag"], h, fehler)
        d = zeit.tagebuch(self.tag["tag"], h, [[1020, 1040, "Z3"], [1030, 1050, "Z3"]])
        self.assertEqual(d["parallel_minuten"], 30)
        self.assertEqual(d["sorge_eindeutig"], 210)

    def test_teilhabe(self):
        p = self.d["teilhabeprobe"]
        self.assertEqual(p, {"vor_ort": [2,3], "digital": [2,2], "vereinigung": [3,4]})
        self.assertEqual(zeit.teilhabetage([None]*28, [True]*28)["vereinigung"], [28,28])
        with self.assertRaises(ValueError):
            zeit.teilhabetage([0]*28, [True]*28)

    def test_ausfall(self):
        self.assertEqual(g3.ausfall_s1([0, None])["mittel_grenzen"], [0,5])
        self.assertIsNone(g3.ausfall_s1([None])["mittel_gueltig"])
        self.assertEqual(self.d["pfad"]["ausfallprobe_kuenstlich"]["differenz_grenzen"], [-1.75,3.25])
        for eingabe in ([], [-1], [True], [11]):
            with self.assertRaises(ValueError):
                g3.ausfall_s1(eingabe)

    def test_karten(self):
        self.assertEqual(len(self.d["quellen"]), 6)
        self.assertEqual(len(self.d["messblaetter"]), 9)
        for k, karte in self.d["messblaetter"].items():
            for feld in ("instrument", "wortlaut", "welle", "population", "ausfaelle",
                         "vergleich", "bezug", "stelle", "quelle", "belegart"):
                self.assertTrue(karte[feld])
            self.assertIsNone(karte["wirkung"])
            self.assertFalse(karte["vergleich_freigegeben"])
            if k != "SCP3":
                self.assertEqual(karte["p07"]["id"], k)
        self.assertIn("Gefährdung", self.d["messblaetter"]["SCP3"]["dimension"])

    def test_quellen_getrennt(self):
        o = self.d["beobachtungen"]
        self.assertEqual(o["GEDA"]["mindestalter"], 15)
        self.assertEqual(o["Q24"]["rechenrest_prozentpunkte"], 2.4)
        self.assertEqual(o["Q19"]["unbezahlt_minuten_woche"]["weiblich"], 1758)
        self.assertEqual(self.d["historische_befunde"]["Q27"]["lokale_teilnahme"]["Väter"]["intervall_95"],
                         [-0.2063, 0.6483])
        self.assertEqual(len(self.d["pfad"]["teilgruppen"]), 9)
        self.assertIsNone(self.d["pfad"]["externe_pruefung"])
        self.assertIsNone(self.d["gesamtindex"])
        self.assertEqual(self.d["freigegebene_wirkungen"], [])

    def test_kein_gesamtwert(self):
        for zweck in ("Gesamtnote", "Wirkung", "historisch"):
            with self.assertRaises(ValueError):
                g3.bericht(zweck)
        d = deepcopy(self.d)
        d["gesamtindex"] = 0
        with self.assertRaises(ValueError):
            g3.pruefe(d)


if __name__ == "__main__":
    unittest.main()
