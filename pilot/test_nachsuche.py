from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from pilot.literatur.nachsuche import crossref, web


class Nachsuche(unittest.TestCase):
    def test_suchlauf(self):
        rows, links = web()
        self.assertEqual((len(links), len(rows)), (96, 85))
        self.assertEqual(links["DL1-003"], "DL1-002")
        self.assertEqual(set(links.values()), set(rows))
        self.assertTrue(all(not r[2] for r in rows.values()))

    def test_falsche_registerfassung(self):
        with TemporaryDirectory() as tmp:
            (Path(tmp) / "Q25.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "Register"):
                crossref(Path(tmp))
