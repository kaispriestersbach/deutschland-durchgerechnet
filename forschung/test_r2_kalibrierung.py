"""R2 · Gewichte, Quellenabgleich und Verwechslungsproben."""
from math import fsum
import unittest

from programmauftrag.r2.modell import Modell, PARTEIEN, rechnen
from programmauftrag.r2.kalibrierung import proben as p, verteilung as v
from programmauftrag.r2.kalibrierung.pruefen import kontrollen, spitze


class Kalibrierung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = Modell().w
        cls.mitte = v.rechnen()

    def test_passende_referenz(self):
        m = Modell()
        ref = rechnen(m)
        name = "Kein Antrag H1"
        with self.assertRaisesRegex(ValueError, "Referenz"):
            rechnen(m, "gruene", name, ref)
        passend = rechnen(m, v=name)
        lauf = rechnen(m, "gruene", name, passend)
        self.assertEqual(lauf[2026].hh["H1"]["Rest"]-passend[2026].hh["H1"]["Rest"], 154700)
        with self.assertRaisesRegex(ValueError, "Referenz"):
            rechnen(m, "gruene", name, lauf)

    def test_vertauschte_jahre_und_neue_regeln(self):
        m = Modell()
        ref = rechnen(m)
        ref[2026], ref[2027] = ref[2027], ref[2026]
        with self.assertRaisesRegex(ValueError, "Referenz"):
            rechnen(m, "spd", ref=ref)
        basis = rechnen(m)
        m.w["spd-29.4"] += 1
        with self.assertRaisesRegex(ValueError, "Referenz"):
            rechnen(m, "spd", ref=basis)

    def test_beide_raender(self):
        for name in v.SPITZEN:
            a, b, matrix = v.rechnen(name)
            self.assertTrue(all(w >= 0 for row in matrix for w in row))
            for x, y, daten, feld, quer in [
                    (a, b, matrix, "Nettovermögen", "Brutto_nach_Vermögen"),
                    (b, a, v.transponiere(matrix), "Brutto", "Vermögen_nach_Brutto")]:
                self.assertAlmostEqual(fsum(z.masse for z in x), 1)
                for z, row in zip(x, daten):
                    self.assertAlmostEqual(fsum(row), z.masse, places=10)
                ziel = v.zielwerte("Brutto" if x is a else "Nettovermögen", quer)
                for g, (mittel, _) in enumerate(v.pruefwerte(daten, x, y)):
                    self.assertAlmostEqual(mittel, ziel[g], delta=.01)
                    wert = fsum(z.masse*z.euro for z in x if z.gruppe == g)/v.ANTEILE[g]
                    self.assertAlmostEqual(wert, v.PHF[g][feld], delta=.01)

    def test_kopplung_ist_annahme(self):
        unabh = v.rechnen(bindung="unabhängig")
        self.assertEqual(next(spitze("frei", *unabh))["Überschneidung_pct"], 10)
        self.assertGreater(next(spitze("gebunden", *self.mitte))["Überschneidung_pct"], 30)
        with self.assertRaises(ValueError):
            v.rechnen(bindung="falsch")

    def test_spitze_bleibt_offen(self):
        a, b = [list(spitze(s, *v.rechnen(s))) for s in ("flach", "konzentriert")]
        self.assertEqual(a[0]["Vermögensanteil_pct"], b[0]["Vermögensanteil_pct"])
        self.assertGreater(b[-1]["Vermögensanteil_pct"], 9*a[-1]["Vermögensanteil_pct"])

    def test_nachprobe(self):
        for grenze in (99.9, 99.999):
            a, b, matrix = v.nachprobe(*self.mitte, grenze)
            self.assertEqual(next(spitze("test", a, b, matrix))["Vermögensanteil_pct"], 60.4)
            self.assertEqual(a[-1].euro > 10**9, grenze == 99.999)
            for x, row in zip(b, v.transponiere(matrix)):
                self.assertAlmostEqual(x.masse, fsum(row))
        self.assertEqual(self.mitte[0][-1].euro, 50000000)

    def test_bindungen_und_fehlender_nenner(self):
        daten = [(2, 1, 100), (2, 3, -20), (1, 6, 0)]
        oben = p.obere(reversed(daten), 10)
        self.assertEqual(oben["Vorteil_je_Fall"], 10)
        self.assertEqual(oben["Anteil_Gewinn_pct"], 25)
        self.assertEqual(oben["Anteil_Last_pct"], 25)
        self.assertEqual(p.obere([(0, 1, 0)], 1)["Anteil_Gewinn_pct"], "")
        with self.assertRaises(ValueError):
            p.obere([], 10)

    def test_gruppenbilanz(self):
        daten = list(p.gruppen(*self.mitte, self.w))
        for partei in PARTEIEN:
            salden = []
            for achse in ("Vermögen", "Brutto"):
                fall = [z for z in daten if z["Partei"] == partei and z["Achse"] == achse]
                self.assertEqual(sum(z["Masse_pct"] for z in fall), 100)
                salden.append(sum(z["Vorteil_je_Fall"]*z["Masse_pct"]/100 for z in fall))
                for feld in ("Anteil_Gewinn_pct", "Anteil_Last_pct"):
                    if any(z[feld] != "" for z in fall):
                        self.assertAlmostEqual(sum(z[feld] for z in fall), 100, delta=.001)
            self.assertAlmostEqual(*salden, delta=.01)

    def test_betriebswert_nur_einmal(self):
        for z in self.mitte[0]:
            teile = list(p.bestand(z, True))
            self.assertAlmostEqual(sum(q for q, _, _ in teile), 1)
            for _, privat, betrieb in teile:
                self.assertEqual(privat+betrieb, round(100*z.euro))

    def test_steuerklassen(self):
        self.assertEqual(len(list(kontrollen())), 14)
        for form in ("Rand", "Mittel"):
            for faktor, anzahl, tausend in [(1, 25045396, 647823884), (2, 15459770, 847538415)]:
                daten = [(x, n) for k, x, n in p.klassen(form) if k == faktor]
                self.assertAlmostEqual(fsum(n for _, n in daten), anzahl)
                self.assertAlmostEqual(fsum(x*n for x, n in daten), 1000*tausend, delta=.01)

    def test_tarif_2018(self):
        for x, t in [(9000, 0), (13996, 948), (13997, 948), (54949, 14456), (54950, 14457),
                     (260532, 100801), (260533, 100802), (1000000, 433562)]:
            self.assertEqual(p.historisch(x), t)
        a, _, b, _ = p.ruecktest()
        self.assertGreater(a["Fehler_pct"], 4)
        self.assertLess(b["Fehler_pct"], -2)

    def test_preisprobe(self):
        zeilen = list(p.warenkorb(self.w))
        for z in zeilen:
            if z["Probe"] == "keine Weitergabe":
                self.assertEqual(z["Preisvorteil_Monat"], 0)
                self.assertEqual(z["Anteil_Vorteil_pct"], "")
        unten, *_, oben = [z for z in zeilen if z["Partei"] == "spd" and z["Probe"] == "voll"]
        self.assertEqual(unten["Preisvorteil_Monat"], 2.71)
        self.assertGreater(unten["Anteil_Konsum_pct"], oben["Anteil_Konsum_pct"])
