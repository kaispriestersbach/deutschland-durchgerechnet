"""Abgrenzung beider Lesungen und reproduzierbare Zählung in #79."""
import unittest

from programmauftrag.r0.zweit import abgleich as a
from programmauftrag.r0.zweit import messung as m
from programmauftrag.r0.zweit.verfahren import blind, export


class Seiten(unittest.TestCase):
    def test_eingriffe_bleiben_getrennt(self):
        self.assertEqual(blind.aufteilen("MSTMSTZLO"), ["MST", "MST", "ZLO"])
        self.assertEqual(blind.aufteilen("WVE"), ["WVE"])
        for typ in "KBXF":
            self.assertEqual(blind.aufteilen(typ), [])

    def test_ungueltige_codes(self):
        for code in ("", "XLO", "MPFZXY", "MSTM", "KK", "MA", "FRE"):
            with self.assertRaises(ValueError):
                blind.aufteilen(code)

    def test_seiten_und_laengen(self):
        seiten = {1: ["a", "b"], 3: ["c"]}
        self.assertEqual(blind.zuordnen(seiten, ["1 X B", "3 ZRE"]),
                         {"a": "X", "b": "B", "c": "ZRE"})
        for zeilen in (["1 X B"], ["1 X B", "1 X B", "3 ZRE"], ["1 X", "3 ZRE"],
                       ["1 X B", "2 K", "3 ZRE"], ["1 X B", "3 ZRE K"]):
            with self.assertRaises(ValueError):
                blind.zuordnen(seiten, zeilen)

    def test_keine_stille_felduebernahme(self):
        zeile, = export.ausgabe("x", "", "M|Unbekannt|Testregel", 16)
        self.assertEqual(zeile[3], "?")
        self.assertIn("Thema", zeile[-1])
        zeile, = export.ausgabe("x", "", "unlesbar", 64)
        self.assertEqual(zeile[2], "?")
        self.assertIn("Längenlimit", zeile[-1])

    def test_zitat_und_formelschutz(self):
        satz = "Hier steht ein vollständiger unveränderter Satz als Textprobe"
        self.assertEqual(export.schutz(satz, satz), "")
        self.assertEqual(export.schutz("=Formel", ""), "")
        self.assertEqual(export.schutz("Eigenständige Kurzfassung", satz), "Eigenständige Kurzfassung")


class Zaehlen(unittest.TestCase):
    def test_einseitig_und_beidseitig(self):
        paare = [([], []), (["MST"], []), ([], ["ZSP"]), (["MST"], ["ZST"])]
        self.assertEqual(m.messung(paare)[:8], [4, 1, 1, 1, 1, "50,00", "33,33", "0,000"])

    def test_keine_positiven(self):
        self.assertEqual(m.messung([([], [])])[5:8], ["100,00", "–", "–"])
        self.assertEqual(m.messung([])[5:8], ["–", "–", "–"])

    def test_mehrfachheit_reihenfolge_und_feldwechsel(self):
        links = ["MST", "ZLO"]
        for rechts, erwartet in [
                (["ZLO", "MST"], "Codes gleich"),
                (["MST", "MST", "ZLO"], "Anzahl"),
                (["MST", "MLO"], "Art"),
                (["MVE", "ZLO"], "Feld"),
                (["MVE", "MLO"], "Art und Feld"),
                (["ZST", "MLO"], "Zuordnung")]:
            self.assertEqual(m.unterschied(links, rechts), erwartet)


class Abgleich(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = {r["k"]: r for r in a.vergleichen()}
        a.schlichten(cls.daten)
        a.abschnitte(cls.daten)
        cls.tab = a.auswerten(cls.daten)

    def test_jeder_konflikt_ein_votum(self):
        konflikte = [r for r in self.daten.values() if a.konflikt(r)]
        self.assertEqual(len(konflikte), 5415)
        self.assertTrue(all(r["v"] and r["grund"] and r["ziel"] for r in konflikte))
        self.assertEqual({r["k"] for r in konflikte if r["v"] == "?"}, {"gruene-119-003"})
        self.assertEqual(sum(r["stand"] == "Kontext verschieden" for r in self.daten.values()), 2063)

    def test_beide_fassungen_bleiben_erhalten(self):
        self.assertEqual(self.tab["programme.csv"][-1][1:9],
                         [13882, 7556, 311, 1282, 4733, "88,52", "82,59", "0,762"])
        self.assertEqual(self.tab["programme.csv"][-1][-4:], [5415, 13, 119, 1])
        self.assertEqual(sum(len(r["links"]) for r in self.daten.values()), 10079)
        self.assertEqual(sum(len(r["rechts"]) for r in self.daten.values()), 11081)

    def test_keine_hochrechnung_aus_ankern(self):
        r = self.daten["spd-036-016"]
        self.assertEqual((r["a"], r["b"], r["v"]), ("F", "MMO", "F"))
        self.assertEqual(self.daten["spd-036-015"]["ziel"], "MMO")
        self.assertEqual(r["plus"][0]["Wert"], "500")
        self.assertEqual(sum(r["fund"] == "Nur B" and any(z["Art"] in a.ART for z in r["belege"])
                             for r in self.daten.values()), 635)

    def test_keine_doppelte_fortsetzung(self):
        fort = a.register(a.R0 / "fortsetzungen.csv", "ID")
        aktiv = {z["ID"]: [] for z in a.csv_lesen(a.R0 / "regeln.csv")
                  if z["ID"] in fort and z["Art"] in a.ART}
        for r in self.daten.values():
            for z in r["belege"]:
                if z["ID"] in aktiv:
                    aktiv[z["ID"]].append(r["ziel"] or r["a"])
        for i, codes in aktiv.items():
            self.assertTrue(any(c != "F" for c in codes), i)

    def test_auslassungen_mit_begruendung(self):
        for r in self.daten.values():
            if r["v"] in {"A1", "B1"}:
                self.assertEqual(r["fund"], "Nur " + r["v"][0])
                if set(r["ziel"][::3]) & set("MP"):
                    self.assertTrue(r["plus"])
        for code in ("N:", "B1", "T:ZGA", "?", "A0", "B9"):
            with self.assertRaises(ValueError):
                a.entscheidung({"k": "x", "a": "MLO", "b": "K"}, code, "")

    def test_gleiche_codes_und_ausgelassene_bedingung(self):
        r = self.daten["linke-009-008"]
        self.assertEqual(r["vergleich"], "Codes gleich")
        self.assertEqual(r["plus"][0]["ID"], "N25")
        self.assertEqual(r["plus"][0]["Operator"], "über")

    def test_ausnahme_ist_keine_leerstelle(self):
        matrix = self.tab["matrix.csv"][1:]
        self.assertEqual(len(matrix), 245)
        self.assertEqual({(z[0], z[1], z[8]) for z in matrix if z[8] != "Beidseitig belegt"},
                         {("spd", "GA", "Offen"), ("afd", "SP", "Einseitig belegt")})
        self.assertEqual(self.daten["afd-163-002"]["ziel"], "ABI")

    def test_beispiele_und_suchhinweise(self):
        teile = {z[0]: z[1] for z in self.tab["abschnitte.csv"][1:]}
        self.assertEqual(teile["Inhalt ohne Signal"], 3440)
        self.assertEqual(teile["Übersichten"], 282)
        self.assertEqual(sum(teile.values()), len(self.daten))
        self.assertEqual(self.daten["linke-034-037"]["v"], "A0")
        self.assertEqual(len(a.register(a.ORT / "zahlen.csv")), 320)

    def test_kontrolle_bleibt_separat(self):
        c = a.kontrolllauf(self.daten)
        sicht = a.sichten(self.daten, c)
        self.assertEqual(len(c), 13882)
        self.assertEqual(len(sicht), 2103)
        self.assertEqual(sum(z["Vorschlag"] != "K" for z in sicht.values()), 14)
        self.assertEqual(sicht["bsw-037-012"]["Einordnung"], "Offen")
        self.assertEqual(self.daten["bsw-037-012"]["fund"], "Keine")
        self.assertNotIn("spd-036-016", sicht)

    def test_keine_rohtexte_im_signalexport(self):
        daten = export.tabelle([export.SPALTEN, ["x", 1, "M", "RE", "Rente", "Testtext", ""]])
        self.assertEqual(export.codes(daten),
                         b"Textteil;Nr;Typ;Feld;Vorbehalt\nx;1;M;RE;\n")

    def test_kontrollauswahl(self):
        daten = {k: {"fund": "Keine", "belege": []} for k in ("x", "y", "z")}
        daten["z"]["belege"] = ["Verweis"]
        c = {"x": [{"Typ": "?"}, {"Typ": "Z"}], "y": [{"Typ": "?"}], "z": [{"Typ": "M"}]}
        self.assertEqual(a.auswahl(daten, c), {"x"})
