from pathlib import Path
from unittest import TestCase

from pilot.wohnbild import ansicht
from pilot.wohnvergleich import bericht, fehler, fortschreiben, lade, laendertabelle


class Wohnvergleich(TestCase):
    def test_quelle_und_zeit(self):
        for jahr in (2022, 2023):
            with self.assertRaises(ValueError):
                fortschreiben(lade(jahr))
        d = lade(2021)
        d["jahresende"]["Berlin"] += 5
        with self.assertRaises(ValueError):
            fortschreiben(d)

    def test_regionen(self):
        d = bericht()
        self.assertIsNone(d["kausale_wirkung"])
        self.assertIsNone(d["toleranz"])
        self.assertFalse(d["freigabe"])
        for k, alt in [("stand_2022", 595290), ("rueckblick_mit_vorjahr", 651825)]:
            v = d["rechnung"][k]["vergleich"]
            self.assertEqual(len(v), 17)
            self.assertEqual(v["Deutschland"]["differenz"], alt-1173550)
            self.assertAlmostEqual(v["Deutschland"]["absolut_relativ_prozent"],
                                   (1-alt/1173550)*100)
            self.assertTrue(all(x["differenz"] < 0 for x in v.values()))
            self.assertNotEqual(d["rechnung"][k]["median_der_16_laender_prozent"],
                                v["Deutschland"]["absolut_relativ_prozent"])

    def test_bezugsgruppe(self):
        self.assertIsNone(fehler({"x": 1}, {"x": 0})["x"]["absolut_relativ_prozent"])
        with self.assertRaises(ValueError):
            fehler({"x": 1}, {"y": 2})

    def test_tabelle_im_bericht(self):
        tabelle = laendertabelle(bericht())
        self.assertEqual(len(tabelle.splitlines()), 19)
        self.assertIn(tabelle, Path(__file__).with_name("wohnvergleich.md").read_text(encoding="utf-8"))

    def test_browserdatei(self):
        html = ansicht()
        datei = Path(__file__).with_name("wohnvergleich") / "vergleich.html"
        self.assertEqual(html + "\n", datei.read_text(encoding="utf-8"))
        self.assertEqual(html.count('<th scope="row">'), 34)
        self.assertNotIn("<script", html)
