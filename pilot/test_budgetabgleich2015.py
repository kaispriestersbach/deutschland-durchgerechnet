"""Offline-Prüfung mit künstlichen Referenzzeilen, ohne Aufruf der JRC-Engine."""
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import budgetabgleich as b


class Budgetabgleich(TestCase):
    def setUp(self):
        self.fall = b.Fall(2016, 7, "ein_elternteil", (171000,), 25000, 34000, 3)
        self.teil = {1: self.fall}
        self.zeilen = [{k: p.get(k, 0) for k in b.FELDER} for p in b.personen(self.teil)]
        # Beträge absichtlich auf zwei Personen verteilt.
        self.zeilen[0].update(ils_dispy=1270, ils_tax=100, ils_sicdy=350, ils_ben=10,
                             bunnc_s=10, temp_bhorent=250, temp_maxrent=340, temp_77_s=869.282)
        self.zeilen[1].update(ils_dispy=192, ils_ben=192, bch00_s=190, bsaot_s=2)

    def test_budget(self):
        s = b.summieren(self.teil, reversed(self.zeilen))[1]
        z = b.vergleich(1, "raster", self.fall, s)
        self.assertEqual(z["extern_cent"], 112200)
        self.assertEqual(z["extern_sgb"], 1200)
        self.assertEqual(z["projekt_cent"], 121582)
        self.assertEqual(z["diff_cent"], 9382)
        self.assertEqual(z["diff_cent"], z["diff_wohnvariante_cent"])
        self.assertEqual(z["rundungsrest_cent"], 0)
        self.assertEqual((z["pfad_projekt"], z["pfad_extern"]), ("KiZ", "SGB"))
        self.assertEqual(b.bilanz([z])["pfade"], {"KiZ / SGB": 1})
        self.assertEqual(b.pfad(0, 1000, 5000), "WG+KiZ")

    def test_sperren(self):
        a, k = self.zeilen
        for zeilen in ([a], [a, a, k], [a, {}], [dict(a, wert=0), k]):
            with self.assertRaises(ValueError):
                b.summieren(self.teil, zeilen)
        for feld in ("idhh", "idperson", "yem", "xhcrt", "xhc", "ils_dispy", "ils_tax",
                     "ils_ben", "bsaot_s", "bch00_s", "bho00_s"):
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                b.summieren(self.teil, [a, dict(k, **{feld: 1234})])
        for wert in ("", "NaN", "Infinity", -1, None):
            with self.subTest(wert=wert), self.assertRaises(ValueError):
                b.summieren(self.teil, [a, dict(k, ils_dispy=wert)])

    def test_rasterpruefung(self):
        s = b.summieren(self.teil, self.zeilen)[1]
        with self.assertRaises(ValueError):
            b.vergleich(1, "raster", self.fall, dict(s, temp_maxrent=Decimal(341)))
        z = b.vergleich(1, "raster", self.fall, s)
        with self.assertRaises(ValueError):
            b.kontrollieren(z, s, s)
        c = dict(s, temp_77_s=Decimal("966.242"))
        b.kontrollieren(z, s, c)
        self.assertEqual(z["obergrenze_kontrolle"], 96624)
        with self.assertRaises(ValueError):
            b.kontrollieren(z, s, dict(c, ils_tax=Decimal("100.01")))

    def test_cent(self):
        for wert, soll in (("4.005", 401), ("4.004999999999", 401), ("4.00499", 400)):
            self.assertEqual(b.cent(Decimal(wert)), soll)
        self.assertEqual(b.statistik([-100, 100, -101])["ueber_1_euro"], 1)

    def test_schritte(self):
        a = dict(id=1, **self.fall._asdict(), brutto=171000, projekt_cent=500, extern_cent=500)
        k = dict(a, id=2, brutto=172000, projekt_cent=600, extern_cent=400)
        p = b.schritte([a, dict(a, warm=40000), k])
        self.assertEqual(len(p), 1)
        self.assertTrue(p[0]["gegenlaeufig"])
        self.assertEqual(p[0]["diff_cent"], 200)
        self.assertFalse(b.schritte([a, dict(k, projekt_cent=500)])[0]["gegenlaeufig"])
        with self.assertRaises(ValueError):
            b.schritte([a, dict(k, brutto=173000)])

    def test_umfang(self):
        daten = b.panel()
        self.assertEqual(len(daten), 14240)
        self.assertEqual(len(set(b.raster())), 4240)
        self.assertEqual(daten[12736], ("raster", self.fall))
        self.assertEqual(sum(len(f.jobs)>1 for _, f in daten.values()), 1960)

    def test_veraenderte_referenz(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp)
            for jahr in b.HEIZUNG:
                for name in ("kontrolle", "extern"):
                    (pfad/f"{name}-{jahr}.tsv").write_text("a")
            daten = {1: ("raster", self.fall)}
            vorher = b.fingerabdruck(pfad, daten)
            (pfad/"extern-2015.tsv").write_text("b")
            self.assertNotEqual(vorher, b.fingerabdruck(pfad, daten))
