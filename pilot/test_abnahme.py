from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from pilot.stand.uebergabe import inventar, leere_blaetter, zippen


class Abnahme(unittest.TestCase):
    def test_bestand(self):
        rows = inventar()
        self.assertEqual(len(rows), 50)
        self.assertEqual(len({x["issue"] for x in rows}), 28)
        self.assertTrue(all(x["beleg"] in x["sha256"] for x in rows))
        self.assertTrue(all(x["rolle"] and x["auftrag"] for x in rows))
        self.assertEqual({x["nr"] for x in rows if x["issue"] == 21}, {"30", "31"})

    def test_leere_blaetter(self):
        with TemporaryDirectory() as tmp:
            ziel = Path(tmp)/"test"
            leere_blaetter(ziel)
            self.assertEqual(len(list(ziel.glob("??.md"))), 50)
            self.assertNotIn("[x]", "".join(p.read_text() for p in ziel.glob("*.md")))
            with self.assertRaises(FileExistsError):
                leere_blaetter(ziel)

    def test_getrennte_rollen(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)/"A.zip"
            zippen(p, {"Rolle.txt": b"A"})
            with ZipFile(p) as z:
                self.assertEqual(set(z.namelist()), {"Rolle.txt", "SHA256.txt"})
                self.assertEqual(z.read("Rolle.txt"), b"A")
            with self.assertRaises(FileExistsError):
                zippen(p, {"Rolle.txt": b"B"})
