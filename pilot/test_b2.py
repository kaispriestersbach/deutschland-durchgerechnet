"""B2 · Kontrollfälle und Sperren mit der Standardbibliothek."""
from decimal import Decimal
import unittest

from b2.adapter import eingabe, ZIELE
from b2.pruefen import auswerten, lade, pruefe, vergleich
from b2.soll import GRUPPEN, JULI, WAHL, soll


class Regeltest(unittest.TestCase):
    def setUp(self):
        self.daten = lade()

    def test_umfange(self):
        gruppen = pruefe(self.daten)
        self.assertEqual(len(gruppen), 18)
        faelle = [f for g in gruppen for f in g["faelle"]]
        self.assertEqual(len(faelle), 89)
        self.assertEqual({g["regel"] for g in gruppen}, set(ZIELE))
        for regel, datum, wissen, grenze, werte in GRUPPEN:
            for x in werte.split():
                self.assertNotIn(ZIELE[regel], eingabe(regel, x))

    def test_abweichungen_bleiben_sichtbar(self):
        fehler = {(g["regel"], g["wissensgrenze"], f["eingabe"]): f["abweichung"]
                  for g in pruefe(self.daten) for f in g["faelle"]
                  if f["entscheidung"] == "Abweichung"}
        self.assertEqual(fehler, {("ESt", JULI, "11784"): "-25.00",
                                 ("ESt", JULI, "15000"): "-33.00",
                                 ("RV", WAHL, "1349.15"): "-0.01",
                                 ("RV", WAHL, "1350.55"): "0.01"})

    def test_gleicher_rechtszeitraum(self):
        self.assertEqual(soll("ESt", JULI, JULI, "15000"), 581)
        self.assertEqual(soll("ESt", JULI, WAHL, "15000"), 548)
        self.assertEqual(soll("ESt", WAHL, WAHL, "15000"), 485)

    def test_unterjaehrig(self):
        for tag, wert in (("2023-06-30", 280), ("2023-07-01", 328)):
            self.assertEqual(soll("BG", tag, tag, "1000"), wert)

    def test_beitragsgrenzen(self):
        for betrag, rv in [("174", "6.45"), ("175", "6.30"), ("1350", "102.27"),
                           ("1500", "121.60"), ("8050.50", "748.65")]:
            self.assertEqual(soll("RV", WAHL, WAHL, betrag), Decimal(rv))
        for wert, mini, midi in [("556", True, False), ("556.01", False, True),
                                 ("2000", False, True), ("2000.01", False, False)]:
            self.assertIs(soll("Mini", WAHL, WAHL, wert), mini)
            self.assertIs(soll("Midi", WAHL, WAHL, wert), midi)

    def test_halber_euro(self):
        self.assertEqual(soll("WG", WAHL, WAHL, "604"), 363)
        self.assertEqual(soll("WG", WAHL, WAHL, "734"), 314)

    def test_kinder(self):
        self.assertEqual(soll("KG", WAHL, WAHL, "2"), 510)
        self.assertEqual(soll("PV", WAHL, WAHL, "5"), Decimal("25.60"))
        self.assertEqual(soll("PV", WAHL, WAHL, "6"), Decimal("25.60"))

    def test_modellwechsel(self):
        def ersatz(regel, datum, werte):
            return [False if regel in ("Mini", "Midi") else 0 for wert in werte]
        gruppen = vergleich(ersatz)
        self.assertTrue(all(not g["nettofreigabe"] for g in gruppen))
        self.assertTrue(all(g["entscheidung"] == "Gesperrt wegen Abweichung" for g in gruppen))
        with self.assertRaises(ValueError):
            vergleich(lambda regel, datum, werte: [])

    def test_ergebnisarten(self):
        for ref, ist in [(True, 1), (Decimal(0), False), (Decimal(0), float("nan"))]:
            with self.assertRaises(ValueError):
                auswerten(ref, ist, False)
        zeile = auswerten(Decimal("1.11"), 1.105, True)
        self.assertEqual(zeile["entscheidung"], "Nur nach Cent-Rundung")

    def test_keine_stille_freigabe(self):
        for key in ["nettofreigabe", "pilotfreigabe", "unabhaengige_fachpruefung", "euromod_lauf"]:
            daten = lade()
            daten[key] = True
            with self.assertRaises(ValueError):
                pruefe(daten)
        self.daten["gruppen"][0]["faelle"][0]["ist"] = False
        with self.assertRaises(ValueError):
            pruefe(self.daten)
