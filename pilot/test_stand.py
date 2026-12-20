"""Abgleich des datierten Projektstands und der portablen Offline-Dateien."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

from pilot.stand import bauen as stand


class Projektstand(TestCase):
    def test_aufgaben(self):
        daten = stand.aufgaben()
        self.assertEqual(len(daten), 48)
        self.assertEqual({a["nummer"] for a in daten}, set(range(1,49)))
        self.assertEqual(len({a["id"] for a in daten}), 48)
        self.assertEqual(sum(bool(a["weiter"]) for a in daten), 28)
        self.assertEqual({a["phase"] for a in daten}, set(range(9)))
        for a in daten:
            ordner = "forschung" if a["phase"] == 0 else "pilot"
            ort = stand.HIER.parents[1] / ordner / a["id"].lower().replace("-", "") / "README.md"
            self.assertTrue(ort.is_file(), ort)
        self.assertEqual(stand.render(), (stand.HIER / "index.html").read_text(encoding="utf-8"))

    def test_paket(self):
        with TemporaryDirectory() as ort:
            a, b = [Path(ort) / f"{n}.zip" for n in "ab"]
            for p in (a, b):
                stand.paket(p)
            self.assertEqual(a.read_bytes(), b.read_bytes())
            with self.assertRaises(FileExistsError):
                stand.paket(a)
            with ZipFile(a) as z:
                self.assertEqual(set(z.namelist()), {"START.txt", "SHA256.txt", "stand/index.html"}
                                 | {url for url, *_ in stand.KARTEN})
                for zeile in z.read("SHA256.txt").decode().splitlines():
                    soll, name = zeile.split("  ")
                    self.assertEqual(sha256(z.read(name)).hexdigest(), soll)
