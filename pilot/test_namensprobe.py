"""Getrennte Ausgaben ohne vorweggenommene Ergebnisse oder Zuordnung in Runde eins."""
from hashlib import sha256
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pilot.designpruefung import namensprobe as n


class Namensprobe(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.material = n.vorlagen(Random(41))
        cls.namen = n.quellen()

    def test_blind(self):
        for rolle in "AB":
            karte = self.material[f"{rolle}/1/{rolle}0.md"]
            self.assertFalse(any(name in karte for name in self.namen))
            self.assertNotIn("150,00", karte)
            self.assertNotIn("nur Rechentest", karte)
            self.assertNotIn("github", karte)
            self.assertEqual(karte.count("[Antwort und Begründung]"), 4)

    def test_einziger_inhaltlicher_unterschied(self):
        self.assertEqual(len(self.material), 17)
        vergleich = self.material["U/vergleich.md"]
        for name in self.namen:
            position = {}
            for rolle in "AB":
                i, = [j for j in range(1, 8)
                      if "– " + name + "\n" in self.material[f"{rolle}/2/{rolle}{j}.md"]]
                position[rolle] = i
                karte = self.material[f"{rolle}/2/{rolle}{i}.md"]
                ohne = karte.replace("Fiktive Zuordnung für diese Aufgabe – " + name + "\n\n", "")
                self.assertEqual(ohne.replace(rolle + str(i), rolle + "0"),
                                 self.material[f"{rolle}/1/{rolle}0.md"])
            self.assertNotEqual(position["A"], position["B"])
            self.assertIn(f"| {name} | A{position['A']} | B{position['B']} |", vergleich)

    def test_stand(self):
        with patch.object(n, "PAKET", "andere Fassung"), self.assertRaises(ValueError):
            n.vorlagen()

    def test_export_und_schutz_vor_ueberschreiben(self):
        with self.assertRaises(ValueError):
            n.schreiben(n.ROOT / "output" / "testprobe", self.material)
        with TemporaryDirectory() as d:
            ziel = Path(d) / "probe"
            n.schreiben(ziel, self.material)
            with self.assertRaises(FileExistsError):
                n.schreiben(ziel, self.material)
            for pfad, text in self.material.items():
                daten = (ziel / pfad).read_bytes()
                self.assertEqual(daten, text.encode())
                if not pfad.startswith("U/"):
                    self.assertIn(sha256(daten).hexdigest(), self.material["U/vergleich.md"])
