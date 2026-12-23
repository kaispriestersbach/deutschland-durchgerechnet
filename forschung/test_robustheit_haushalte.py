"""Prüfung der Vorzeichen und der getrennten Bezugsgruppen."""
import unittest

from bevoelkerung.bilanz.pruefen import abstand, gruppen, richtung, studien


class RobustheitHaushalte(unittest.TestCase):
    def test_strikter_wechsel_und_null(self):
        self.assertEqual(richtung([-1, 0, 3]), "Wechsel")
        for v in ([0], [0, 1], [-1, 0]):
            self.assertEqual(richtung(v), "Mit_Null")
        self.assertEqual(richtung([1, 2]), "Plus")
        self.assertEqual(richtung([-2, -1]), "Minus")
        self.assertEqual(abstand([(0, 1), (-100, 101), (-101, 101)])["Beidseits_100"], 1)

    def test_studien_ohne_doppelzaehlung_der_mittel(self):
        gesamt = {(r["Studie"], r["Lauf"]): r for r in studien() if r["Partei"] == "alle"}
        self.assertEqual(gesamt["ifo", "saldo"]["N"], 7*16)
        self.assertEqual(gesamt["ZEW", "Pfad"]["N"], 168)
        self.assertEqual(gesamt["ZEW_Transfer", "Pfad"]["N"], 37)

    def test_finanzierungswechsel(self):
        tab = list(gruppen())
        self.assertEqual(len({(r["Partei"], r["Gruppe"]) for r in tab}), 119)
        for gruppe, soll in (("Gesamt", [4, 6, 7, 7]), ("D", [38, 44, 46, 46]),
                             ("Familie", [21, 25, 28, 28])):
            def typ(g):
                return "Gesamt" if g == "Gesamt" else "D" if g.startswith("D") else "Familie"
            rows = [r for r in tab if typ(r["Gruppe"]) == gruppe]
            self.assertEqual([sum(r[k] == "Wechsel" for r in rows) for k in
                              ("Inventur", "Finanzierung", "Beide", "Mit_Gegenproben")], soll)
