"""Lokale Prüfungen der Suchausgabe und ihrer Grenzen."""
import csv
import tempfile
import unittest
from pathlib import Path

from p05.pruefen import FORM, collect, load, read_votes, verify


class TestSuche(unittest.TestCase):
    def setUp(self):
        self.runs = load("datenbanken") + load("websuche")
        self.records, self.dupes, self.similar = collect(self.runs)
        self.cards = load("lohn") + load("betreuung") + load("weitere")
        self.links = load("zuordnung")

    def test_auswahlfluss(self):
        verify(self.records, self.cards, self.links)
        self.assertEqual((len(self.records), len(self.dupes), len(self.similar)), (468, 32, 68))
        self.assertEqual(len(self.cards), 14)
        self.assertEqual(self.dupes["EL-063"], "EL-062")
        self.assertEqual(self.dupes["W02-001"], "EK-053")
        self.assertEqual(self.dupes["W10-009"], "W10-001")
        self.assertIn(["W10-004", "W10-006"], self.similar)
        self.assertEqual(self.dupes["EL-051"], self.links["N05"]["treffer"])
        self.assertEqual(self.dupes["W10-009"], self.links["N06"]["treffer"])
        self.assertIn("EL-024", self.records)
        self.assertIn("EL-025", self.records)

    def test_unvollstaendiger_export(self):
        self.runs[1]["treffer"].pop()
        with self.assertRaises(ValueError):
            collect(self.runs)

    def test_verschobener_treffer(self):
        self.links["Q27"]["treffer"] = "PK-001"
        with self.assertRaises(ValueError):
            verify(self.records, self.cards, self.links)

    def test_kontrolle_fehlt(self):
        del self.links["Q25"]
        with self.assertRaises(ValueError):
            verify(self.records, self.cards[1:], self.links)

    def test_null_ist_ein_parameter(self):
        self.cards[0]["parameter"] = 0
        with self.assertRaises(ValueError):
            verify(self.records, self.cards, self.links)

    def test_voten_rolle_und_vollstaendigkeit(self):
        key = "EL-001"
        rows = {key: self.records[key]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"
            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(FORM)
                writer.writerow([key, *rows[key], "unklar", "Test", "Test", "A",
                                 "2026-12-20T12:00:00+01:00"])
            self.assertEqual(read_votes(path, "A", rows), {key: "unklar"})
            with self.assertRaises(ValueError):
                read_votes(path, "B", rows)
            with self.assertRaises(ValueError):
                read_votes(path, "A", self.records)
