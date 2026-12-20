"""Rechentests für zwei Stufen. Kein empirischer Wirksamkeitsnachweis."""
from unittest import TestCase
from unittest.mock import patch

from pilot.f6 import pruefen as f


class Anhebung(TestCase):
    def setUp(self):
        self.r = f.pruefen()
        self.plan = f.lese("pilot/f6/plan.json")

    def test_sperren(self):
        self.assertFalse(self.r["freigabe"])
        self.assertIsNone(self.r["empirisch"])
        self.assertIsNone(self.r["mikrodatenfassung"])
        for stufe in self.r["kunstpanel"].values():
            self.assertEqual(set(stufe), {"minijob", "teilzeit", "vollzeit"})
            for row in stufe.values():
                self.assertIsNone(row["wirkung"])
                self.assertIsNone(row["bei_fehlendem_verlauf"])
        for datei in f.STAND:
            with patch.dict(f.STAND, {datei: "0" * 64}), self.assertRaises(ValueError):
                f.pruefen()

    def test_baender(self):
        juli = self.r["baender"]["juli"]
        for key, n, mitbetroffen in [("nah", 105, 105), ("eng", 53, 53), ("fern", 104, 50)]:
            self.assertEqual(juli[key]["centwerte"], n)
            self.assertEqual(juli[key]["unter_oktober"], mitbetroffen)
            for form in self.r["kunstpanel"]["juli"].values():
                self.assertIsNone(form["bandkontrast_monatscent"][key])
        for lohn in range(1045, 1150):
            self.assertEqual(f.gruppen({"p": lohn}, 1045)["nah"], ["p"])
            self.assertEqual(f.gruppen({"p": lohn}, 1200)["betroffen"], ["p"])
        self.assertEqual(f.gruppen({"p": 1200}, 1200)["betroffen"], [])
        self.assertEqual(f.gruppen({"p": 1320}, 1200)["fern"], ["p"])

    def test_keine_neusortierung(self):
        self.assertEqual(self.r["neusortierung_verlust"], ["A"])
        self.assertEqual(self.r["ausgangsgruppen"]["oktober"]["betroffen"], list("ABCD"))
        self.assertEqual(self.r["ausgangsgruppen"]["juli"]["betroffen"], list("AB"))
        self.assertEqual(self.r["stufen"]["oktober"]["ziel"], "2023-10")
        self.assertEqual(self.r["stufen"]["juli"]["ziel"], "2023-07")

    def test_minijob(self):
        mini = self.r["minijob"]
        self.assertEqual(mini["2022-07"]["volle_minuten_zum_mindestlohn"], 2583)
        self.assertFalse(mini["2022-07"]["480_euro_bis_zur_grenze"])
        self.assertEqual(mini["2022-10"]["volle_minuten_zum_mindestlohn"], 2600)
        self.assertTrue(mini["2022-10"]["480_euro_bis_zur_grenze"])
        self.plan["recht_cent"]["2022-10"]["mini"] = 45000
        with self.assertRaises(ValueError):
            f.grenzprobe(self.plan["recht_cent"])

    def test_personen_und_zeit(self):
        j = self.r["kunstpanel"]["juli"]["minijob"]
        self.assertEqual(j["aenderung_monatscent"], -14320)
        self.assertEqual(j["aenderung_bezahlte_stunden"], -17)
        self.assertEqual(j["zu_t_plus_12"]["B"]["cent"], 0)
        self.assertIsNone(j["zu_t_plus_12"]["B"]["satz"])
        self.assertEqual(j["aenderung_monatscent_nur_im_betrieb"], 4000)
        o = self.r["kunstpanel"]["oktober"]["teilzeit"]
        self.assertEqual(o["verbleib_betrieb"], 3)
        self.assertEqual(o["beschaeftigt"], 4)
        self.assertEqual(o["aenderung_monatscent"], 11175)
        self.assertEqual(o["feststunden_monatscent"], 12375)
        self.assertEqual(o["ausstrahlung_monatscent"], {"nah": 10275, "eng": 9375, "fern": 11175})

    def test_vortrend(self):
        for stufe in self.r["vortrends"].values():
            self.assertEqual(stufe["stabil"]["placebo_cent_pro_stunde"], 0)
            self.assertEqual(stufe["drift"]["placebo_cent_pro_stunde"], 5)
            self.assertEqual(stufe["drift"]["monat_cent_pro_stunde"]["2020-05"], 11)
        vor = f.vorlauf(self.plan)
        vor["2022-07"] = {}
        with self.assertRaises(ValueError):
            f.trends(self.plan, 1045, vor)

    def test_ausfaelle_und_falsche_kontrollen(self):
        b = {"A": f.beobachtung(1045, 40), "B": f.beobachtung(1199, 40)}
        arme = {"betroffen": ["A"], "nah": ["B"]}
        self.assertIsNone(f.differenz(arme, "nah", 1200, b, b))
        arme["nah"] = []
        self.assertIsNone(f.differenz(arme, "nah", 1200, b, b))
        with self.assertRaises(ValueError):
            f.aenderung(["A"], b, {})
        for args in [(-1, 100), (1200, -1), (1200, True), (1200, 0, True), (1200, None, True)]:
            with self.assertRaises(ValueError):
                f.beobachtung(*args)

    def test_studien(self):
        q = self.r["studien"]
        self.assertEqual(q["Q35"]["juli"], [0.0432, 0.012, -0.0313, 0.0199])
        self.assertEqual(q["Q35"]["oktober"], [0.0565, 0.0454, -0.0111, -0.0133])
        self.assertEqual(q["Q36"]["je_10_prozentpunkte"]["standardfehler"], [0.0042, 0.0062, 0.0043])
        self.assertTrue(all(r["parameter"] is None for r in q.values()))
