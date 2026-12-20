"""B4 · Fehlende Belege, Regelgrenzen, Abdeckung und verlustfreier Export."""
from copy import deepcopy
import csv
import io
import json
import unittest

from pilot.b4.faelle import berechne, haushalte, lade, pruefe_b2
from pilot.b4.pruefen import als_csv, bericht


class Haushalte(unittest.TestCase):
    def setUp(self):
        self.daten = lade()
        self.h = {h["id"]: h for h in haushalte(self.daten)}

    def test_jeder_sollwert_exakt(self):
        self.assertEqual(len(self.h), 24)
        for zeile in self.daten:
            mit_fehler = deepcopy(self.daten)
            i = self.daten.index(zeile)
            mit_fehler[i]["soll"]["kosten_summe_cent"] = -1
            with self.subTest(fall=i + 1), self.assertRaisesRegex(ValueError, "Soll"):
                haushalte(mit_fehler)
        self.assertEqual(len({h["name"] for h in self.h.values()}), 24)
        self.assertEqual(sum(len(h["b2"]) for h in self.h.values()), 58)

    def test_handrechnung_ohne_referenzdatei(self):
        a = self.h["H01"]["muster"]
        self.assertEqual((a["alt_cent"], a["neu_cent"], a["differenz_cent"]),
                         (100 * 1350, 100 * 1500, 100 * 150))
        self.assertEqual((a["alt_luecke"], a["neu_luecke"]), (5 * 120, 0))
        b = self.h["H02"]["muster"]
        self.assertEqual(b["neu_cent"], 110 * 1500)
        self.assertEqual(b["differenz_cent"], 150 * 100 + 1350 * 10 + 150 * 10)
        self.assertEqual(b["neu_grenzen"], [4 * 60, 4 * 60 + 420])
        self.assertIsNone(b["neu_luecke"])
        self.assertEqual(self.h["H05"]["hilfe"], {"personenminuten": 120, "kindminuten": 240})

    def test_mehrfachjob_und_verbleib(self):
        self.assertEqual(self.h["H19"]["brutto_cent"], 182000)
        self.assertIsNone(self.h["H20"]["brutto_cent"])
        self.assertEqual(self.h["H21"]["brutto_cent"], 0)
        self.assertIsNone(self.h["H22"]["brutto_cent"])
        self.assertIsNone(self.h["H23"]["brutto_cent"])
        self.assertEqual(self.h["H23"]["gewinn_cent"], 210000)
        for index, updates in [(20, {"nullbeleg": False}), (21, {"status": "ohne_verdienst"}),
                               (21, {"nullbeleg": True}), (18, {"status": "unbekannt"})]:
            h = {**self.daten[index]["eingaben"], **updates}
            with self.subTest(fall=index + 1), self.assertRaises(ValueError):
                berechne(h)

    def test_berufliche_merkmale(self):
        for key, wert in [("gruppe", "Mini"), ("vollmonat", False), ("rv_pflicht", False),
                          ("altersbefreit", True), ("sachsen", True), ("gkv", False),
                          ("zusatz_bp", 251), ("kinderlosenzuschlag", True)]:
            h = deepcopy(self.h["H04"])
            h["sv"][key] = wert
            with self.subTest(key=key), self.assertRaises(ValueError):
                pruefe_b2(h)
        for key, wert in [("alter", 31), ("kinder", [26]), ("kg_ansprueche", 0),
                          ("monat", "2024-07"), ("brutto_cent", 0), ("wissensgrenze", "2025-02-23")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                pruefe_b2({**self.h["H04"], key: wert})

    def test_unpassende_regel(self):
        for id_, punkt in [("H19", {"regel": "RV", "eingabe": "556"}),
                           ("H03", {"regel": "Mini", "eingabe": "556"}),
                           ("H24", {"regel": "Midi", "eingabe": "556.01"}),
                           ("H09", {"regel": "RV", "eingabe": "1349.15"}),
                           ("H03", {"regel": "ESt", "eingabe": "15000"})]:
            h = deepcopy(self.h[id_])
            h["b2"].append(punkt)
            with self.subTest(fall=id_), self.assertRaises(ValueError):
                pruefe_b2(h)

    def test_antrag_und_berechnungsgrundlage(self):
        self.assertIs(self.h["H17"]["wg"]["beantragt"], True)
        self.assertIs(self.h["H18"]["wg"]["beantragt"], False)
        for bereich, feld, wert in [("wg", "m_euro", 650), ("wg", "y_euro", 734),
                                    ("wg", "beantragt", 0), ("bg", "nur_lohn", False)]:
            h = deepcopy(self.h["H17"])
            h[bereich][feld] = wert
            with self.assertRaises(ValueError):
                pruefe_b2(h)

    def test_keine_erneute_zuordnung(self):
        for key in ["id", "person"]:
            d = deepcopy(self.daten)
            d[18]["eingaben"]["jobs"][1][key] = "H19-J1"
            with self.assertRaises(ValueError):
                haushalte(d)
        self.daten[4] = self.daten[3]
        with self.assertRaises(ValueError):
            haushalte(self.daten)

    def test_falsche_einheit(self):
        for wert in [-1, 150.0, False, "200"]:
            d = deepcopy(self.daten)
            d[0]["eingaben"]["kosten_cent"]["fahrt"] = wert
            with self.assertRaises(ValueError):
                haushalte(d)
        self.daten[0]["eingaben"]["muster_eingaben"]["minuten"] = 1
        with self.assertRaisesRegex(ValueError, "Centbruchteil"):
            haushalte(self.daten)

    def test_ausgleichende_fehler(self):
        kosten = self.daten[4]["eingaben"]["kosten_cent"]
        kosten["fahrt"] += 1
        kosten["wohnen"] -= 1
        with self.assertRaisesRegex(ValueError, "Fallbestand"):
            haushalte(self.daten)


class Ausgabe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bericht = bericht()

    def test_bericht(self):
        self.assertFalse(self.bericht["freigabe"])
        self.assertEqual(self.bericht["fehler"], [])
        self.assertIn("19 empirische", self.bericht["p10"])
        self.assertEqual([x["id"] for x in self.bericht["b2_sperren"]],
                         ["H08", "H09", "H10", "H11", "H12"])
        self.assertEqual([x["abweichung_euro"] for x in self.bericht["b2_sperren"]],
                         ["0.00", "-0.01", "0.01", "0.00", "0.00"])

    def test_alle_werte_in_beiden_exporten(self):
        daten = json.loads(json.dumps(self.bericht))
        faelle = {h["werte"]["id"]: h for h in daten["haushalte"]}
        zeilen = list(csv.DictReader(io.StringIO(als_csv(daten))))
        pfade = {(z["id"], z["feldpfad"]) for z in zeilen}
        self.assertEqual(len(zeilen), len(pfade))
        self.assertEqual({z["id"] for z in zeilen}, set(faelle))
        for z in zeilen:
            h = faelle[z["id"]]
            wert = h["werte"]
            for key in z["feldpfad"].strip("/").split("/"):
                wert = wert[int(key)] if isinstance(wert, list) else wert[key]
            self.assertEqual(z["wert_json"], json.dumps(wert, ensure_ascii=False))
            if wert is None:
                self.assertEqual(z["status"], "offen")
                for key in ["grund", "naechster_schritt"]:
                    self.assertTrue(z[key])
                    self.assertEqual(z[key], h["offen"][z["feldpfad"]][key])
            else:
                self.assertEqual(z["status"], "vorhanden")
        brutto = {z["id"]: z["wert_json"] for z in zeilen if z["feldpfad"] == "/brutto_cent"}
        self.assertEqual((brutto["H21"], brutto["H22"]), ("0", "null"))

    def test_kein_teilbericht(self):
        daten = lade()
        daten[0]["soll"]["muster"]["neu_cent"] -= 1
        fehler = bericht(daten)
        self.assertIn("H01", fehler["fehler"][0])
        self.assertEqual(fehler["haushalte"], [])
        with self.assertRaises(ValueError):
            als_csv(fehler)
