"""Centgenaue Kunstkonten ohne historische Verhaltensdaten."""
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import resilienz as r


def reihe(*betraege):
    werte = list(betraege)+[100]*(len(r.l.MONATE)-len(betraege))
    return [dict(monat=m, bedarf_cent=100, warm_cent=40,
                 verfuegbar_cent=x, rueckzahlung_cent=max(0, -x))
            for m, x in zip(r.l.MONATE, werte)]


class Resilienz(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fall = r.l.beispiele()["alleinerziehend"]["verzoegert"]["monate"]

    def test_auszahlung_folgt_engpass(self):
        a, b, c = r.konto(self.fall, r.VARIANTEN["kredit"])[:3]
        self.assertEqual(a["ruecklage_cent"], 7533)
        self.assertEqual(b["aufnahme_cent"], 30000)
        self.assertEqual(b["miete_neu_cent"], 4934)
        self.assertEqual(c["miete_nach_cent"], 4934)
        self.assertEqual(c["tilgung_cent"], 30000)
        self.assertEqual(c["ruecklage_cent"], 128000)
        self.assertEqual(c["rueckstand_cent"]+c["kredit_cent"], 0)

    def test_verzicht_ist_keine_schuld(self):
        z = r.konto(self.fall, r.VARIANTEN["miete_zuerst"])
        self.assertEqual(z[1]["verzicht_cent"], 4934)
        self.assertEqual(z[1]["konsum_cent"], 72730)
        self.assertEqual(z[2]["ruecklage_cent"], 132934)
        self.assertEqual(r.bilanz(z).rueckstand_monate, 0)
        self.assertEqual(r.bilanz(z).verzicht_monate, 1)

    def test_negative_mittel_und_tilgungsreihenfolge(self):
        z = r.konto(reihe(-60, 109, 111, 130, 131), r.Mittel(20, 30, False))
        self.assertEqual(z[0]["erstattung_neu_cent"], 10)
        self.assertEqual(z[0]["miete_neu_cent"], 40)
        self.assertEqual(z[0]["verzicht_cent"], 60)
        self.assertEqual([x["rueckstand_cent"] for x in z[:5]], [50, 41, 30, 0, 0])
        self.assertEqual([x["erstattungsrest_cent"] for x in z[:3]], [10, 1, 0])
        self.assertEqual(z[4]["tilgung_cent"], 30)
        self.assertEqual(z[4]["ruecklage_cent"], 1)
        self.assertEqual(r.bilanz(z).rueckstand_monate, 3)

    def test_erneute_kreditaufnahme_und_ende(self):
        z = r.konto(reihe(0, 165, 0), r.Mittel(0, 50, True))
        self.assertEqual([x["aufnahme_cent"] for x in z[:3]], [50, 0, 50])
        self.assertEqual(r.bilanz(z).kredit_ende_cent, 50)
        self.assertEqual(z[2]["verzicht_cent"], 35)
        self.assertEqual(r.bilanz(z).kredit_spitze_cent, 50)

    def test_kassenfluss_je_monat(self):
        for mittel in r.VARIANTEN.values():
            start = mittel.start_cent
            for z in r.konto(self.fall, mittel):
                quellen = start+z["verfuegbar_cent"]+z["erstattung_neu_cent"]+z["aufnahme_cent"]
                verwendung = (z["konsum_cent"]+z["warm_cent"]-z["miete_neu_cent"]
                              +z["miete_nach_cent"]+z["erstattung_nach_cent"]
                              +z["tilgung_cent"]+z["ruecklage_cent"])
                self.assertEqual(quellen, verwendung)
                start = z["ruecklage_cent"]

    def test_kreditrahmen_und_ein_cent(self):
        grenze = r.dynamik.reserve(self.fall, 100)
        for start in (0, 50000):
            for miete in (True, False):
                for fehlt in (0, 1):
                    mittel = r.Mittel(start, grenze-start-fehlt, miete)
                    self.assertEqual(r.bilanz(r.konto(self.fall, mittel)).belastet, fehlt)

    def test_spaetere_mittel_aendern_vormonate_nicht(self):
        m = r.VARIANTEN["kredit"]
        self.assertEqual(r.konto(reihe(0, 0, 500000), m)[:2], r.konto(reihe(0, 0), m)[:2])

    def test_fehler_stoppen_rechnung(self):
        for m in (r.Mittel(-1, 0, False), r.Mittel(0, True, True), r.Mittel(0, 0, 1)):
            with self.assertRaises(ValueError):
                r.konto(reihe(), m)
        for fehler in (dict(warm_cent=101), dict(verfuegbar_cent=-1),
                       dict(bedarf_cent=100.0), dict(monat="2015-02")):
            z = reihe()
            z[0].update(fehler)
            with self.assertRaises(ValueError):
                r.konto(z, r.VARIANTEN["null"])
        with self.assertRaises(ValueError):
            r.versuch(2, 1)

    def test_gepaarte_auswertung(self):
        d = r.versuch(2, 2)
        self.assertFalse(d["freigabe"])
        self.assertIsNone(d["empirisch"])
        self.assertIsNone(d["lebenszufriedenheit"])
        n = d["panel"]["n"]
        self.assertEqual(n, 192)
        for regel, werte in d["panel"]["vergleich"].items():
            for p in ("anhebung", "beides"):
                a, b, c, e = [werte[v][p]["belastet"] for v in r.VARIANTEN]
                self.assertEqual(c, e)
                self.assertGreaterEqual(a["mit"], b["mit"])
                self.assertGreaterEqual(b["mit"], c["mit"])
                self.assertEqual(sum(c["anzahl"].values()), n)
                self.assertAlmostEqual(c["delta"]*n, c["anzahl"]["mehr"]-c["anzahl"]["weniger"])
                if regel == "sofort":
                    self.assertEqual(a["mit"], 0)
