"""Interne Identitäten, Stressfälle und Sperren des Forschungsberichts."""
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import auswertung, evidenz, schwellen as s


class Schwellen(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reihe = s.reihe(2016, 1, "ein_elternteil", "guenstig", 0)

    def test_lohnschritt_und_leistungswechsel(self):
        r = self.reihe
        a, b = [s.transfers.Monat(*zeile) for zeile in r["werte_cent"][201:203]]
        self.assertEqual((a.budget, b.budget), (115549, 111644))
        self.assertEqual((a.kinderzuschlag, b.alg2), (7500, 3057))
        self.assertEqual(b.netto-a.netto, 538)
        self.assertEqual(s.budget(b, "voll")-s.budget(a, "voll"), -3905000)
        self.assertEqual(s.budget(b, "kein")-s.budget(a, "kein"), 538000)
        self.assertIn((201084, 201085, -3452),
                      [(x["ab_cent"], x["bis_cent"], x["delta_cent"]["budget"])
                       for x in r["wechsel"]])

    def test_bilanz_nach_bezug(self):
        for szenario, v in self.reihe["bilanz"].items():
            self.assertEqual(v["rueckgang"]+v["konstant"]+v["anstieg"], 300)
            y = self.reihe["budget_millicent"][szenario]
            d = [b-a for a,b in zip(y, y[1:])]
            self.assertEqual(d.index(min(d))*1000, v["minimum"])
        for x in self.reihe["wechsel"]:
            self.assertNotEqual(x["von"],x["nach"])
            self.assertEqual(x["bis_cent"], x["ab_cent"]+1)

    def test_minijob_mit_und_ohne_zweiten_job(self):
        for neben in (0, 20000):
            r = s.reihe(2015, 1, "allein", "basis", neben)
            p = next(p for p in r["grenzpaare"] if p["ab_cent"] == 45000-neben)
            self.assertGreater(p["delta_cent"]["beitraege"], 0)
            self.assertLess(p["erwartete_aenderung_millicent"]["kein"], 0)
            self.assertEqual(p["erwartete_aenderung_millicent"]["voll"], 0)
        with self.assertRaises(ValueError):
            s.reihe(2015, 1, "allein", "basis", 46000)

    def test_defektes_konto(self):
        k = s.transfers.Monat(*self.reihe["werte_cent"][160])
        for falsch in (k._replace(netto=k.netto+1), k._replace(budget=0), k._replace(alg2=100)):
            with self.assertRaises(ValueError):
                s.pruefe(falsch, 55000)


class Evidenz(TestCase):
    def test_bestand(self):
        d = evidenz.pruefen(evidenz.register())
        self.assertEqual(len(d["messblaetter"]), 58)
        self.assertEqual(len(d["karten"]), 8)
        self.assertEqual(d["messblaetter"]["S1"]["hinweise"], ["Q25"])
        self.assertEqual(d["messblaetter"]["S3"]["hinweise"], [])
        self.assertEqual(len(d["datenfamilien"]["PASS"]), 3)
        f = evidenz.suche()
        self.assertEqual((f["ursprung"], f["ergaenzung"], len(f["kandidaten"])), (468,580,63))
        self.assertTrue({"EL-030","EL-042","EL-090","Z-0033"} <= set(f["kandidaten"]))

    def test_keine_wirkungsparameter_oder_freigaben(self):
        for feld, wert in (("parameter", 0), ("link", ""), ("messung", ["E99"]),
                           ("grenze", ""), ("id", "Q26")):
            d = evidenz.register()
            d["karten"][0][feld] = wert
            with self.assertRaises(ValueError):
                evidenz.pruefen(d)
        with self.assertRaises(ValueError):
            evidenz.pruefen(dict(evidenz.register(),freigabe=True))

    def test_kurzlauf_im_bericht_verboten(self):
        with self.assertRaises(ValueError):
            auswertung.inhalt({"versuche":{}}, {}, {}, {})
