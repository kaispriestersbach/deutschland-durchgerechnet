"""Verfahrenstests mit künstlichen Entgelten. Keine Bescheidprüfung."""
from collections import Counter
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import leistungsverlauf as l


class Leistungsmonat(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.beispiele = l.beispiele()
        cls.fall = cls.beispiele["alleinerziehend"]
        cls.konten = [l.soziales.abrechnung("ein_elternteil", m, (90000,), "guenstig")
                      for m in l.MONATE]

    def test_journal_schliesst_je_monat_und_leistung(self):
        for v in [s for b in self.beispiele.values() for s in b.values()]:
            soll, ist = Counter(), Counter()
            for p in v["journal"]:
                self.assertLessEqual(p["leistungsmonat"], p["zahlmonat"])
                soll[p["leistungsmonat"], p["leistung"]] += p["betrag_cent"]
                ist[p["zahlmonat"]] += p["betrag_cent"]
            saldo = 0
            for z in v["monate"]:
                m = z["monat"]
                for art in l.DAUER:
                    self.assertEqual(soll[m, art], z["leistungen"][art]["bewilligt_cent"])
                self.assertEqual(ist[m], z["verfuegbar_cent"]-z["netto_cent"]-z["kindergeld_cent"])
                self.assertEqual(z["budget_cent"], z["verfuegbar_cent"]-z["warm_cent"])
                saldo += z["anspruch_cent"]-z["nicht_beantragt_cent"]-ist[m]
                self.assertEqual(saldo, z["offen_cent"]-z["schuld_cent"])

    def test_auszahlung_nach_monatswechsel(self):
        z = self.fall["verzoegert"]["monate"]
        self.assertEqual([x["luecke_cent"] for x in z[:3]], [42467, 42467, 0])
        self.assertEqual(z[2]["nachzahlung_cent"], 136934)
        self.assertEqual(z[3]["schuld_cent"], 34182)
        self.assertEqual(z[4]["rueckzahlung_cent"], 34182)
        self.assertEqual(z[5]["offen_cent"], z[6]["nachzahlung_cent"])
        self.assertEqual(z[6]["leistungen"]["alg2"]["antrag"], "folge")
        self.assertEqual(z[9]["kindergeld_cent"], 22000)
        self.assertEqual(z[-1]["offen_cent"], 28100)
        self.assertEqual([p["betrag_cent"] for p in self.fall["verzoegert"]["journal"]
                          if p["zahlmonat"] == "2016-03"], [14100, 14000])

    def test_zugang_und_unabhaengige_laufzeiten(self):
        for art, dauer in l.DAUER.items():
            f = list(l.buchungen([100]*13, art, l.REGELN["verzoegert"], 0))
            self.assertEqual([i for i, t in enumerate(f) if t[1]], list(range(0, 13, dauer)))
            for phase in range(12):
                f = list(l.buchungen([100]*13, art, l.REGELN["bestand"], 0, phase))
                self.assertEqual(f[0], ("laufend", None, 100, ((0, 100),)))
                self.assertEqual(f[dauer-phase % dauer][:2], ("ausstehend", "folge"))

    def test_keine_nachzahlung_fuer_luecke_vor_dem_antrag(self):
        v = self.fall["spaet"]
        self.assertEqual(v["monate"][0]["nicht_beantragt_cent"], 68467)
        self.assertEqual(v["monate"][0]["offen_cent"], 0)
        self.assertEqual(v["monate"][1]["leistungen"]["alg2"]["antrag"], "erst")
        self.assertNotIn("2015-01", {p["leistungsmonat"] for p in v["journal"]})

    def test_kurzer_bezug_und_neuantrag(self):
        f = list(l.buchungen([100, 0, 200], "alg2", l.REGELN["verzoegert"], 0))
        self.assertEqual(f[0], ("ausstehend", "erst", 100, ((2, 100),)))
        self.assertEqual(f[1][2], 0)
        self.assertEqual(f[2], ("ausstehend", "erst", 200, ((4, 200),)))

    def test_quoten_gemeinsamer_zugang(self):
        for schwelle in range(1000):
            wg, kiz = [next(l.buchungen([1100], art, l.REGELN["quoten"], schwelle))[2]
                       for art in ("wohngeld", "kinderzuschlag")]
            self.assertEqual(bool(kiz), schwelle < 118)
            self.assertEqual(bool(wg), schwelle < 134)

    def test_grenzfaelle_sofort_kein_letzte_schuld(self):
        konten = self.konten[:-1]+[l.soziales.abrechnung(
            "ein_elternteil", l.MONATE[-1], (130000,), "guenstig")]
        for variante in ("sofort", "kein"):
            v = l.verlauf(konten, variante)
            for k, z in zip(konten, v["monate"]):
                soll = k.verfuegbar if variante == "sofort" else k.netto+k.kindergeld
                self.assertEqual(z["verfuegbar_cent"], soll)
        v = l.verlauf(konten, "bestand", phase=3)
        self.assertGreater(v["monate"][-1]["schuld_cent"], 0)
        self.assertEqual(-v["journal"][-1]["betrag_cent"], v["monate"][-1]["schuld_cent"])

    def test_keine_zukunftsinformation(self):
        v = l.verlauf(self.konten, "verzoegert")
        self.assertEqual(self.fall["verzoegert"]["monate"][:3], v["monate"][:3])

    def test_reserve_ist_groesstes_kumuliertes_defizit(self):
        v = self.fall["verzoegert"]
        self.assertEqual(l.bilanz(v)["reserve_cent"], 84934)
        for wert in (50000, 50001):
            reihe = [dict(z, bedarf_cent=wert if i == 0 else 0, verfuegbar_cent=0)
                     for i, z in enumerate(v["monate"])]
            self.assertEqual(l.bilanz(dict(monate=reihe))["reserve_500_fehlt"], int(wert > 50000))

    def test_operativer_versuch(self):
        d = l.versuch(2, 2)
        self.assertFalse(d["freigabe"])
        self.assertIsNone(d["empirisch"])
        self.assertEqual(d["panel"]["n"], 192)
        for p in l.soziales.PFADE:
            s = d["panel"]["mittel"]["sofort"][p]
            for z in d["panel"]["mittel"].values():
                r = z[p]
                self.assertAlmostEqual(r["budget_cent"]+r["nicht_beantragt_cent"]+
                                       r["offen_cent"]-r["schuld_cent"], s["budget_cent"])

    def test_fehler_stoppen_rechnung(self):
        for k in (self.konten[:-1], [None]*13,
                  [self.konten[0]._replace(wohngeld=1, verfuegbar=self.konten[0].verfuegbar+1)]*13):
            with self.assertRaises(ValueError):
                l.verlauf(k, "sofort")
        for args in (("kein", 1000), ("sofort", True), ("bestand", 3, 12), ("falsch", 0)):
            with self.assertRaises(ValueError):
                l.verlauf(self.konten, *args)
