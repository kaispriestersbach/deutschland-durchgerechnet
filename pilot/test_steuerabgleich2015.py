"""Steuerzerlegung mit kleinen Handfällen und festen Kontrollwerten aus den JRC-Läufen."""
from decimal import Decimal as D
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import steuerabgleich as s


class Steuerpruefung(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.alle = s.b.panel()

    def test_jahresstand(self):
        for jahr, grenze in ((2015,8472), (2016,8652)):
            for stetig in (True, False):
                self.assertEqual(s.tarif(jahr, D(grenze), stetig), 0)
            self.assertEqual(s.tarif(jahr, D(grenze+1), False), 0)
            self.assertGreater(s.tarif(jahr, D(grenze+1), True), 0)
        # Alleinlebend, September 2015, 1.860 Euro. Anderer Stand ab Dezember.
        w, z = s.rechnung(self.alle[10101][1])
        self.assertEqual((w["monat"], w["jahresstand"], w["solibasis"]), (18383,18181,18118))
        self.assertEqual(z["tintapv_s"], D("283.371"))
        self.assertEqual(z["tintalp_s"], 0)

    def test_vorsorge(self):
        # Monatliche Abzüge bei 1.000 Euro 2016, Person mit Kind.
        self.assertEqual(s.vorsorge(2016, 100000, True, True),
                         12*(D("93.50")*D("0.64")+84+D("11.75")))
        # 12 % Mindestansatz für den zweiten Teilbetrag, plus RV.
        self.assertEqual(s.vorsorge(2016, 100000, True, False), 2159)

    def test_stufen_bei_paar(self):
        w, z = s.rechnung(self.alle[13445][1])
        self.assertEqual(tuple(w[k] for k in s.STUFEN),
                         (60665, 60665, 52160, 52562, 52738, 52743, 52743, 53633))
        self.assertEqual(z["tinit_s"], 0)
        self.assertEqual(z["tinjt_s"], z["ils_tax"])
        self.assertEqual(z["tintapv_s"], D("700.155"))

    def test_kindervergleich(self):
        w, z = s.rechnung(self.alle[12915][1])
        self.assertEqual(z["tintalp_s"], 159)
        self.assertEqual((w["stetig"], w["kindervergleich"], w["solibasis"]),
                         (54722, 54658, 55181))
        self.assertEqual(z["tinjt_s"], 0)

    def test_steueranteil_an_richtungswechsel(self):
        a, b = [s.rechnung(self.alle[i][1])[0] for i in (12741,12742)]
        self.assertEqual((a["monat"], b["monat"]), (10525,10733))
        self.assertEqual((a["solibasis"], b["solibasis"]), (10953,11202))
        self.assertEqual((b["monat"]-a["monat"])-(b["solibasis"]-a["solibasis"]), -41)

    def test_abgrenzung(self):
        f = self.alle[12741][1]
        for jobs in ((), (86000,90000), (85000,), (351000,)):
            with self.assertRaises(ValueError):
                s.rechnung(f._replace(jobs=jobs))
        with self.assertRaises(ValueError):
            s.rechnung(f._replace(monat=1))
        with self.assertRaises(ValueError):
            s.budget([], [{}])

    def test_zwischenwerte(self):
        teil = {10101:self.alle[10101][1]}
        _, soll = s.rechnung(teil[10101])
        r = dict(soll, idhh=10101, idperson=101011, yem=1860)
        self.assertFalse(s.kontrolliere(teil, [r])["ueber_toleranz"])
        self.assertEqual(s.kontrolliere(teil, [dict(r, tintalp_s=1)])["ueber_toleranz"],
                         ["tintalp_s"])
        for zeilen in ([], [r,r], [dict(r, yem=1500)], [dict(r, txc_s="NaN")], [{}]):
            with self.assertRaises(ValueError):
                s.kontrolliere(teil,zeilen)

    def test_alle_anker(self):
        raster = [s.rechnung(f)[0] for f in s.b.raster()]
        self.assertEqual(len(raster), 4240)
        self.assertEqual(sum(r["kindervergleich"] != r["stetig"] for r in raster), 30)
        self.assertEqual(sum(r["splitting"] != r["jahresstand"] for r in raster), 2072)
