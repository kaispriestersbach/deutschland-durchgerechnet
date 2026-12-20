"""C3 · Exakte Anzeigedaten, Rollen und Grenzen sowie Gegenrechnung mit C4."""
import json
from itertools import product
from pathlib import Path
import unittest

from pilot.b3 import pruefen as b3
from pilot.c3.daten import REPO, bericht, zeile
from pilot.c3.pruefen import DATEI, lade, pruefe


class Vergleich(unittest.TestCase):
    def setUp(self):
        self.daten = lade()

    def test_reproduzierbar(self):
        self.assertEqual(pruefe(self.daten), bericht())
        self.assertEqual(DATEI.read_text(encoding="utf-8"),
                         json.dumps(bericht(), ensure_ascii=False, indent=2, allow_nan=False) + "\n")

    def test_alle_auswahlen(self):
        brutto = {85: 127500, 90: 135000, 95: 142500, 100: 150000, 110: 165000}
        by_key = {(r["paket"], r["stunden"], r["geschlossen"]): r for r in self.daten["varianten"]}
        self.assertEqual(len(by_key), 20)
        for k, s, zu in product(("A", "B"), brutto, (True, False)):
            with self.subTest(paket=k, stunden=s, geschlossen=zu):
                z = by_key[k, s, zu]
                tage = 4 if zu else 5
                passend = tage * (360 if k == "A" else 420)
                self.assertEqual((z["brutto_cent"], z["differenz_cent"]), (brutto[s], brutto[s] - 135000))
                self.assertEqual(z["offen_minuten"], tage * 420)
                self.assertEqual(z["passend_minuten"], passend)
                self.assertEqual(z["gewinn_minuten"], passend - 1500)
                self.assertEqual(z["luecke_minuten"], 2100 - passend)
                self.assertEqual(z["hilfe_minuten"], 2100 - passend)
                self.assertEqual(z["entlastung_minuten"], passend - 1500)

    def test_keine_automatische_mehrarbeit(self):
        a = zeile("A", 100, True)
        b = zeile("B", 100, False)
        self.assertEqual(a["entlastung_minuten"], -60)
        self.assertEqual(b["entlastung_minuten"], 600)
        self.assertEqual(a["brutto_cent"], b["brutto_cent"])
        self.assertEqual(zeile("B", 85, False)["entlastung_minuten"], 600)
        self.assertEqual(zeile("B", 85, False)["differenz_cent"], -7500)

    def test_unbelegte_kombinationen(self):
        for args in [("A", 100.0, False), ("Basis", 100, True), ("Basis", 85, False),
                     ("A", 90, 0), ("A", 90, None), ("B", 99, False), ("C", 85, False)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                zeile(*args)

    def test_beleg_je_kennzahl(self):
        z = self.daten["basis"]
        erwartet = {k for k in z if k.endswith(("_cent", "_minuten")) and k != "satz_cent"}
        self.assertEqual({k["id"] for k in self.daten["kennzahlen"]}, erwartet)
        status = {x["status"] for gruppe in ("kennzahlen", "luecken", "studien")
                  for x in self.daten[gruppe]}
        self.assertEqual(status, {"berechnet", "unter Annahmen", "geschätzt", "beobachtet", "offen"})
        for k in self.daten["kennzahlen"]:
            self.assertTrue(k["url"].startswith(REPO))
            self.assertRegex(k["url"], r"\.md\?plain=1#L\d+-L\d+$")
            self.assertEqual(k["einheit"], "€/Monat" if k["id"].endswith("_cent") else "h/Woche")
            self.assertTrue(all(k[x].strip() for x in ("massnahme", "formel", "quelle")))

    def test_fehlwerte_und_soziale_dimensionen(self):
        luecken = self.daten["luecken"]
        self.assertEqual({k["id"] for k in luecken},
                         {"netto", "freizeit", "arbeitsdruck", "befinden", "kindeswohl"})
        for k in luecken:
            self.assertIsNone(k["wert"])
            self.assertTrue(k["grund"] and k["naechster_schritt"])
            self.assertTrue(all(k["id"] not in z for z in self.daten["varianten"]))

    def test_nachtraegliche_studien_bleiben_kontext(self):
        damals = set().union(*b3.sicht(b3.lade(), "wahl").values())
        nachtraeglich = set()
        for s in self.daten["studien"]:
            self.assertIn(s["url"], b3.belege()[s["id"]]["links"])
            self.assertNotIn("wert", s)
            self.assertTrue(s["befund"] and s["grenze"])
            if s["id"] not in damals:
                nachtraeglich.add(s["id"])
                self.assertRegex(s["grenze"], "später|nach dem Stichtag")
        self.assertEqual(nachtraeglich, {"Q37", "N03"})

    def test_falsche_eingaben_abweisen(self):
        for gruppe, key, wert in [("varianten", "brutto_cent", 127501), ("varianten", "geschlossen", 0),
                                  ("kennzahlen", "einheit", "€/Jahr"), ("luecken", "wert", 0),
                                  ("luecken", "grund", ""), ("studien", "status", "berechnet")]:
            daten = lade()
            daten[gruppe][0][key] = wert
            with self.subTest(gruppe=gruppe, key=key), self.assertRaises(ValueError):
                pruefe(daten)
        self.daten["varianten"].pop()
        with self.assertRaises(ValueError):
            pruefe(self.daten)

    def test_uebergabe_c4_nur_angenommene_angebote(self):
        from pilot.c4.varianten import RAHMEN, matrix

        pfad = Path(__file__).resolve().parent / "c4" / "referenzen.json"
        basis, zeilen = matrix(json.loads(pfad.read_text(encoding="utf-8")))
        self.assertEqual(basis, self.daten["basis"])
        for c3, c4 in (("stichtag", "informationsschluss"), ("monat", "monat"), ("woche", "montag")):
            self.assertEqual(self.daten["kontext"][c3], RAHMEN[c4])
        sichtbar = [x for x in zeilen if x["angenommen"] and x["ist"]["paket"] in ("A", "B")]
        for seite in ("ist", "soll"):
            self.assertCountEqual([x[seite] for x in sichtbar], self.daten["varianten"])
