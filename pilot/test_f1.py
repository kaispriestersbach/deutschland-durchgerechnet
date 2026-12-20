"""Entwicklungsfall 2015. Keine historischen Individualdaten."""
from unittest import TestCase
from unittest.mock import patch

from pilot.f1 import pruefen as f


class Mindestlohn(TestCase):
    def setUp(self):
        self.plan = f.lese("pilot/f1/plan.json")
        self.vor = f.vorlauf(self.plan)
        self.kunst = f.pruefen()["kunstpanel"]

    def test_sperren(self):
        result = f.pruefen()
        self.assertFalse(result["freigabe"])
        self.assertEqual(result["Q25_roh"], {"euro_pro_stunde": 1.105, "leben_punkte": 0.15})
        self.assertIsNone(result["mikrodatenfassung"])
        self.assertIsNone(result["empirisch"])
        self.assertTrue(result["sperren"])
        self.assertIsNone(self.kunst["druck"])
        self.assertIsNone(self.kunst["arbeitszufriedenheit"])
        self.assertTrue(all(k["parameter"] is None for k in result["studien"].values()))
        self.assertEqual(result["literatur_sensitivitaet"], {
            "Q25_mit_abgaengen_minus_hauptmodell_sd": -0.018,
            "Q26_fern_minus_hauptmodell_lohn_punkte": -0.006,
            "Q26_fern_minus_hauptmodell_arbeit_punkte": 0.027})

    def test_dateibindung(self):
        for pfad in f.STAND:
            with self.subTest(pfad=pfad), patch.dict(f.STAND, {pfad: "0" * 64}):
                with self.assertRaises(ValueError):
                    f.pruefen()

    def test_grenzen_und_ausnahmen(self):
        for satz, arm in [(None, "offen"), (849, "betroffen"), (850, "vergleich"),
                          (934, "vergleich"), (935, "ausserhalb")]:
            self.assertEqual(f.gruppe(satz, "regel", [100, 110]), arm)
        for wert in ("offen", "ausgenommen", "sonderpfad"):
            self.assertEqual(f.gruppe(840, wert, [100, 110]), wert)
        self.assertEqual(f.gruppe(892, "regel", [100, 105]), "vergleich")
        self.assertEqual(f.gruppe(893, "regel", [100, 105]), "ausserhalb")
        self.assertEqual(f.gruppe(935, "regel", [110, 120]), "vergleich")
        self.assertEqual(f.gruppe(1020, "regel", [110, 120]), "ausserhalb")
        self.assertEqual(self.kunst["anzahl"]["betroffen"], 4)

    def test_zukunft_bleibt_getrennt(self):
        for fehler in ("2016-01", "2022-10"):
            with self.subTest(datum=fehler), self.assertRaises(ValueError):
                f.zuteilen(self.plan, {**self.vor, fehler: {}})
        del self.vor["2012-11"]["S1"]
        with self.assertRaises(ValueError):
            f.zuteilen(self.plan, self.vor)

    def test_placebo_und_drift(self):
        stabil, drift = (self.kunst["vortrends"][k] for k in ("stabil", "drift"))
        self.assertEqual(set(stabil["monate"]["cent"].values()), {0})
        self.assertEqual(stabil["placebo"]["cent"], 0)
        self.assertEqual(drift["placebo"]["cent"], 500)
        self.assertEqual(drift["monate"]["cent"]["2013-10"], 1100)
        self.vor["2013-10"]["N1"] = f.monat(890, 100, 6)
        self.assertEqual(f.zuteilen(self.plan, self.vor, placebo=True)["N1"], "betroffen")
        self.assertEqual(f.zuteilen(self.plan, self.vor)["N1"], "vergleich")

    def test_abgang_und_fehlend(self):
        self.assertEqual(self.kunst["abgaenge"], ["N2"])
        self.assertEqual(self.kunst["l1_cent"], -20937.5)
        self.assertEqual(self.kunst["stunden"], -28.75)
        self.assertEqual(self.kunst["s1_punkte"], 0.25)
        self.assertAlmostEqual(self.kunst["nur_verbleibende"]["cent"], -2750 / 3)
        self.assertEqual(self.kunst["alternativ_kein_abgang_cent"], 312.5)
        self.assertIsNone(self.kunst["fehlender_verlauf_cent"])
        self.assertEqual(self.kunst["ausfallannahme_cent"]["83750"], 0)
        self.assertIsNone(f.monat(None, 0, 4)["cent_pro_stunde"])

    def test_ausstrahlung_und_gruppenwechsel(self):
        for band, diff in [("nah", -1000), ("eng", -2000), ("fern", 0)]:
            row = self.kunst["band_cent"][band]
            self.assertEqual(row["mit_ausstrahlung"] - row["basis"], diff)
        self.assertEqual(self.kunst["lohnsprung_cent"]["wechsel"], ["S2"])
        self.assertAlmostEqual(self.kunst["lohnsprung_cent"]["drei_monate"], -73750 / 3)

    def test_leere_zelle_und_personenverlust(self):
        b = self.vor["2013-10"]
        arm = f.zuteilen(self.plan, self.vor)
        self.assertEqual(f.kontrast(arm, b, b), 0)
        with self.assertRaises(ValueError):
            f.kontrast(arm, b, {})
        arm.update(S3="offen", S4="offen")
        self.assertIsNone(f.kontrast(arm, b, b))

    def test_ungueltige_werte(self):
        for werte in [(800, 0, 4), (None, 100, 4), (800, None, 4), (-1, 100, 4),
                      (800, True, 4), (800, -1, 4), (800, 100, 11)]:
            with self.subTest(werte=werte), self.assertRaises(ValueError):
                f.monat(*werte)
