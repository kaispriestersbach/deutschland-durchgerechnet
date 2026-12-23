"""Fachliche und rechnerische Gegenproben der Ausgabenerweiterung."""
import unittest
from collections import defaultdict

from forschung.simulation.ausgaben.modell import ORT, anwenden, posten, register, zahlensuche
from forschung.simulation.finanzierung.pruefen import lesen
from forschung.simulation.modell import JAHRE, WEGE
from forschung.simulation.steuer.vergleich import PARTEIEN


def daten(name):
    return lesen(ORT/"ergebnisse"/(name+".csv"))


def betrag(p, name, jahr=2026, fall="ansatz"):
    return next(z["mehr"] for z in posten(p, jahr, fall) if z["posten"] == name)


class Ausgaben(unittest.TestCase):
    def test_suche_und_abdeckung(self):
        r = register()
        self.assertEqual(list(r.values()), daten("register"))
        self.assertEqual(list(zahlensuche(r)), daten("suche"))
        aktiv = {k for k, z in r.items() if z["status"] == "modell"}
        self.assertEqual(len(aktiv), 37)
        self.assertEqual({p for p, k in aktiv}, set(PARTEIEN))
        for jahr in JAHRE:
            self.assertEqual(aktiv, {(p, z["posten"]) for p in PARTEIEN for z in posten(p, jahr)})

    def test_keine_kapital_oder_doppelbuchungen(self):
        self.assertEqual(betrag("linke", "ktf"), 38.4)
        self.assertEqual(betrag("linke", "wohnen"), 16.5)
        self.assertEqual(sum(betrag("linke", "bildung", j, "weit") for j in JAHRE), 100.)
        self.assertAlmostEqual(betrag("union", "depot"), 1.1657412)
        self.assertFalse({"industrie", "sanierung", "fonds", "auto"} & {x["posten"] for x in daten("konten")})
        self.assertEqual(betrag("spd", "heim"), 2.)
        self.assertEqual(betrag("spd", "netz"), 0.)
        self.assertGreater(betrag("spd", "netz", 2027), 0.)

    def test_geburt_und_depot(self):
        self.assertAlmostEqual(betrag("afd", "baby"), 512971*600/1e9)
        self.assertAlmostEqual(betrag("afd", "baby", 2029), 7*betrag("afd", "baby"))
        for z in daten("konten"):
            if z["posten"] == "geburt":
                self.assertAlmostEqual(float(z["mehr"])+float(z["neu_gestundet"]), 13.08482)
        hh = [dict(w=1., babyzahl=0), dict(w=1., babyzahl=1)]
        alt = dict(staat={}, ausland=0., geld=[0., 0.], budget=[0., 0.])
        e = anwenden(hh, alt, posten("afd", 2026))
        self.assertAlmostEqual(e["geld"][1], 6542.41)
        self.assertEqual(e["geld"][0], 0.)
        self.assertEqual(alt["geld"], [0., 0.])
        self.assertEqual(alt["staat"], {})
        with self.assertRaises(ValueError):
            anwenden(hh, alt, posten("afd", 2026)*2)

    def test_ausgaben_und_gegenkonten(self):
        mehr = defaultdict(float)
        for z in daten("konten"):
            mehr[z["partei"], z["jahr"], z["fall"]] += float(z["mehr"])
        for z in daten("jahre"):
            self.assertAlmostEqual(float(z["direkt_alt"])-float(z["direkt"]), float(z["mehr"]), delta=2e-6)
            total = sum(float(z[k]) for k in ("haushalte", "betriebe", "ausland", "sonstige", "saldo", "zins"))
            self.assertAlmostEqual(total, 0., delta=4e-6)
        schuld = defaultdict(float)
        for z in daten("proben"):
            p, j, f, w = z["partei"], z["jahr"], z["fall"], z["weg"]
            self.assertAlmostEqual(mehr[p, j, f], float(z["mehr"]), delta=6e-6)
            self.assertAlmostEqual(float(z["zins"]), .01*schuld[p, f, w], delta=2e-6)
            schuld[p, f, w] -= float(z["saldo"])
            self.assertAlmostEqual(float(z["schuld"]), schuld[p, f, w], delta=3e-6)

    def test_alte_rechnung_und_varianten(self):
        rows = {(z["partei"], z["jahr"], z["weg"], z["fall"]): z for z in daten("proben")}
        self.assertEqual(len(rows), 480)
        for z in lesen(ORT.parent/"deckung/ergebnisse/jahre.csv"):
            key = z["partei"], z["jahr"], z["weg"]
            for k in ("nach", "direkt", "umlage", "schuld"):
                self.assertEqual(float(z[k]), float(rows[key+("null",)][k]))
            a, b, c = [float(rows[key+(f,)]["mehr"]) for f in ("eng", "ansatz", "weit")]
            self.assertTrue(0 <= a <= b <= c)
            if key[0] in ("gruene", "fdp"):
                self.assertAlmostEqual(float(rows[key+("nato",)]["mehr"])-b,
                                       5.0279781*(int(key[1])-2025), delta=2e-6)
        werte = {(z["partei"], z["jahr"], z["gruppe"]): z for z in daten("wechsel") if z["fall"] == "ansatz"}
        self.assertEqual(len(werte), 7*4*26)
        for z in daten("gruppen"):
            self.assertIn(z["weg"], WEGE)
            self.assertEqual(z["nach"], werte[z["partei"], z["jahr"], z["gruppe"]][z["weg"]])
