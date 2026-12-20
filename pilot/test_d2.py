"""Interne technische Vorfassung. Prüft den freigehaltenen Weg ohne Git oder Rohlogs."""
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from pilot.d2.pruefen import (BERICHT, MANIFEST, ROOT, WERKZEUGE, abgleich, bestand, lesen,
                               paket, pruefen, speichern, summe, vergleichen)


class Vorfassung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bericht, cls.dateien = pruefen()

    def test_sperren(self):
        self.assertIs(self.bericht["d1_abgeschlossen"], False)
        self.assertIs(self.bericht["dp_freigabe"], False)
        self.assertIs(self.bericht["pruefung"]["pilotfreigabe"], False)
        self.assertEqual(self.bericht["pruefung"]["haushalte"], 24)
        self.assertEqual(self.bericht["pruefung"]["b2_sperren"], ["H08", "H09", "H10", "H11", "H12"])
        self.assertEqual(json.loads(self.dateien[BERICHT]), self.bericht)

    def test_manifest_bietet_keinen_freigabeschalter(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp) / MANIFEST
            pfad.parent.mkdir(parents=True)
            pfad.write_text(json.dumps({**bestand(), "dp_freigabe": True}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Prüfliste"):
                bestand(Path(tmp))

    def test_aenderung_und_zusatzdatei(self):
        probe = {"pilot/b4/faelle.json": b"0"}
        erwartet = {k: summe(v) for k, v in probe.items()}
        abgleich(probe, erwartet)
        for fremd in [{}, {**probe, "lokal.log": b""}, {"pilot/b4/faelle.json": b"null"}]:
            with self.assertRaises(ValueError):
                abgleich(fremd, erwartet)

    def test_keine_verweise(self):
        with TemporaryDirectory() as tmp:
            ort = Path(tmp)
            (ort / "beispiel").symlink_to(ROOT / MANIFEST)
            for name in ("beispiel", "../lokal", "/a", "C:/a", "a\\b"):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    lesen(ort, name)

    def test_archiv_nur_mit_freien_prueffeldern(self):
        daten = paket(self.dateien)
        self.assertEqual(daten, paket(dict(reversed(list(self.dateien.items())))))
        erlaubt = set(self.bericht["sha256_quellen"]) | set(self.bericht["sha256_ausgaben"])
        erlaubt.update((*WERKZEUGE, BERICHT))
        with ZipFile(BytesIO(daten)) as archiv:
            self.assertEqual(archiv.namelist(), sorted(erlaubt))
            for info in archiv.infolist():
                self.assertEqual(info.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertNotRegex(info.filename, r"(^|/)(\.git|\.env|\.venv|node_modules|build|d1|__pycache__)(/|$)")
                self.assertNotIn(Path(info.filename).suffix, {".log", ".pdf", ".sav", ".dta", ".png"})
                self.assertEqual(archiv.read(info), self.dateien[info.filename])

    def test_exportsperre_bei_defekt(self):
        with TemporaryDirectory() as tmp:
            ziel = Path(tmp) / "probe.zip"
            daten = paket(self.dateien)
            speichern(ziel, daten)
            vergleichen(ziel, daten)
            with self.assertRaises(FileExistsError):
                speichern(ziel, daten)
            for defekt in (daten[:-1], b"X" + daten[1:]):
                with self.assertRaises(ValueError):
                    vergleichen(ziel, defekt)

    def test_lohn_unbekannt_und_belegter_nullwert(self):
        faelle = json.loads(self.dateien["ergebnisse/b4.json"])["haushalte"]
        self.assertEqual(faelle[20]["werte"]["brutto_cent"], 0)
        self.assertIsNone(faelle[21]["werte"]["brutto_cent"])
        self.assertTrue(faelle[21]["offen"]["/brutto_cent"]["grund"])
