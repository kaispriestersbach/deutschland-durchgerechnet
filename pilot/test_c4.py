"""C4 · Replikation und Sperrproben."""
from copy import deepcopy
from itertools import product
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from pilot.c4.pruefen import DATEIEN, ausgabe, bericht, historisch, lade, paket, pruefe
from pilot.c4.varianten import RAHMEN, STUNDEN, paarpruefung, rechnen, zusammenfassung


class Szenarien(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = bericht()

    def test_kreuzung(self):
        for key in ("matrix", "schock"):
            zeilen = self.d[key]
            self.assertEqual(len(zeilen), 80)
            self.assertEqual({(z["ist"]["paket"], z["ist"]["stunden"], z["ist"]["geschlossen"],
                               z["angenommen"]) for z in zeilen},
                             set(product("ABCD", STUNDEN, (False, True), (False, True))))
            for z in zeilen:
                self.assertEqual(z["ist"], z["soll"])
                self.assertEqual(z["ist"]["luecke_minuten"] + z["ist"]["passend_minuten"], 2100)

    def test_stundenschwelle_aus_daten(self):
        zeilen = deepcopy(self.d["matrix"])
        self.assertEqual(zusammenfassung(zeilen)[0], 90)
        for z in zeilen:
            z["ist"]["differenz_cent"] -= 7500
        self.assertEqual(zusammenfassung(zeilen)[0], 95)
        self.assertEqual(self.d["bereiche"]["differenz_cent"], [-7500, 30000])

    def test_ausfall_kippt_vorzeichen(self):
        a = {z["ist"]["geschlossen"]: z["ist"] for z in self.d["matrix"]
             if z["angenommen"] and z["ist"]["paket"] == "A" and z["ist"]["stunden"] == 85}
        self.assertEqual(a[False]["gewinn_minuten"], 300)
        self.assertEqual(a[True]["gewinn_minuten"], -60)
        self.assertEqual(a[True]["differenz_cent"], -7500)
        self.assertEqual(self.d["struktur"]["ist"], {"ausfall": 660, "ersatz": 345,
                                                    "unbekannt": [240, 660]})

    def test_nichtannahme_erhaelt_altplatz(self):
        for key, rest in (("matrix", 600), ("schock", 900)):
            for z in self.d[key]:
                if not z["angenommen"]:
                    self.assertEqual(z["ist"]["luecke_minuten"], rest)
                    self.assertEqual(z["ist"]["entlastung_minuten"], 0)

    def test_schock_auf_beiden_seiten(self):
        self.assertEqual(self.d["schock_basis"]["passend_minuten"], 1200)
        self.assertEqual(self.d["schock_bereiche"]["gewinn_minuten"], [-300, 480])
        self.assertEqual(self.d["bereiche"]["gewinn_minuten"], [-300, 600])
        basis = dict(RAHMEN, donnerstag_zu=True)
        for key, wert in (("donnerstag_zu", False), ("ausgangsgruppe", "Selektion"),
                          ("verdienst", "Netto"), ("monat", "2026-07")):
            with self.assertRaises(ValueError):
                paarpruefung(basis, {**basis, key: wert})

    def test_unerlaubte_kombinationen(self):
        for zeile in (("A", 99, False, True, False), ("Basis", 100, True, True, False),
                      ("A", 100, None, True, False), ("A", 100, False, 1, False)):
            with self.assertRaises(ValueError):
                rechnen(*zeile)

    def test_beide_seiten_einzeln(self):
        d = deepcopy(self.d)
        d["matrix"][0]["ist"]["brutto_cent"] += 1
        with self.assertRaisesRegex(ValueError, "Zeile 1"):
            pruefe(d)
        d["matrix"][0]["soll"]["brutto_cent"] += 1
        with self.assertRaisesRegex(ValueError, "Wiederholung"):
            pruefe(d)

    def test_publikation(self):
        katalog = lade("forschung/p03/katalog.json")
        fassung = katalog["quellen"]["SOEP"]["welle"]
        with self.assertRaisesRegex(ValueError, "Publikationsdatum"):
            historisch(katalog, "SOEP", fassung, "2024-01-01")
        with self.assertRaisesRegex(ValueError, "zu spät"):
            historisch(katalog, "SOEP", fassung, "2025-06-27")
        with self.assertRaisesRegex(ValueError, "Fassung"):
            historisch(katalog, "SOEP", "frühere Version", "2024-01-01")

    def test_keine_freigabe(self):
        self.assertEqual(len(self.d["c2"]), 63)
        self.assertEqual(len(self.d["sperrproben"]), 14)
        self.assertTrue(all(x["soll"] == x["ist"] == "gesperrt"
                            for x in self.d["c2"] + self.d["sperrproben"]))
        self.assertIsNone(self.d["stichprobenunsicherheit"])
        self.assertIsNone(self.d["wahrscheinlichkeiten"])
        self.assertFalse(self.d["unabhaengige_pruefung"])

    def test_konten(self):
        arme = {a["arm"]: a["ist"] for a in self.d["finanzierung"]["arme"]}
        self.assertEqual(arme["offen"], [19998, -13998, -6000, 0])
        self.assertEqual(arme["abgabe"], [19998, 0, -19998, 0])
        self.assertEqual(arme["kuerzung"], [19998, 0, -6000, -13998])

    def test_paket(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp) / "probe.zip"
            paket(pfad, self.d)
            with ZipFile(pfad) as archiv:
                self.assertEqual(set(archiv.namelist()), set(DATEIEN) | {"protokoll.json"})
                self.assertEqual(archiv.read("protokoll.json").decode(), ausgabe(self.d))
                self.assertEqual(pruefe(json.loads(archiv.read("protokoll.json"))), self.d)
            with self.assertRaises(FileExistsError):
                paket(pfad, self.d)
