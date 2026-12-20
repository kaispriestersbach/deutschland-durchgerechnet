"""G1 · prüfe Kunstkohorten, öffentliche Reihen und Sperren."""
from collections import Counter
import json
from unittest import TestCase

from pilot.g1 import pruefen as g1
from pilot.g1 import q30
from pilot.g1.kohorten import Kohorte, bestand, gruppe, lauf, schritt


class Kohorten(TestCase):
    def test_bestand_und_stroeme(self):
        for w, saldo in (("W1", 3), ("W2", 5), ("W3", 7)):
            d = lauf(w)
            self.assertEqual(len(d), 22)
            for j in range(2024, 2046):
                r = d[str(j)]
                self.assertEqual(r["gesamt"], 1800 + (j-2024)*(saldo-10))
                self.assertEqual(r["gesamt"], r["unter20"] + r["20bis66"] + r["ab67"])
                if j > 2024:
                    self.assertEqual([r[k] for k in ("geboren", "gestorben", "zu", "fort")],
                                     [10, 20, saldo+4, 4])
        self.assertEqual(lauf("W2")["2035"]["20bis66"], 1055)
        self.assertEqual(lauf("W2")["2045"]["20bis66"], 1035)

    def test_jahrgang_dauer_und_qualifikation(self):
        k = Kohorte(2015, "w", 2034, "offen")
        c = Counter({k: 2})
        self.assertEqual(bestand(2034, c)["unter20"], 2)
        for jahr, anzahl in ((2035, 0), (2036, 2)):
            d = bestand(jahr, c)
            self.assertEqual(d["zugang_20bis66"]["nach_zwei_jahren"]["offen"], anzahl)
            self.assertEqual(d["zugang_20bis66"]["sofort"]["offen"], 2)
        self.assertEqual(bestand(2081, c)["20bis66"], 2)
        self.assertEqual(bestand(2082, c)["ab67"], 2)

    def test_ausgleich_gesamt_genuegt_nicht(self):
        leer = Counter()
        k = gruppe(2000, 2000, 1)
        alt = k + gruppe(2002, 2002, 5)
        with self.assertRaises(ValueError):
            schritt(2025, alt, leer, k, leer, k)
        with self.assertRaises(ValueError):
            schritt(2025, alt, k, leer, leer, leer)
        with self.assertRaises(ValueError):
            schritt(2025, alt, leer, leer, gruppe(2025, 2025, 1), leer)
        for n in (False, 1.0, -1):
            with self.assertRaises(ValueError):
                bestand(2024, Counter({next(iter(k)): n}))

    def test_nettosaldo_gleich_aufenthalt_verschieden(self):
        leer = Counter()
        a = gruppe(2000, 2000, 2)
        b = schritt(2025, a, leer, leer, gruppe(2000, 2025, 2), a)
        self.assertEqual(bestand(2025, a)["gesamt"], bestand(2025, b)["gesamt"])
        self.assertNotEqual(bestand(2025, a)["zugang_20bis66"], bestand(2025, b)["zugang_20bis66"])


class Referenzen(TestCase):
    def test_amtliche_tabellen(self):
        d = q30.lese()
        self.assertEqual([d[w]["2035"]["gesamt"] for w in d], [80858100, 81985700, 83113200])
        self.assertEqual([d[w]["2045"]["20bis66"] for w in d], [44710500, 46452100, 48193600])
        reste = g1.amtliche_bilanz(d)
        self.assertEqual(reste["W1"]["2027"]["bewegungsrest"], 100)
        for feld in ("wanderung", "ab67", "geboren"):
            falsch = q30.lese()
            falsch["W1"]["2027"][feld] += 500
            with self.assertRaises(ValueError):
                g1.amtliche_bilanz(falsch)
        with self.assertRaises(ValueError):
            q30.lese(__file__)

    def test_beobachtete_abweichungen_bleiben_sichtbar(self):
        d = g1.bericht()
        self.assertEqual(d["beobachtet"]["2024"]["ungeklaerter_rest"], 21553)
        self.assertEqual(d["beobachtet"]["2025"]["ungeklaerter_rest"], 7324)
        self.assertEqual(d["q30"]["ansatz_minus_beobachtung_2025"]["W2"]["gesamt"], -35917)
        self.assertGreater(d["q30"]["datum"], d["wahl_informationsschluss"])

    def test_aussenpfade(self):
        basis = g1.aussenpfad("W2", "bruch")
        self.assertEqual(basis["jahre"]["2029"]["investitionsindex"], 100)
        self.assertEqual(basis["jahre"]["2030"]["investitionsindex"], 95)
        self.assertEqual(g1.pruefe_paar(basis, basis), basis)
        for reform in (g1.aussenpfad("W3", "bruch"), g1.aussenpfad("W2", "konstant")):
            with self.assertRaises(ValueError):
                g1.pruefe_paar(basis, reform)
        for feld in basis["jahre"]["2045"]:
            falsch = g1.aussenpfad("W2", "bruch")
            falsch["jahre"]["2045"][feld] = None
            with self.assertRaises(ValueError):
                g1.pruefe_paar(falsch, falsch)
        with self.assertRaises(ValueError):
            g1.aussenpfad("W4", "bruch")

    def test_sperren(self):
        d = g1.bericht()
        self.assertEqual(g1.pruefe(json.loads(json.dumps(d))), d)
        for feld in ("freigabe", "national", "wahlvergleich"):
            with self.assertRaises(ValueError):
                g1.pruefe(dict(d, **{feld: True}))
        for jahr in ("2035", "2045"):
            self.assertIsNone(d["ziele"][jahr]["deutschland_eigene_projektion"])
            self.assertFalse(d["ziele"][jahr]["unabhaengige_pruefung"])
