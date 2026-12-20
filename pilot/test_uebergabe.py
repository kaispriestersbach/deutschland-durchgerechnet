"""B1 im Vergleich mit den vorab hinterlegten Messregeln und dem P09-Verbund."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import unittest

from b1.kern import brutto, wochenplan
from forschung.p04.messung import wochenluecke
from forschung.p09.modell import lauf


def werktage(fenster):
    return [[list(fenster)] for _ in range(5)] + [[], []]


class Uebergabe(unittest.TestCase):
    def test_lohn_minuten_ohne_zwischenrundung(self):
        for satz, minuten in product((1241, 1350, 1500, 1600), (1, 59, 60, 90, 5840, 6000)):
            with self.subTest(satz=satz, minuten=minuten):
                wert = Fraction(minuten, 60) * satz
                if wert.denominator == 1:
                    self.assertEqual(brutto(satz, minuten), wert.numerator)
                else:
                    with self.assertRaises(ValueError):
                        brutto(satz, minuten)

    def test_zeitfenster_gegen_p04(self):
        # Alle Kombinationen für denselben Tag, auch über Mitternacht geteilte Dienste.
        tage = ([], [[0, 1]], [[1439, 1440]], [[0, 1440]], [[480, 900]],
                [[420, 840]], [[720, 780], [480, 720]], [[540, 750], [720, 870]])
        for i, soll, ist in product(range(7), tage, (*tage, None)):
            with self.subTest(tag=i, bedarf=soll, angebot=ist):
                bedarf, angebot = werktage([480, 900]), werktage([420, 840])
                bedarf[i], angebot[i] = soll, ist
                grenzen = wochenluecke(bedarf, angebot)
                woche = wochenplan(bedarf, angebot)
                self.assertEqual(tuple(woche["luecke_grenzen"]), grenzen)
                if grenzen[0] != grenzen[1]:
                    self.assertIsNone(woche["luecke"])

    def test_zuteilungen_je_kind_statt_annahme_fuer_alle(self):
        # P09 startet bei 7–14 Uhr, das A1-Einzelbeispiel bei 8–13 Uhr.
        pfad = Path(__file__).resolve().parents[1] / "forschung/p09/vertrag.json"
        vertrag = json.loads(pfad.read_text(encoding="utf-8"))
        g = vertrag["gemeinsam"]
        bedarf = werktage(g["bedarf_minuten"])
        alt = werktage(g["alt_minuten"])
        neu = werktage(g["neu_minuten"])
        for arm, variante in product(("basis", "reform"), ("einfach", "bestand", "odd")):
            pfad = lauf(vertrag, arm, variante)
            satz = max(g["stundenlohn_cent"], vertrag["regeln"][arm]["untergrenze_cent"] or 0)
            self.assertEqual(brutto(satz, g["bezahlte_minuten"]), pfad[12]["L1"])
            zeile = pfad[6]
            luecken = [wochenplan(bedarf, neu if k in zeile["zuteilung"] else alt)["luecke"]
                       for k in range(g["kinder"])]
            self.assertEqual(Fraction(sum(luecken), g["kinder"]), zeile["K1"])
            verlust = g["nachbarplaetze"] - zeile["bestand"][1]
            pro_kind = wochenplan(bedarf, alt)["luecke"] - wochenplan(bedarf, neu)["luecke"]
            self.assertEqual(verlust * pro_kind, zeile["dritte"])
