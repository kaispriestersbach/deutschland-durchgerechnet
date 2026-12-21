"""Offline-Prüfung der Auswertung. Ein externer Lauf braucht die P02-Umgebung."""
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import gettsim_abgleich as g


class Abgleich(TestCase):
    def test_lohnfall(self):
        z = g.lohnfall(45001, True)
        self.assertEqual(z["einnahmen__bruttolohn_m"], 450.01)
        self.assertEqual(z["familie__anzahl_kinder_bis_17_bg"], 1)
        self.assertFalse(z["wohnort_ost_hh"])
        self.assertFalse(z[g.SV+"pflege__beitrag__zahlt_zusatzbetrag_kinderlos"])
        self.assertFalse(set(z) & set(g.ZIELE_2015.values()))

    def test_abgrenzung(self):
        self.assertEqual(g.abstand("KG", 18800, 188.0), (18800, "gleich"))
        self.assertEqual(g.abstand("RV", 1235, 12.34499999999999), (1235, "erst_nach_rundung"))
        self.assertEqual(g.abstand("KV", 33826, 338.24999999999994), (33825, "abweichung"))
        self.assertEqual(g.abstand("WG", 0, 9.0), (900, "basis_unter_10"))
        self.assertEqual(g.abstand("WG", 0, 10.0), (1000, "abweichung"))
        self.assertEqual(g.abstand("Mini", False, True), (True, "abweichung"))
        for r, e, x in [("Mini", True, 1), ("RV", 0, None), ("PV", 0, float("nan"))]:
            with self.assertRaises(ValueError):
                g.abstand(r, e, x)

    def test_tarifzone_c_bmf_und_kontinuierlicher_tarif(self):
        self.assertEqual(g.tarifdiagnose(2015, 24620, 390600, 390500), "krümmung")
        self.assertEqual(g.tarifdiagnose(2016, 16780, 172000, 171900), "konstante")
        self.assertEqual(g.tarifdiagnose(2016, 16780, 171900, 172000), "ungeklärt")
        self.assertEqual(g.tarifdiagnose(2016, 8652, 0, 0), "andere_zone")

    def test_fehlende_externe_zeilen(self):
        def gekuerzt(datum, regeln, zeilen):
            return {r: [0.0] for r in regeln}
        with self.assertRaises(ValueError):
            next(g.matrix(g.DATEN[0], gekuerzt))

    def test_bilanz_trennt_fehler_und_rundung(self):
        tag = g.DATEN[0]
        zeilen = [(tag, "KV", (412500, False), 33826, 338.25, 33825, "abweichung"),
                  (tag, "KV", (47400, False), 2305, 23.0340525, 2303, "abweichung"),
                  (tag, "KV", (45000, False), 0, 0.0, 0, "gleich")]
        gruppe = g.bilanz(zeilen)[tag]["KV"]
        self.assertEqual((gruppe["n"], gruppe["abweichung"], gruppe["gleich"]), (3, 2, 1))
        self.assertEqual(gruppe["max_cent"], 2)
        self.assertEqual(gruppe["beispiel"]["eigen"], 2305)
        self.assertEqual(gruppe["beitragsdiagnose"], {"ohne_zwischenrundung_reproduziert": 2})
        self.assertEqual(g.beitragsdiagnose(2015, 47400, False, "KV", 23.05), "ungeklärt")
