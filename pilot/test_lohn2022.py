"""Offline-Gegenproben zu den nachträglichen F6-Tabellen."""
import unittest
from unittest.mock import patch

from pilot.pruefungen.lohn2022 import pruefen as l


class Lohn2022(unittest.TestCase):
    def setUp(self):
        self.b = l.bericht()

    def test_juli_und_oktober(self):
        k = self.b["kalender"]
        self.assertEqual([(x["von"], x["bis"]) for x in k.values()],
                         [("2022-04", "2022-07"), ("2022-07", "2022-10")])
        for form, monatsdelta, woche, luecke in [
                ("Minijob", [25, 30], [0.1, -0.4], [1.52, -6.01]),
                ("Vollzeit", [85, 258], [-0.3, 0.2], [-1.05, 0.72]),
                ("Teilzeit", [51, 138], [-0.2, -0.1], [-0.85, -0.58])]:
            reihen = [x["formen"][form] for x in k.values()]
            self.assertEqual([x["monat_euro_delta"] for x in reihen], monatsdelta)
            self.assertEqual([x["wochendelta_stunden"] for x in reihen], woche)
            self.assertEqual([x["monat_minus_stunde_pp"] for x in reihen], luecke)
        self.assertEqual(k["oktober"]["formen"]["Vollzeit"]["stunde_prozent"], 14.74)

    def test_rundung(self):
        k = self.b["kalender"]
        self.assertEqual(k["juli"]["formen"]["Minijob"]["druckrundung_pp"], [1.08, 1.96])
        self.assertEqual(k["oktober"]["formen"]["Minijob"]["druckrundung_pp"], [-6.42, -5.59])
        for stufe in k.values():
            for reihe in stufe["formen"].values():
                lo, hi = reihe["druckrundung_pp"]
                self.assertGreater(lo * hi, 0)
                self.assertLess(lo, reihe["monat_minus_stunde_pp"])
                self.assertGreater(hi, reihe["monat_minus_stunde_pp"])

    def test_abgang_und_arbeitslosigkeit(self):
        a = self.b["abgaenge_q2_2022"]
        self.assertEqual(len(a), 8)
        self.assertEqual([(x["form"], x["abgang_pp"], x["in_arbeitslosigkeit_pp"],
                           x["rechenrest_pp"], x["al_zu_abgang_prozent"])
                          for x in a if x["betrieb"] == "gesamt"],
                         [("SV", 6.02, 0.78, 2.28, 12.96), ("geB", 1.97, 0.12, 0.71, 6.09)])

    def test_placebos_und_sterngrenzen(self):
        p = self.b["ihs_diagnosen"]
        self.assertEqual(len(p), 18)
        g = [x for x in p if x["form"] == "geB" and x["ziel"] == "alle Abgänge"]
        self.assertEqual([x["placebo_warnung_10"] for x in g], [True, False, True, True, True])
        self.assertEqual([x["placebo_warnung_5"] for x in g], [True, False, True, False, True])
        self.assertEqual([x["betrag_placebo_durch_betrag_nach_prozent"]
                          for x in g if x["betrieb"] == "gesamt"], [81.39, 60.34])
        self.assertTrue(all(x["transfer"] is False for x in p))
        self.assertEqual([x["sterne_ab_q3_2022"] for x in p if x["betrieb"] == "gesamt"
                          and x["form"] == "SV" and x["ziel"] == "alle Abgänge"], [2, 0])

    def test_abgleich_anhang(self):
        h = self.b["quellen"]["ihs"]
        h["ta3"]["geB"][0][0] = "0.04318"
        with self.assertRaises(ValueError):
            l.schaetzungen(h)

    def test_bandverschiebung(self):
        d = self.b["quellen"]["destatis"]
        d["band_cent_inklusive"][1][0] = 1045
        with self.assertRaises(ValueError):
            l.kalender(d, self.b)

    def test_ungepruefter_stand(self):
        for key in ("PLAN", "TABELLE"):
            with patch.object(l, key, "0" * 64), self.assertRaises(ValueError):
                l.bericht()

    def test_keine_freigabe(self):
        l.pruefe(self.b)
        self.assertIsNone(self.b["empirisch"])
        self.assertIs(self.b["freigabe"], False)
        for wert in (True, 0):
            with self.assertRaises(ValueError):
                l.pruefe({**self.b, "freigabe": wert})
        self.b["kalender"]["juli"]["isolierte_wirkung"] = 0
        with self.assertRaises(ValueError):
            l.pruefe(self.b)

    def test_kleine_koeffizienten_kein_nullersatz(self):
        d = l.diagnose("geB", "gesamt", "Test", "Test", 1, ["0.01","0.1",0,"0","0.1",0])
        self.assertIsNone(d["betrag_placebo_durch_betrag_nach_prozent"])
        self.assertFalse(d["transfer"])


if __name__ == "__main__":
    unittest.main()
