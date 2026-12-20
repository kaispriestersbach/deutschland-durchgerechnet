"""Ausschließlich erfundene Voten und Berichte."""
import csv
import tempfile
import unittest
from pathlib import Path

from p05.volltext import FORM, FULL, REPORT, references, resolve


class TestVolltext(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.ref = ["B001", "T1|T2", "Testfassung", "https://example.org/1"]
        self.expected = {"B001": self.ref}

    def file(self, role, rows, fields=FULL):
        path = self.root / (role + ".csv")
        with path.open("w", encoding="utf-8", newline="") as file:
            out = csv.writer(file)
            out.writerow(fields)
            out.writerows(rows)
        return path

    def vote(self, role, choice, family="", reason="", access="", day=2):
        return self.file(role, [[*self.ref, family, reason, access, role, choice,
                                 "Begründung", "Fundstelle", f"2026-01-0{day}T08:30:00+01:00"]])

    def test_fehlender_text_kein_ausschluss(self):
        paths = [self.vote(r, "fehlt", access="Bibliothek") for r in "AB"]
        stats, _ = resolve(paths, self.expected, True)
        self.assertEqual(stats["offen"], ["B001"])
        self.assertEqual(stats["ausschluesse"], {})
        with self.assertRaises(ValueError):
            resolve([self.vote("A", "fehlt"), paths[1]], self.expected, True)

    def test_zwei_quellen_ein_bericht(self):
        path = self.file("liste", [self.ref], REPORT)
        rows, _ = references(path, {"T1", "T2"})
        self.assertEqual(rows, self.expected)
        for group in ({"T1"}, {"T1", "T2", "T3"}):
            with self.assertRaises(ValueError):
                references(path, group)

    def test_unterschiedliche_familien_und_drittes_votum(self):
        paths = [self.vote(r, "einschluss", family="Studie" + r) for r in "AB"]
        stats, _ = resolve(paths, self.expected, True)
        self.assertEqual(stats["zaehlung"], {"dissens": 1})
        self.assertFalse(stats["familien"])
        with self.assertRaises(ValueError):
            resolve(paths + [self.vote("D", "einschluss", "StudieA", day=1)], self.expected, True)
        final, _ = resolve(paths + [self.vote("D", "einschluss", "StudieA", day=3)],
                           self.expected, True)
        self.assertEqual(final["familien"], ["StudieA"])
        self.assertEqual(final["an_D"], ["B001"])
        self.assertEqual(final["offen"], [])
        self.assertEqual(stats["sha256"]["A"], final["sha256"]["A"])

    def test_keine_umschreibung_durch_d(self):
        paths = [self.vote(r, "ausschluss", reason="ziel") for r in "AB"]
        stats, _ = resolve(paths, self.expected, True)
        self.assertEqual(stats["ausschluesse"], {"B001": "ziel"})
        with self.assertRaises(ValueError):
            resolve(paths + [self.vote("D", "einschluss", "Familie")], self.expected, True)

    def test_kein_ausschluss_wegen_richtung_oder_zugang(self):
        for reason in ("", "negativ", "nicht signifikant", "fehlt"):
            with self.assertRaises(ValueError):
                resolve([self.vote(r, "ausschluss", reason=reason) for r in "AB"],
                        self.expected, True)

    def test_titelkonflikt_bleibt_offen(self):
        expected = {"T1": ["T1", "Titel", "https://example.org/1", ""]}
        paths = [self.file(r, [[*expected["T1"], vote, "Test", "S. 1", r,
                                "2026-01-02T18:00:00+01:00"]], FORM)
                 for r, vote in (("A", "weiter"), ("B", "ausschluss"))]
        stats, _ = resolve(paths, expected)
        self.assertEqual(stats["offen"], ["T1"])
        with self.assertRaises(ValueError):
            resolve([paths[0], paths[0]], expected)
