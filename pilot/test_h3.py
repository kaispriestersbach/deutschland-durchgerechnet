"""Gegenproben für H3.1 ohne Netz, Fremddaten oder Änderung im Projekt."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from pilot.h3 import pruefen as h, uebung as u


class Entscheidung(unittest.TestCase):
    def test_vorlage_ohne_zustimmung(self):
        plan = h.bericht()
        h.pruefe(plan)
        self.assertEqual(set(plan["rollen"]), set("LABDTZU"))
        self.assertEqual(plan["freigegebene_aussagen"], [])
        self.assertTrue(all(v is None for v in plan["ressourcen"].values()))
        self.assertEqual(plan["vorfall_e1_2"]["pr"], 63)
        self.assertEqual(plan["vorschlag"], "Datierte Archivfassung")
        for feld, wert in (("beschluss", "Archiv"), ("freigabe", True), ("archiviert", 0),
                           ("veroeffentlichung", True), ("lizenzfreigabe", "ja"),
                           ("freigegebene_aussagen", ["Parteivergleich"])):
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                h.pruefe({**plan, feld: wert})

    def test_erfundene_pruefungen_und_ressourcen(self):
        for thema, feld, wert in (("rollen", "L", "besetzt"), ("ressourcen", "betrieb_cent_jahr", 0),
                                  ("voraussetzungen", "H2", True), ("korrektur", "freigabe", True)):
            plan = h.bericht()
            plan[thema][feld] = wert
            with self.subTest(thema=thema), self.assertRaises(ValueError):
                h.pruefe(plan)

    def test_neues_dossier_sperrt(self):
        for pfad in h.QUELLEN:
            with patch.dict(h.QUELLEN, {pfad: "0" * 64}), self.assertRaises(ValueError):
                h.bericht()

    def test_unbelegte_warnung_sperrt(self):
        with patch.object(u, "WARNUNG", "Weiterverwenden"), self.assertRaises(ValueError):
            h.bericht()


class Korrektur(unittest.TestCase):
    def test_kette(self):
        self.assertEqual(u.betroffen("monat.json", u.KETTE),
                         ["ansicht.html", "differenz.json", "export.csv", "monat.json"])
        for graph in ({"x": ["y"]}, {"x": ["y"], "y": ["x"]}, {"y": []}):
            with self.assertRaises(ValueError):
                u.betroffen("x", graph)

    def test_rueckzug_vor_neuer_rechnung_auch_bei_fehler(self):
        rechnen = u.ausgeben

        def abbrechen(ort, version, satz):
            if version == "V2":
                raise OSError("Abbruch")
            rechnen(ort, version, satz)

        with TemporaryDirectory() as tmp, patch.object(u, "ausgeben", abbrechen):
            ort = Path(tmp)
            with self.assertRaisesRegex(OSError, "Abbruch"):
                u.durchlauf(ort)
            self.assertFalse((ort / "V2").exists())
            for pfad in (ort / "V1").iterdir():
                self.assertIn(b"Vorzeichenwechsel", pfad.read_bytes())
                self.assertNotIn(b"6880", pfad.read_bytes())
                self.assertNotIn(b"V2/", pfad.read_bytes())
            self.assertEqual(u.summen(u.dateien(ort)), json.loads(
                (h.ROOT / "pilot/h3/nachweis.json").read_bytes())["sha256_rueckzug"])

    def test_fuenf_altlinks_fuenf_ersatzdateien_drei_kontrollen(self):
        with TemporaryDirectory() as tmp:
            ort = Path(tmp) / "probe"
            k = h.probe_sichern(ort)["korrektur"]
            self.assertEqual(k["zurueckgezogen"]["delta_cent"], 6880)
            self.assertEqual(k["prueffassung"]["delta_cent"], -720)
            self.assertIs(k["freigabe"], False)
            self.assertEqual(len(k["betroffen"]), 5)
            self.assertEqual(k["unveraendert"], ["basis.json", "betreuung.json", "quelle.json"])
            for name in k["betroffen"]:
                alt = (ort / "V1" / name).read_text(encoding="utf-8")
                self.assertIn("Zurückgezogen", alt)
                self.assertIn("../V2/" + name, alt)
                self.assertNotIn("6880", alt)
                self.assertIn("gesperrt", (ort / "V2" / name).read_text(encoding="utf-8").lower())
            bestand = u.dateien(ort)
            self.assertEqual(json.loads(bestand.pop("nachweis.json")), k)
            self.assertEqual(u.summen(bestand), k["sha256_nachher"])
            for name in k["unveraendert"]:
                self.assertEqual(k["sha256_vorher"][name], k["sha256_nachher"][name])

    def test_keine_stillen_altstaende(self):
        with TemporaryDirectory() as tmp:
            ort = Path(tmp) / "probe"
            h.probe_sichern(ort)
            for name in ("V1/export.csv", "V2/ansicht.html", "basis.json", "nachweis.json"):
                pfad = ort / name
                original = pfad.read_bytes()
                pfad.write_bytes(b"6880")
                with self.assertRaises(ValueError):
                    h.pruefe_ordner(ort)
                pfad.write_bytes(original)
            (ort / "weitere.csv").write_bytes(b"6880")
            with self.assertRaises(ValueError):
                h.pruefe_ordner(ort)
            with self.assertRaises(FileExistsError):
                h.probe_sichern(ort)
            with self.assertRaises(ValueError):
                u.durchlauf(ort)

    def test_projekt_bleibt_unveraendert(self):
        with self.assertRaises(ValueError):
            h.probe_sichern(h.ROOT / "pilot" / "h3")

    def test_unvollstaendige_abhaengigkeiten(self):
        with patch.dict(u.KETTE, {"export.csv": ["basis.json"]}), self.assertRaises(ValueError):
            h.bericht()


if __name__ == "__main__":
    unittest.main()
