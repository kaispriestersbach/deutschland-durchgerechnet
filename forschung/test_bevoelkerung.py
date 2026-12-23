"""#92 · Gewichte, Quellen, Haushaltskonten und fehlende Werte."""
from collections import Counter
from dataclasses import replace
import unittest

from bevoelkerung import modell as m, pruefen as p


class Ausgangslage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hh = list(m.haushalte())
        cls.basis = m.zellen()

    def test_quelle_und_luecken(self):
        self.assertEqual(len(self.basis), 35)
        self.assertEqual(sum(m.wert(z["Erfasst"]) for z in self.basis.values()), 52739)
        self.assertEqual(p.gewicht(self.hh), 40626000)
        self.assertNotIn(("PaarMitKind", 900), self.basis)
        self.assertEqual([m.wert(s) for s in ("–", "/", "(-402)", "(0)")], [0, None, -402, 0])

    def test_monatswerte(self):
        for h in self.hh:
            z = self.basis[h.typ, h.ab]
            for f in ("Brutto", "Netto", "Konsum", "Nahrung", "Wohnen", "Oeffentlich"):
                self.assertEqual(getattr(h, f.lower()), m.wert(z[f]))
            if h.sonstiges_brutto is not None:
                self.assertEqual(h.erwerb+h.vermoegenseinkommen+h.oeffentlich+h.sonstiges_brutto,
                                 h.brutto)
            self.assertEqual(h.rest+h.konsum, h.netto)
        self.assertTrue(any(h.rest < 0 for h in self.hh))

    def test_ein_elternteil(self):
        hh = [h for h in self.hh if h.typ == "Alleinerziehend" and h.ab == 1500]
        self.assertEqual(p.gewicht(hh), 294000)
        self.assertEqual(p.gewicht(h for h in hh if h.kinder == "1"), 229000)
        self.assertEqual(p.gewicht(h for h in hh if h.kinder == "Anzahl offen"), 4000)
        self.assertEqual({h.rest for h in hh}, {62})
        self.assertEqual({h.algii for h in hh}, {571, 0})
        self.assertAlmostEqual(p.mittel(hh, "algii"), 263, delta=.01)
        self.assertTrue(all(h.kinder == "offen" for h in self.hh if h.typ == "Sonstige"))

    def test_bezug_ist_keine_beobachtung(self):
        alternativ = list(m.haushalte(m.Annahmen(niedrige_zuerst=False)))
        a, b = map(p.auswertung, (self.hh, alternativ))
        self.assertEqual(a["ALGII_offen"], 21325000)
        self.assertEqual(a["ALGII_Bezug"], b["ALGII_Bezug"])
        self.assertAlmostEqual(a["Vermoegen"], b["Vermoegen"])
        self.assertGreater(b["Vermoegen_Bezug"]-a["Vermoegen_Bezug"], 30000)
        self.assertIsNone(p.auswertung([h for h in self.hh if h.algii is None])["ALGII_Bezug"])
        with self.assertRaises(ValueError):
            list(m.haushalte(m.Annahmen(zahlung=100)))

    def test_komponenten_und_eigentum(self):
        for z in m.lesen("bestand"):
            if z["S2"] != "34":
                continue
            hh = [h for h in self.hh if h.typ == z["Gruppe"]]
            for feld in m.BESTAND:
                self.assertAlmostEqual(p.mittel(hh, feld.lower()), 100*int(z[feld]), delta=.51)
            q = p.gewicht(h for h in hh if h.immobilien > 0)/p.gewicht(hh)
            self.assertAlmostEqual(q, int(z["Eigentum_Tausend"])/int(z["Tausend"]), delta=.00001)
        self.assertTrue(any(h.bestand < 0 for h in self.hh))

    def test_zweite_richtung_der_anpassung(self):
        a = m.vermoegen(self.basis, "gemeinsam")
        b = m.vermoegen(self.basis, "Rang")
        w = {k: m.wert(z["Tausend"]) for k, z in self.basis.items()}
        for feld in m.BESTAND:
            def masse(d, keys):
                return sum(d[k][feld]*w[k] for k in keys)
            for x in m.KLASSEN:
                keys = [k for k in w if k[1] == x]
                self.assertAlmostEqual(masse(a, keys)/masse(a, w), masse(b, keys)/masse(b, w))
        with self.assertRaises(ValueError):
            m.vermoegen(self.basis, "fehler")

    def test_gleichstaende(self):
        h = self.hh[0]
        a, b = replace(h, gewicht=30), replace(h, id="B", gewicht=70)
        for d in range(1, 11):
            self.assertEqual({f.id: f.gewicht for i, f in m.dezile([b, a]) if i == d},
                             {a.id: 3, b.id: 7})
        with self.assertRaises(ValueError):
            list(m.dezile([a, a]))

    def test_keine_neuen_haushalte_durch_teilung(self):
        for grob in (True, False):
            ursprung = Counter()
            rang = Counter()
            for d, h in m.dezile(self.hh, grob):
                ursprung[h.id] += h.gewicht
                rang[d] += h.gewicht
            self.assertEqual(ursprung, {h.id: h.gewicht for h in self.hh})
            self.assertEqual(rang, dict.fromkeys(range(1, 11), 4062600))

    def test_teilkorb_kein_nullersatz(self):
        h = replace(self.hh[0], nahrung=100)
        self.assertIsNone(m.warenpositionen(h, [("A", "erfasst", 300)])[0].teilkorb_cent)
        self.assertIsNone(m.warenpositionen(h, [("A", "erfasst", None)])[0].teilkorb_cent)
        self.assertEqual(m.warenpositionen(h, [("A", "ausgeschlossen", 10000)])[0].teilkorb_cent, 0)
        positionen = [("1", "erfasst", 3000), ("2", "unklar", 2000), ("3", "ausgeschlossen", 5000)]
        self.assertEqual(m.warenpositionen(h, positionen)[0].teilkorb_cent, 3000)
        self.assertEqual(m.warenpositionen(h, positionen, weit=True)[0].teilkorb_cent, 5000)
        for fehler in [("1", "erfasst", 0), ("4", "unklar", 1), ("4", "fehler", 0)]:
            with self.assertRaises(ValueError):
                m.warenpositionen(h, positionen+[fehler])

    def test_kreuztabelle(self):
        zeilen = list(p.gruppen(self.hh))
        self.assertEqual(len(zeilen), 66)
        for d in range(1, 11):
            alle, *typen = [z for z in zeilen if z["Dezil"] == d]
            self.assertEqual(alle["Gewicht"], sum(z["Gewicht"] for z in typen))
            self.assertEqual(alle["Gewicht"], alle["Teilkorb_offen"])
        self.assertTrue(any(z["Gewicht"] == 0 and z["Konsum"] is None for z in zeilen))

    def test_preisprobe(self):
        for z in p.preisprobe(self.hh):
            self.assertAlmostEqual(z["Vorteil_EUR"]+z["Handel_EUR"], z["Ausfall_EUR"], delta=.0002)
            if z["Weitergabe_bp"] == 0:
                self.assertEqual(z["Vorteil_EUR"], 0)
        self.assertTrue(all(h.teilkorb_cent is None for h in self.hh))
