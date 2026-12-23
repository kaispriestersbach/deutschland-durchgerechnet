"""Abgleich der Arbeitsfassung mit Primärlesungen, Nachträgen und Grenzfällen."""
import unittest
from collections import Counter
from decimal import Decimal

from programmauftrag.r0.konsens import register as k
from programmauftrag.r0 import fallproben as testfall


class Arbeitsfassung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tab = k.erstellen()
        cls.r = k.ab.register(k.ORT / "register.csv", "ID")
        cls.a = k.ab.register(k.ORT / "herkunft.csv", "ID_A")
        cls.s = k.ab.register(k.ORT / "spur.csv")
        cls.fragen = k.ab.register(k.ORT / "fragen.csv", "Frage")
        cls.delta = k.ab.register(k.ORT / "aenderungen.csv", "ID")

    def test_tabellen_reproduzierbar(self):
        for name, zeilen in self.tab.items():
            self.assertEqual((k.ORT / name).read_bytes(), k.ab.export.tabelle(zeilen), name)

    def test_alle_anker_und_voten(self):
        original = k.ab.register(k.ab.ORT / "abgleich.csv")
        self.assertEqual(len(self.s), 13882)
        self.assertEqual(sum(bool(x["Votum"]) for x in self.s.values()), 5415)
        self.assertEqual(self.s.keys(), original.keys())
        for i, x in self.s.items():
            self.assertEqual(x["Votum"], original[i]["Votum"])
            self.assertEqual(x["Vorschlag"], original[i]["Vorschlag"])
            for j in (x["Hauptregeln"] + " " + x["Mitbelege"]).split():
                self.assertEqual(self.r[j]["Programm"], i.split("-")[0])

    def test_erstreferenzen(self):
        self.assertEqual(self.a.keys(), k.ab.register(k.ab.R0 / "regeln.csv", "ID").keys())
        profile = k.ab.register(k.ab.R0 / "parameter.csv", "ID")
        kontext = {i for i in profile if not self.a[i]["Regeln"]}
        self.assertEqual(len(kontext), 44)
        self.assertTrue(all(self.a[i]["Votum"] in {"B0", "K"} for i in kontext))
        self.assertIn("linke-50.1", kontext)
        for i, x in self.a.items():
            for j in x["Regeln"].split():
                self.assertIn(x["Textteil"], self.r[j]["Belege"].split(), i)

    def test_nachtraege_und_zusatzkontrolle(self):
        alle = set(k.ab.register(k.ab.ORT / "nachtraege.csv", "ID"))
        self.assertEqual(alle | set(k.ab.register(k.ab.ORT / "zusatzpruefung.csv")), set(self.delta))
        self.assertEqual(alle - self.r.keys(), {"N17", "N62", "N64"})
        for i, x in self.delta.items():
            self.assertTrue(x["Regeln"])
            if x["Primärregel"]:
                self.assertEqual(i, x["Primärregel"])
                self.assertIn(i, x["Regeln"].split())
                self.assertEqual(x["Priorität"], self.r[i]["Priorität"])
            else:
                self.assertEqual(x["Priorität"], min(self.r[j]["Priorität"] for j in x["Regeln"].split()))
            if i in alle:
                self.assertTrue(x["Fragen"])
                for j in x["Regeln"].split():
                    self.assertIn(i, self.r[j]["Nachträge"].split())

    def test_auslassungen(self):
        for x in k.ab.csv_lesen(k.ab.ORT / "auslassungen.csv"):
            s = self.s[x["Textteil"]]
            self.assertTrue(s["Hauptregeln"] or s["Mitbelege"])

    def test_verweise_ohne_einzelregel(self):
        offen = [z for z in self.s.values() if z["Bearbeitung"] == "Bezug offen"]
        self.assertEqual(Counter(z["Votum"] for z in offen), {"R": 176, "F": 5})
        for z in offen:
            self.assertFalse(z["Hauptregeln"] or z["Mitbelege"])
            self.assertIn(z["Prüfpriorität"], ("P2", "P3"))
            self.assertFalse({"M", "P"} & set(z["B"][::3]))

    def test_prioritaet_und_gegenprobe(self):
        self.assertEqual(len(self.r), 10309)
        self.assertEqual(self.fragen["Q01"]["Bezüge"], "ALLE")
        self.assertEqual(Counter(x["Priorität"] for x in self.fragen.values()),
                         {"P1": 18, "P2": 13, "P3": 1})
        self.assertEqual({q for z in self.r.values() for q in z["Fragen"].split()},
                         self.fragen.keys() - {"Q01"})
        for i, x in self.r.items():
            self.assertIn(x["Priorität"], {"P1", "P2", "P3"})
            self.assertTrue(all(x[col] for col in k.PARAM + ["Modelltest", "Prioritätsgrund"]))
            self.assertIn(x["Textteil"], x["Belege"].split())
            self.assertIn(i, self.s[x["Textteil"]]["Hauptregeln"].split())
            if x["Fragen"]:
                self.assertEqual(x["Priorität"], min(self.fragen[q]["Priorität"] for q in x["Fragen"].split()))
            if x["Priorität"] == "P1":
                self.assertTrue(x["Fragen"])
                self.assertFalse(x["Herleitung"].startswith(("Feldfrage", "Bündel")))

    def test_verknuepfte_teilregeln(self):
        gemeinsam = {
            "Q07": "linke-9.1 linke-9.2 linke-9.3 linke-9.4 N10",
            "Q08": "linke-12.1 linke-12.2 linke-12.3 linke-12.4",
            "Q10": "gruene-39.2 gruene-39.3 gruene-39.4 spd-26.1 spd-28.1",
            "Q15": "afd-14.3 bsw-30.5 linke-24.4 linke-24.5 spd-30.2 union-22.2",
            "Q16": "spd-30.5 spd-z025018.1 bsw-30.6 linke-24.1",
            "Q17": "afd-52.1 afd-52.2 spd-21.2 bsw-20.3",
            "Q18": "afd-20.1 afd-20.2 afd-20.3 afd-24.2 afd-24.3",
            "Q25": "N06 bsw-33.1 linke-26.1",
        }
        for frage, regeln in gemeinsam.items():
            for i in regeln.split():
                self.assertIn(frage, self.r[i]["Fragen"].split(), i)

    def test_matrix_ohne_falsche_leerstellen(self):
        matrix = k.ab.csv_lesen(k.ORT / "matrix.csv")
        self.assertEqual(len(matrix), 245)
        self.assertEqual(sum(int(x["Positionen"]) for x in matrix), len(self.r))
        self.assertEqual({(x["Programm"], x["Feld"]) for x in matrix if int(x["Positionen"]) == 0},
                         {("afd", "SP"), ("spd", "GA")})
        self.assertEqual(self.r["N06"]["Feld"], "BI")
        self.assertEqual(self.r["linke-26.1"]["Wert"], "0")

    def test_geburt_nur_ein_anspruch(self):
        for i in "afd-16.1 afd-16.2 afd-16.3 afd-93.6 afd-93.7".split():
            self.assertEqual(self.a[i]["Regeln"], "N70")
        self.assertEqual(self.r["N70"]["Wert"], "20000")
        self.assertIn("afd-148-014", self.r["N70"]["Belege"])
        self.assertEqual(self.r["N70"]["Finanzierung"], "Steuermittel")

    def test_vermoegen_zwei_lesarten(self):
        self.assertEqual({self.a["bsw-21." + str(i)]["Regeln"] for i in (1, 2, 3)}, {"N10"})
        profil = {"bsw-21." + str(i): {"Wert": w}
                  for i, w in enumerate(self.r["N10"]["Wert"].split("/"), 1)}
        self.assertEqual(testfall.vermoegen(profil, 120000000, variante="Stufen"), 1150000)
        self.assertEqual(testfall.vermoegen(profil, 120000000, variante="Gesamtwert"), 2400000)
        self.assertEqual(self.r["N10"]["Fragen"], "Q07")

    def test_rentenstufen(self):
        self.assertEqual(testfall.mindestrente(self.r, 40, 900, reihenfolge="Zuschlag zuerst"), 1500)
        self.assertEqual(testfall.mindestrente(self.r, 40, 900, reihenfolge="Untergrenze zuerst"), 1620)
        self.assertEqual(self.r["N74"]["Wert"], "2000")
        self.assertIn("ohne weiteres", self.r["N74"]["Zielgruppe"])
        self.assertEqual(len({self.r[i]["Bezugsgröße"] for i in ("N71", "N75", "N77")}), 3)
        self.assertEqual(self.r["N78"]["Zeit"], "?")
        self.assertEqual(self.r["N77"]["Zeit"], "dauerhaft")

    def test_elterngeld(self):
        teile = {i: self.r[self.a[i]["Regeln"]] for i in ("spd-47.1", "spd-47.2")}
        dauer = {i: Decimal(z["Wert"]) for i, z in teile.items()}
        dauer["N34"] = Decimal(self.r["N34"]["Wert"])
        self.assertEqual(2 * dauer["spd-47.1"] + dauer["spd-47.2"], dauer["N34"])
        self.assertEqual(self.r["N34"]["Rolle"], "Kontrollsumme")
        self.assertEqual(teile["spd-47.1"]["Textteil"], "spd-026-015")
        self.assertEqual(teile["spd-47.2"]["Textteil"], "spd-026-016")

    def test_offene_auslegung(self):
        for i in ("N24", "gruene-z119009.1", "bsw-z037013.1", "gruene-z157011.1"):
            self.assertEqual(self.r[i]["Rolle"], "Auslegung offen")
        self.assertEqual(self.r["gruene-z157011.1"]["Bezugsgröße"], "?")
        self.assertEqual(self.r["bsw-z037013.1"]["Bedingung_oder_Ausnahme"], "?")
        self.assertIn("Duldung offen", self.r["bsw-z037013.1"]["Zielgruppe"])
        self.assertEqual(self.r["N24"]["Art"], "Prüfung")
        self.assertEqual(self.r["gruene-z119009.1"]["Art"], "Maßnahme")
        self.assertEqual(self.r["N05"]["Wert"], "?")
        self.assertNotEqual(self.a["afd-74.8"]["Regeln"], "N05")

    def test_ankerwechsel(self):
        self.assertEqual(self.r["N52"]["Textteil"], "spd-029-024")
        self.assertEqual(self.r["N51"]["Textteil"], "spd-029-025")
        self.assertNotIn("spd-020-012", self.r["spd-29.4"]["Belege"])
        self.assertEqual(self.r["K-spd-020-012.1"]["Feld"], "WO")
        self.assertIn("langfristig", self.r["N20"]["Zeit"])
        self.assertIn("Kurzfristig", self.r["gruene-29.3"]["Lesart"])
        self.assertEqual(set(self.a["afd-28.1"]["Regeln"].split()), {"N01", "N02"})

    def test_mehrere_werte_kein_skalar(self):
        for j, teile in [("K-spd-034-003.1", ["55", "65"]), ("K-union-034-006.1", ["250000", "150000"])]:
            self.assertEqual(self.r[j]["Wert"], "?")
            for teil in teile:
                self.assertIn(teil, self.r[j]["Teilwerte_A"])
