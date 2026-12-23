import csv
from io import StringIO
import unittest

from programmauftrag.r2.abgleich.tarife import konto, ZEW
from programmauftrag.r2.abgleich.transfers import Haushalt, bedarf
from programmauftrag.r2.abgleich.wohnen import auswahl, wohngeld, zuschlag
from programmauftrag.r2.familien import empirisch as e, pruefen as pr


class Fallanalyse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tab = pr.tabellen()

    def test_pfad_und_konten(self):
        self.assertEqual(len(self.tab["faelle"]), 175)
        for z in self.tab["faelle"]:
            for prefix, start in (("Schritt_", z["Bisher"]), ("Delta_", 0)):
                self.assertAlmostEqual(start+sum(v for k, v in z.items() if k.startswith(prefix)), z["Pfad"])
            if not z["Eineltern"]:
                self.assertEqual(z["Schritt_Vorschuss"], 0)
                self.assertEqual(z["Schritt_Freibetrag"], 0)
            if z["Ziel"] is None:
                self.assertIsNone(z["Rest"])
                self.assertIsNone(z["Vorzeichenwechsel"])

    def test_auswahl(self):
        b = self.tab["bilanz"][0]
        self.assertEqual((b["N"], b["Leer"], b["Besser"], b["Schlechter"]), (168, 7, 38, 20))
        self.assertEqual(len(self.tab["auffaellig"]), 21)
        self.assertTrue(all(z["Offen"] for z in self.tab["auffaellig"]))

    def test_mechanismen(self):
        x = {(z["Abb"], z["Partei"], z["Brutto"]): z for z in self.tab["faelle"]}
        z = x["35", "linke", 60000]
        self.assertEqual((z["Delta_Kindergeld"], z["Delta_UV"], z["Rest"]), (3096, -3096, 37))
        z = x["37", "gruene", 60000]
        self.assertAlmostEqual(z["Rest"]+z["Standardentzug"], -17)
        self.assertEqual(x["37", "fdp", 40000]["Schritt_Bedarf"], -984)

    def test_steuer_und_bedarf(self):
        args = (8000000, 0, 1, 1, "", ZEW)
        self.assertEqual(konto(*args, halb=True)["Kindergeld"], konto(*args)["Kindergeld"])
        with self.assertRaises(ValueError):
            konto(8000000, 0, 2, 1, "", ZEW, halb=True)
        self.assertEqual(bedarf(Haushalt(2, (5, 6, 14), 0), abgesenkt=True), 212900)

    def test_kinder_einzeln(self):
        h = Haushalt(2, (7, 9), 82000)
        self.assertEqual(zuschlag(h, 90000, 0, 0, 29200, (80000, 0)), 29200)
        with self.assertRaises(ValueError):
            zuschlag(h, 90000, 0, 0, 29200, (80000,))
        self.assertEqual(auswahl(32000, 20000, 12000), (0, 20000, 12000))
        self.assertEqual(auswahl(32001, 20000, 12000), (32001, 0, 0))

    def test_mietstufen(self):
        x = [wohngeld(2, 100000, 90000, ZEW, stufe=i) for i in range(1, 8)]
        self.assertEqual(len(set(x)), 7)
        self.assertEqual(x, sorted(x))
        with self.assertRaises(ValueError):
            wohngeld(2, 100000, 90000, ZEW, stufe=0)

    def test_ifo(self):
        self.assertEqual(len(self.tab["ifo"]), 49)
        for z in self.tab["ifo"]:
            if z["Typ"] == "AE3":
                self.assertIsNone(z["Rest"])
                self.assertEqual(z["N_eng"], 0)
            else:
                self.assertAlmostEqual(sum(z[t] for t in ("Fest", "Auswahl", "BG", "Leistungswahl")),
                                       z["ifo_EUR"]+z["Rest"])


class Datenprobe(unittest.TestCase):
    def probe(self, studie, grenzen=False):
        with (pr.ORT/pr.PROBEN[studie][0]).open(encoding="utf-8") as f:
            status, tab = e.auswerten(f, studie, grenzen)
        return status, {(z["Variante"], z["Leistung"]): z for z in tab if z["Typ"] == "Alle"}

    def test_gewicht(self):
        _, t = self.probe("PASS18")
        z = t[e.PROBEN[0], "BG"]
        self.assertEqual((z["N"], z["N_eff"], z["Bias_EUR"]), (2, 1.6, 59.25))
        self.assertEqual(z["Beide_pct"], 100)
        for v in e.PROBEN[1:]:
            self.assertEqual(t[v, "BG"]["N"], 1)

    def test_fehlwerte(self):
        _, t = self.probe("SOEP41")
        for key in ("Summe", "KiZ"):
            z = t[e.PROBEN[0], key]
            self.assertEqual((z["Beobachtet"], z["Gewicht_bekannt_pct"]), (1, 33.3333))
        self.assertEqual(t[e.PROBEN[0], "BG"]["Beobachtet"], 2)
        _, g = self.probe("SOEP41", True)
        self.assertEqual(g["Offen streng · Beobachtete Stufe", "Summe"]["Modell_EUR"], 0)
        self.assertGreater(g["Offen günstig · Beobachtete Stufe", "Summe"]["Modell_EUR"], 0)
        self.assertEqual(t, {k: g[k] for k in t})

    def test_schutz(self):
        daten = (pr.ORT/"pass_probe.csv").read_text(encoding="utf-8")
        for falsch in (daten+daten.splitlines()[1], daten.replace(";P1;", "; ;"),
                       daten.replace(";1;einfach", ";nan;einfach"), daten.replace("187;", "-1;"),
                       daten.replace("PASS18", "SOEP41"), daten.replace("BG;", "X;")):
            with self.assertRaises(ValueError):
                e.auswerten(StringIO(falsch), "PASS18")
        z = next(csv.DictReader(StringIO(daten), delimiter=";"))
        self.assertEqual(e.prognose(z, 3), e.prognose(dict(z, BG="", WG="999", KiZ="100"), 3))

    def test_bezugsadapter(self):
        for studie, variablen in e.BEZUG.items():
            codes = dict.fromkeys(e.ZIELE, ("1", "2"))
            z = {}
            for key, paar in zip(e.ZIELE, (("1", "110"), ("2", "-2"), ("1", "-1"))):
                z.update(zip(variablen[key], paar))
            self.assertEqual(e.zahlungen(z, studie, codes), dict(BG="110", WG="0", KiZ=""))
            z[variablen["BG"][0]] = "2"
            with self.assertRaises(ValueError):
                e.zahlungen(z, studie, codes)
