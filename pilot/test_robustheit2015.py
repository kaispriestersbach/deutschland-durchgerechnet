"""F1 · Handrechnungen für Messfehler, Ausfälle, Krisen und Methodenvergleich."""
from random import Random
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import robustheit as r


def zeile(satz, risiko, wert):
    return (satz,) * 3, risiko, None if wert is None else (wert,) * 3


class Robustheit(TestCase):
    def test_mittelwert_ohne_rundung(self):
        monat, mittel = r.zellen([((840, 849, 860), 0, (0, 0, 0)),
                                 ((850, 860, 840), 1, None)])
        self.assertEqual([x[:2] for x in monat], [[0, 0], [1, 0], [1, 1], [0, 0]])
        self.assertEqual([x[:2] for x in mittel], [[1, 1], [0, 0], [0, 0], [1, 0]])

    def test_ausfallgewicht(self):
        reg = [zeile(840, 0, 100), zeile(840, 1, -50), zeile(840, 1, None),
               zeile(860, 0, 30)]
        ergebnis = r.schaetzen([reg])
        self.assertEqual(ergebnis["monat"], (-5,) * 3)
        self.assertEqual(ergebnis["monat_gewichtet"], (-30,) * 3)

    def test_gewichtung_sperrt_leere_risikoklasse(self):
        reg = [zeile(840, 0, 100), zeile(840, 1, None), zeile(860, 0, 30)]
        ergebnis = r.schaetzen([reg])
        self.assertEqual(ergebnis["monat"], (70,) * 3)
        self.assertIsNone(ergebnis["monat_gewichtet"])
        self.assertIsNone(ergebnis["mittel_gewichtet"])

    def test_keine_kontrolle_sperrt_gesamtergebnis(self):
        reg = [zeile(840, 1, 10), zeile(860, 1, 12)]
        for verloren in ([], [zeile(860, 1, None)]):
            self.assertTrue(all(v is None for v in r.schaetzen([reg, reg[:1]+verloren]).values()))

    def test_regionen_mit_ungleichem_gewicht(self):
        reg = [zeile(840, 0, 10), zeile(860, 0, 0)]
        krise = [zeile(840, 0, -20)] * 4 + reg[1:]
        e = r.schaetzen([reg, reg, krise])
        self.assertEqual(e["monat"], (-10,) * 3)
        self.assertEqual(e["regionaler_median"], (10,) * 3)

    def test_festes_los_und_identische_krise(self):
        def lauf(k):
            rng = Random(23)
            return r.schaetzen(r.region(r.FAELLE[k], rng, j) for j in range(24))
        x = lauf("parallel")
        for fall, differenz in [("krise", 0), ("bruch", -3500), ("ausstrahlung", -1500)]:
            y = lauf(fall)
            for k in r.METHODEN:
                for a, b in zip(x[k], y[k]):
                    self.assertAlmostEqual(b-a, differenz)
        self.assertAlmostEqual(lauf("regional")["monat"][1] - x["monat"][1], -3500)
        self.assertAlmostEqual(x["monat"][2] - x["monat"][0], 5000)

    def test_dauerfehler_bleibt_im_mittel(self):
        rng = Random(41)
        e = r.schaetzen(r.region(r.FAELLE["dauerfehler"], rng) for _ in range(5))
        self.assertEqual(e["mittel"], e["monat"])
        self.assertEqual(e["mittel_gewichtet"], e["monat_gewichtet"])

    def test_gepaarter_vorteil_und_sperren(self):
        b = r.bilanz([(10, 0), (12, 14), (None, 300), (-3, None)], 10)
        self.assertEqual((b["n"], b["paare"], b["gesperrt"]), (3, 2, 1))
        self.assertEqual(b["vorteil_cent"], 6)
        self.assertEqual(b["gegenrichtung"], 1/3)
        leer = r.bilanz([(None, 100)], 0)
        for k in ("bias_cent", "mae_cent", "vorteil_cent", "gegenrichtung"):
            self.assertIsNone(leer[k])

    def test_reproduzierbar_und_ohne_freigabe(self):
        a = r.vergleich(42, 3, 4)
        self.assertEqual(a, r.vergleich(42, 3, 4))
        self.assertFalse(a["freigabe"])
        self.assertIsNone(a["empirisch"])
        self.assertEqual(len(a["versuche"]), 10)
        for fall in a["versuche"].values():
            for wirkung in r.WIRKUNGEN:
                self.assertEqual(set(fall[str(wirkung)]), set(r.METHODEN))
                for wert in fall[str(wirkung)].values():
                    self.assertEqual(wert["n"] + wert["gesperrt"], 4)
