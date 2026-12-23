"""Handrechnungen, Fallgrenzen und Erhaltungsgleichungen für #81."""
import unittest
from decimal import Decimal
from programmauftrag.r2.erbe import Erwerb, berechnen, klasse
from programmauftrag.r2.modell import Modell, eigentum, grundzahlung, rechnen
from programmauftrag.r2.pruefen import gruppen, raenge
from programmauftrag.r2.tarife import grund, konsum, steuer, tarif, vermoegen


class R2(unittest.TestCase):
    def test_referenz_vor_erster_buchung(self):
        from unittest.mock import patch
        v = "Kein Antrag H1"
        ref = rechnen(self.m, v=v)
        reform = rechnen(self.m, "gruene", v, ref)
        self.assertEqual(reform[2026].hh["H1"]["Rest"]-ref[2026].hh["H1"]["Rest"], 154700)
        fremd = Modell()
        fremd.f["H11"]["Zins"] = 3000
        falsch = [self.ref, reform, rechnen(fremd, v=v), {2026: ref[2026]},
                  {**ref, 2029: ref[2028]}, {**ref, 2029: reform[2029]}]
        with patch("programmauftrag.r2.modell.Journal") as journal:
            for nr, basis in enumerate(falsch):
                with self.subTest(nr=nr), self.assertRaisesRegex(ValueError, "Referenz"):
                    rechnen(self.m, "gruene", v, basis)
            journal.assert_not_called()

    @classmethod
    def setUpClass(cls):
        cls.m = Modell()
        cls.w = cls.m.w
        cls.ref = rechnen(cls.m)

    def lauf(self, p, v="Direkt"):
        ref = self.ref if v == "Direkt" else rechnen(self.m, v=v)
        return rechnen(self.m, p, v, ref)

    def test_tarifzonen(self):
        for x, soll in [(12348, 0), (12355, 0), (12356, 1), (17799, 1034), (17800, 1035),
                        (69878, 18213), (69879, 18213), (277825, 105550), (277826, 105551)]:
            self.assertEqual(grund(x), soll)
        self.assertEqual(tarif(1500000, "afd", self.w), 0)
        self.assertEqual(tarif(1680000, "linke", self.w), 0)
        for x, grenz in [(85000, 53), (250000, 60), (1000000, 75)]:
            self.assertEqual(tarif(100*(x+100), "linke", self.w)-tarif(100*x, "linke", self.w), 100*grenz)

    def test_kein_zweimaliger_kapitalabzug(self):
        h = self.ref[2026].hh["H11"]
        self.assertEqual(h["Kapitalsteuer"], 299000*25)
        b = self.lauf("spd")[2026].hh["H11"]
        self.assertEqual(b["Kapitalsteuer"], 0)
        self.assertEqual(b["ESt"], grund(54000-1230+299000)*100)

    def test_bsw_nebeneinkommen(self):
        h = dict(Lohn=0, Rente=2400000, Kapital=0)
        f = self.m.f["H9"]
        self.assertEqual(sum(steuer(h, f, "bsw", self.w)), 0)
        self.assertGreater(sum(steuer(dict(h, Kapital=100), f, "bsw", self.w)), 0)

    def test_preis_und_betrieb(self):
        self.assertEqual(konsum(11900, 19, 7, 10000), (10700, 700, 10000))
        self.assertEqual(konsum(10700, 7, 0, 0), (10700, 0, 10700))
        self.assertEqual(self.lauf("union", "Gastro schon 7 %")[2026].hh["H7"]["Preisvorteil"], 0)
        self.assertEqual(self.lauf("union", "Gastro schon 7 %")[2026].hh["H8"]["Preisvorteil"], 0)
        t = self.lauf("spd", "Keine Weitergabe")[2026]
        self.assertGreater(t.journal.saldo["B1"], self.ref[2026].journal.saldo["B1"])

    def test_grenze_entzug_und_schonvermoegen(self):
        def probe(x, mittel=1500000):
            return grundzahlung(120000, x, 0, 0, mittel, 1500000)
        self.assertEqual([probe(x) for x in (199900, 200000, 200100)], [60, 0, 0])
        self.assertEqual((probe(0), probe(0, 1500001)), (120000, 0))
        self.assertEqual(self.ref[2026].hh["H1"]["Mehrnetto"], 12000-1200-7200-2100)

    def test_antrag_und_wartezeit(self):
        a = self.ref[2026].hh
        self.assertEqual((a["H3"]["Ausfallmonate"], a["H3"]["Bezug"]), (2, 710000))
        self.assertEqual(self.ref[2027].hh["H3"]["Ausfallmonate"], 0)
        self.assertEqual((a["H12"]["Anspruch"], a["H12"]["Bezug"]), (492000, 0))
        self.assertEqual(self.lauf("linke", "Vollbezug")[2026].hh["H12"]["Bezug"], 672000)

    def test_vorschuss_und_anrechnung(self):
        z = self.lauf("gruene")[2026].hh["H1"]
        b = self.ref[2026].hh["H1"]
        self.assertEqual(z["Vorschuss"]-b["Vorschuss"], 150000)
        self.assertEqual(z["Bezug"]-b["Bezug"], -150000)
        self.assertEqual(z["Netto"]-b["Netto"], 4700)

    def test_zugang_oder_sanktion(self):
        z = self.lauf("union", "Arbeitsverweigerung")[2026].hh
        self.assertEqual((z["H7"]["Anspruch"], z["H7"]["Bezug"]), (1440000, 0))
        self.assertEqual(z["H12"]["Bezug"], 492000)  # angenommene Ausnahme
        a = self.lauf("afd", "Zugang 10 Jahre")
        self.assertEqual([a[j].hh["H7"]["Anspruch"] for j in (2026, 2027)], [1440000, 0])
        self.assertEqual(self.lauf("afd", "Zugang 9 Jahre")[2026].hh["H7"]["Anspruch"], 0)

    def test_eigentum(self):
        self.assertEqual(self.m.bestand["H4"], (200000000, 11800000000))
        with self.assertRaises(ValueError):
            eigentum("A", {"A": {"B": 10000}, "B": {"A": 10000}}, {})
        self.assertEqual(vermoegen(100000000, 500000000, "linke", self.w), 0)

    def test_ruhende_steuer_und_extremfall(self):
        self.assertEqual(vermoegen(12000000000, 0, "", self.w), 0)
        self.assertEqual(vermoegen(12000000000, 0, "bsw", self.w), 75000000+40000000)
        self.assertEqual(vermoegen(12000000000, 0, "bsw", self.w, True), 240000000)
        self.assertEqual(vermoegen(12000000000, 0, "bsw", self.w, False, 2000), 71000000)
        self.assertGreater(self.lauf("linke")[2026].kasse["H9"]["Fehlbetrag"], 0)

    def test_erwerbsgrenze_und_haerteausgleich(self):
        self.assertEqual(klasse(75000, True), 525000)
        self.assertEqual(klasse(75100, True), 530000)
        self.assertEqual(klasse(580000, False), 17400000)

    def test_zusammenrechnung(self):
        def fall(p="", **kw):
            return berechnen(Erwerb("Probe", "H2", 300000, **kw), p, self.w)["Steuerschuld"]
        self.assertEqual(fall(vorher=300000), 2200000)
        self.assertEqual(fall(vorher=600000), 7500000-2200000)
        self.assertEqual(fall(vorher=300000, gleicher_geber=False), 0)
        self.assertEqual(fall(vorher=300000, abstand=11), 0)
        self.assertEqual(fall("gruene", vorher=300000, abstand=11), 2200000)

    def test_stundung_und_schenkung(self):
        e = Erwerb("Probe", "H2", 600000)
        a = berechnen(e, "linke", self.w)
        self.assertEqual(a["Steuerschuld"], 3840000)
        self.assertEqual(a["Erste_Zahlung"], 192000)
        self.assertEqual(a["Forderung_Länder"], 3648000)
        self.assertEqual(berechnen(e, "afd", self.w)["Steuerschuld"], 0)
        g = Erwerb("Gabe", "H2", 600000, "Schenkung")
        self.assertEqual(berechnen(g, "afd", self.w)["Steuerschuld"], 2200000)

    def test_finanzierungswechsel_und_folgekosten(self):
        b = self.ref[2026].hh["H1"]["Rest"]
        self.assertGreater(self.lauf("fdp")[2026].hh["H1"]["Rest"], b)
        self.assertLess(self.lauf("fdp", "Steuer")[2026].hh["H1"]["Rest"], b)
        a = self.lauf("fdp", "Kredit")
        self.assertEqual(a[2026].staat["Neu"], a[2026].staat["Bedarf"])
        self.assertGreater(a[2027].staat["Schuldendienst"], 0)
        self.assertGreater(a[2029].staat["Tilgung_später"], 0)

    def test_feste_raenge_getrennte_anteile(self):
        b = self.ref[2026]
        r = raenge(self.m, b)
        self.assertEqual((r["H8"]["Einkommen"], r["H8"]["Vermögen"]), ("oben", "unten"))
        self.assertEqual((r["H9"]["Einkommen"], r["H9"]["Vermögen"]), ("unten", "oben"))
        a = self.lauf("linke")[2026]
        delta = {i: a.hh[i]["Rest"]-z["Rest"] for i, z in b.hh.items()}
        for ohne in (False, True):
            rows = list(gruppen(r, b, delta, ohne))
            for achse in (rows[:3], rows[3:]):
                for k in ("Anteil_Gewinn_pct", "Anteil_Verlust_pct"):
                    self.assertLessEqual(abs(sum(Decimal(z[k]) for z in achse)-100), Decimal("0.01"))
                self.assertEqual(sum(Decimal(z["Saldo"])*100 for z in achse),
                                 sum(delta.values())-(delta["H4"] if ohne else 0))
        self.assertEqual(next(gruppen(r, b, dict.fromkeys(delta, 0)))["Anteil_Gewinn_pct"], "")
