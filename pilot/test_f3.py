"""F3 · Kontrollwerte und Sperrproben für veröffentlichte Studien."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch

from pilot.f3 import pruefen as f3


class F3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = f3.pruefe(f3.bericht())

    def test_vier_quotienten(self):
        tab = self.d["q27"]["tabellenprobe"]
        for eltern, ohne, mit in [("Mütter", 88/167, 87/168), ("Väter", 38/171, 39/173)]:
            for key, soll in [("ohne", ohne), ("mit", mit)]:
                self.assertAlmostEqual(tab[key][eltern]["quotient"], soll, places=6)
                self.assertTrue(tab[key][eltern]["rundung"]["vereinbar"])
        self.assertEqual(tab["mit"]["Väter"]["teilnahme_lokal_95_punkte"], [-0.2004, 0.6464])

    def test_unpassender_quotient(self):
        d = deepcopy(self.d["q27"]["literatur"])
        for wert in ("0.000", "0.850"):
            d["tabellen_3_4"]["Mütter"]["mit"][0][0] = wert
            with self.assertRaises(ValueError):
                f3.tabelle27(d)

    def test_erste_stufe(self):
        d = self.d["q27"]
        self.assertEqual(d["diagnose"]["wald_einzelrestriktion"], 44.622)
        self.assertFalse(d["diagnose"]["f_text_im_bereich"])
        self.assertIsNone(d["diagnose"]["hypothese_des_berichteten_f"])
        self.assertEqual(d["teilnahmesprung_95_prozentpunkte"]["Ost"], [-6.4318, 10.0318])

    def test_kovarianz(self):
        s = self.d["q27"]["sensitivitaet_eltern"]["ohne"]["teilnahme_lokal"]
        self.assertEqual([x["se"] for x in s], [0.44, 0.31114, 0.220027, 0.004])
        self.assertEqual(s[1]["rechenband"], [-0.3028, 0.9168])
        self.assertLess(s[0]["rechenband"][0], 0)
        self.assertGreater(s[-1]["rechenband"][0], 0)
        with self.assertRaises(ValueError):
            f3.kontrast([1, 1], [1, 1], -1.01)

    def test_grafik_und_text(self):
        q = self.d["q38"]
        w = q["differenzen_z_gegen_keine"]
        self.assertEqual(w["Krippe"]["abb_3_z"], [-0.32, -0.9])
        self.assertEqual(w["Krippe"]["text_z"], [-0.33, -0.91])
        self.assertEqual(w["Kindergarten"]["abb_3_z"], [-0.44, -1.04])
        self.assertIsNone(q["cohens_d_nachgerechnet"])
        self.assertFalse(q["historisch_zulaessig"])

    def test_kommunaler_anteil(self):
        g = self.d["q39"]["prozentpunkte"]
        self.assertEqual(g["Teilgruppe"]["tab_6"]["Schulfähigkeit"]["aenderung"], 7.4)
        b, t = [g["gesamt"][k]["sozial-emotionale Reife"] for k in ("tab_6", "tab_7a")]
        self.assertEqual([b["aenderung"], t["aenderung"]], [-5.36, -1.74])
        self.assertLess(b["intervall_95"][1], 0)
        self.assertGreater(t["intervall_95"][1], 0)

    def test_transfer(self):
        r = self.d["transfer"]
        self.assertEqual(len({(x["elternteil"], x["vorherige_luecke"], x["eingriff"]) for x in r}), 36)
        for x in r:
            self.assertFalse(x["freigabe"] or x["vergleichsgruppe_belegt"])
            self.assertEqual(len(x["gruende"]), 3)
            self.assertIsNone(x["parameter"])
        a = self.d["abgrenzung"]
        self.assertEqual(a["b1_luecke_minuten"]["basis"], 600)
        self.assertEqual(a["b1_luecke_minuten"]["laenger"], 0)
        self.assertIsNone(a["b1_luecke_minuten"]["fehlend"])
        self.assertIsNone(a["anteil_ausserhalb_gemeinsamer_unterstuetzung"])
        self.assertIsNone(a["effekt_je_stunde"])

    def test_e4_und_p10(self):
        with patch.object(f3.e4, "pruefe", return_value={"hochrechnung": True}):
            with self.assertRaises(ValueError):
                f3.abgrenzung()
        d = f3.plan("forschung/p10/matrix.json")
        next(x for x in d["tests"] if x["id"] == "TRANSFER")["toleranz"] = 0
        with patch.object(f3, "plan", return_value=d):
            with self.assertRaises(ValueError):
                f3.abgrenzung()

    def test_fassung(self):
        with self.assertRaises(ValueError):
            f3.lade("individuell.json")
        with patch.object(f3.Path, "read_bytes", return_value=b"{}"):
            with self.assertRaises(ValueError):
                f3.lade("pilot/f3/werte.json")

    def test_kein_import_von_wirkungen(self):
        for zweck in ("Simulation", "Stundeneffekt", "historisch"):
            with self.assertRaises(ValueError):
                f3.bericht(zweck)
        d = json.loads(json.dumps(self.d))
        self.assertEqual(f3.pruefe(d), self.d)
        d["q38"]["parameter"] = 0
        with self.assertRaises(ValueError):
            f3.pruefe(d)


if __name__ == "__main__":
    unittest.main()
