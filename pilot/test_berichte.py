from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pilot.literatur.berichte import bibliography, footnotes, pages


class Berichte(unittest.TestCase):
    def test_hash_vor_extraktion(self):
        with TemporaryDirectory() as tmp:
            (Path(tmp) / "Q38.pdf").write_bytes(b"falsche Fassung")
            with self.assertRaisesRegex(ValueError, "Fassung"):
                pages(Path(tmp), "Q38")

    def test_fundstellen_auch_bei_gleicher_doi(self):
        def page(size):
            return "Kopf\n" + "\n".join(
                ("—" if i else "Name") + " (2020). Titel. DOI: 10.1234/te\n  st."
                for i in range(size))
        book = {i: page(n) for i, n in enumerate((23, 25, 22, 16), 38)}
        items = dict(bibliography(book))
        self.assertEqual(len(items), 86)
        self.assertEqual(items["R-Q38-38-02"][0], "Name (2020). Titel")
        self.assertEqual(items["R-Q38-41-16"][2], "10.1234/test")
        book[40] = page(21)
        with self.assertRaisesRegex(ValueError, "Umbruch"):
            dict(bibliography(book))

    def test_vorbericht_bleibt_getrennt(self):
        book = {10: "Olszenka Schößler", 46: "Bildung in Deutschland 2016",
                52: "10.36189/DJI202518 Codierungsfehlers", 56: "Arbeitsgruppe Frühe Bildung"}
        result = dict(footnotes(book, {33: "Erratum Ausgabe 09"}))
        self.assertEqual(len(result), 6)
        self.assertNotEqual(result["R-N06-12a"][2], result["R-N06-12b"][2])
        with self.assertRaisesRegex(ValueError, "Beleg"):
            dict(footnotes(book, {33: "anderer Bericht"}))
