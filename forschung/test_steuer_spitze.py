"""Spitzenfälle, Einkommens- und Vermögensränge und Übergang vom Bezugslauf."""
from dataclasses import replace
from math import fsum
import unittest

from forschung.simulation.steuer.bestand import FAMILIEN, lesen
from forschung.simulation.steuer.bezug.kontrolle import vorgaben
from forschung.simulation.steuer.regeln import FELDER, PROGRAMM, Paket, rechnen
from forschung.simulation.steuer.spitze.abgabe import verteilung
from forschung.simulation.steuer.spitze.kontrolle import (BAENDER, abgleich, anteile, kreuztabelle,
                                                         netto, rand,
                                                         silc, steuerklassen)
from forschung.simulation.steuer.spitze.modell import (MASSE, PHF23, RASTER, antragsmodell,
                                                       befragung, gemeinsam, population)
from forschung.simulation.steuer.spitze.steuerfall import (INDEX, STEUER, UNTEN, basis, kapital,
                                                           obere, stuetzstellen)
from forschung.simulation.steuer.spitze.vergleich import PROBEN
from forschung.simulation.steuer.vergleich import ALLE, PARTEIEN


def ergebnis(name):
    return lesen("simulation/steuer/spitze/ergebnisse/"+name+".csv")


class Spitze(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q = antragsmodell()
        cls.d = gemeinsam()
        cls.alt = population(cls.q)

    def test_quelle_und_klassenerhalt(self):
        self.assertEqual(len(STEUER), 13)
        self.assertEqual(sum(r["Fälle"] for r in STEUER), 783865)
        self.assertEqual(sum(r["Kapitalfälle"] for r in STEUER), 229506)
        for r in STEUER:
            werte = stuetzstellen(r, False)
            self.assertAlmostEqual(fsum(w for v, w in werte), 1)
            self.assertAlmostEqual(fsum(v*w for v, w in werte), r["ZVE"]/r["Fälle"])
            self.assertGreater(min(v for v, w in werte), r["Ab"])
            self.assertTrue(all(w > 0 for v, w in werte))
        self.assertEqual(sum(1 for _ in obere()), 180)

    def test_lohnquote_und_steuer32d_nach_aufteilung(self):
        zeilen = list(steuerklassen(self.d))
        self.assertAlmostEqual(fsum(z["zve_mrd"] for z in zeilen), 358.7141, places=4)
        self.assertAlmostEqual(fsum(z["steuer32d_mio"] for z in zeilen), 5935.984, places=2)
        for h in self.d:
            if h.spitze:
                self.assertEqual(basis(h.fall), h.einkommen)
                self.assertLess(kapital(h.fall), h.fall.geld)
            else:
                self.assertLess(basis(h.fall), round(100*INDEX*UNTEN[1+int(h.fall.ehe)]))

    def test_keine_neuen_haushalte(self):
        self.assertEqual(len(set(h.id for h in self.d)), len(self.d))
        self.assertAlmostEqual(MASSE, fsum(FAMILIEN.values()))
        self.assertAlmostEqual(fsum(h.w for h in self.d), fsum(h.w for h in self.alt))
        self.assertGreater(min(h.w for h in self.d), 0)
        self.assertEqual(len(list(vorgaben(self.d, self.q))), 52)
        for r in vorgaben(self.d, self.q):
            self.assertAlmostEqual(r["ziel"], r["wert"], places=6)

    def test_vermoegensraster_und_finanzwerte(self):
        self.assertAlmostEqual(fsum(t.masse for t in RASTER), 1)
        self.assertEqual(len(RASTER), 16)
        self.assertLess(RASTER[0].netto, 0)
        for i, t in enumerate(RASTER):
            self.assertAlmostEqual(sum(h.w for h in self.d if h.rang == i), MASSE*t.masse)
        for g, quelle in enumerate(PHF23):
            teil = [t for t in RASTER if t.gruppe == g]
            self.assertAlmostEqual(fsum(t.netto*t.masse for t in teil)/fsum(t.masse for t in teil),
                                   quelle["Vermögen"])
        self.assertTrue(all(a.netto < b.netto for a, b in zip(RASTER, RASTER[1:])))

    def test_nach_gewichtung_beide_achsen(self):
        d = list(abgleich(self.alt, self.d))
        self.assertEqual(len(d), 50)
        for r in d:
            if r["art"] == "Ziel":
                self.assertAlmostEqual(r["neu"], r["ziel"], places=3)
            else:
                self.assertIsNone(r["ziel"])
        self.assertEqual(sum(r["art"] == "Kontrolle" for r in d), 24)

    def test_ranggleichheit(self):
        h = self.d[0]
        a, b = replace(h, w=1.), replace(h, id="B", w=3.)
        x, y = anteile([a, b], lambda h: h.fall.brutto, (.99, 1.))
        for z in (a, b):
            self.assertAlmostEqual(x[z.id], .99)
            self.assertAlmostEqual(y[z.id], .01)

    def test_keine_verwechslung_der_spitzen(self):
        d = [z for z in rand(self.alt, self.d) if z["stand"] == "neu"]
        zeilen = {r["gruppe"]: r for r in d}
        self.assertAlmostEqual(zeilen["Brutto1"]["gewicht"], MASSE/100)
        self.assertAlmostEqual(zeilen["Brutto01"]["gewicht"], MASSE/1000)
        self.assertLess(zeilen["Brutto1"]["vermoegend"], 100)
        self.assertGreater(zeilen["Brutto1"]["vermoegend"], 10)
        self.assertAlmostEqual(zeilen["Vermoegen10"]["gewicht"], MASSE/10)
        self.assertAlmostEqual(zeilen["Steuer"]["gewicht"], .783865)

    def test_befragung_gleiche_faelle_andere_gewichte(self):
        v = befragung()
        self.assertEqual([(h.id, h.fall, h.rang) for h in v],
                         [(h.id, h.fall, h.rang) for h in self.d])
        self.assertEqual(len(list(abgleich(self.alt, v))), 50)
        for r in vorgaben(v, self.q):
            self.assertAlmostEqual(r["ziel"], r["wert"], places=6)
        for r in silc(v, "befragung"):
            self.assertAlmostEqual(r["prozent_ueber_silc"], 100-r["rang"])
            if r["rang"] != 95:
                self.assertAlmostEqual(r["anteil_modell"], r["anteil_silc"])
        self.assertLess(fsum(h.w for h in v if h.spitze), .783865)

    def test_kreuztabelle_beide_raender(self):
        matrix = list(kreuztabelle(self.alt, self.d, befragung()))
        self.assertEqual(len(matrix), 3*9*6)
        for stand in ("vorher", "neu", "befragung"):
            auswahl = [z for z in matrix if z["stand"] == stand]
            for k in (*BAENDER, "Steuer", "Brutto1", "Brutto01"):
                anteile = [z["prozent_der_gruppe"] for z in auswahl if z["brutto"] == k]
                self.assertEqual(len(anteile), 6)
                self.assertGreaterEqual(min(anteile), 0)
                self.assertAlmostEqual(fsum(anteile), 100)
            basis = [z for z in auswahl if z["brutto"] in BAENDER]
            for k, soll in zip(BAENDER, (20, 20, 20, 20, 10, 10)):
                self.assertAlmostEqual(fsum(z["prozent_gesamt"] for z in basis if z["brutto"] == k), soll)
                if stand != "vorher":
                    self.assertAlmostEqual(fsum(z["prozent_gesamt"] for z in basis if z["vermoegen"] == k), soll)
            self.assertAlmostEqual(fsum(z["gewicht_mio"] for z in basis), MASSE)

    def test_abgabe_getrennt_vom_einkommen(self):
        a = max(self.d, key=lambda h: netto(h, False))
        b = replace(a, rang=0)
        for p in PARTEIEN:
            self.assertEqual(rechnen(a.fall, Paket(p, PROGRAMM)), rechnen(b.fall, Paket(p, PROGRAMM)))
        for r in verteilung(self.d):
            self.assertGreaterEqual(r["mrd"]+1e-6, r["Brutto10"])
            self.assertGreaterEqual(r["Brutto10"]+1e-6, r["Brutto1"])
            self.assertGreaterEqual(r["Brutto1"]+1e-6, r["Brutto01"])
            self.assertAlmostEqual(r["Vermoegen10"], r["mrd"])


class Vergleich(unittest.TestCase):
    def test_alle_gegen_denselben_massstab(self):
        alt = {(r["partei"], r["gruppe"]): r for r in
               lesen("simulation/steuer/bezug/ergebnisse/vergleich.csv")}
        for name in ("vergleich", "befragung", "aenderung"):
            rows = ergebnis(name)
            self.assertEqual(len(rows), len(PARTEIEN)*len(ALLE))
            self.assertEqual({(r["partei"], r["gruppe"]) for r in rows}, set(alt))
            for r in rows:
                a = alt[r["partei"], r["gruppe"]]
                self.assertEqual(a["ifo"], r["ifo"])
                if name == "aenderung":
                    self.assertAlmostEqual(float(r["vorher"]), float(a["saldo"]), places=5)

    def test_zerlegung_mit_vorzeichen(self):
        for r in ergebnis("aenderung"):
            def x(k):
                return float(r[k])
            self.assertAlmostEqual(x("naeher"), abs(x("abstand_alt"))-abs(x("abstand_neu")), places=5)
            self.assertAlmostEqual(x("aenderung"), x("neu")-x("vorher"), places=5)
            for teile in (("einkommen", "kapital", "vermoegen", "kopplung"), FELDER):
                self.assertAlmostEqual(x("aenderung"), sum(map(x, teile)), places=5)
            self.assertAlmostEqual(x("auslegung")+x("rest"), x("abstand_neu"), places=5)

    def test_spitzenbeitrag(self):
        for r in ergebnis("wirkung"):
            if r["gruppe"] == "Brutto1":
                self.assertAlmostEqual(float(r["saldo"])/100, float(r["beitrag"]), places=5)

    def test_gegenproben_und_staat(self):
        z = ergebnis("varianten")
        self.assertEqual({(v["variante"], v["partei"], v["gruppe"]) for v in z},
                         {(k, p, g) for k in PROBEN for p in PARTEIEN for g in ALLE})
        for r in ergebnis("staat"):
            self.assertAlmostEqual(sum(float(r[k]) for k in ("staat", "arbeitgeber", "haushalte")), 0, places=5)
