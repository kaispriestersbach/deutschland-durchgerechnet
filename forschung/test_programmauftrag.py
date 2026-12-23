"""Abdeckung, Trennung von Signalen und Lesarten, Erhalt der alten Pilotfassung."""
from pathlib import Path
import tempfile
import unittest

from programmauftrag import pruefen as p


class Programmauftrag(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.felder, cls.befunde, cls.seiten, cls.vergleiche = p.pruefen()

    def test_jede_pdf_seite_mit_einordnung(self):
        self.assertEqual(len(self.seiten), 644)
        self.assertEqual(len(self.felder), 35)
        self.assertEqual(sum(b["Feld"] in self.felder for b in self.befunde), 496)
        self.assertEqual({b["Auftrag"] for b in self.felder.values()}, set(p.AUFTRAEGE) - {"R0", "R9"})

    def test_prueffaelle_beziehen_sich_auf_die_richtige_seite(self):
        self.assertEqual(len(p.fallanker(self.befunde)), 34)
        with self.assertRaisesRegex(ValueError, "Fallbeleg"):
            p.fallanker([b for b in self.befunde if b["ID"] != "afd-101-MI"])

    def test_fehlt_seite(self):
        with self.assertRaisesRegex(ValueError, "Einordnung"):
            p.seitenindex(self.befunde[1:], self.felder)

    def test_unbekannte_seite_und_feld(self):
        for aenderung in [{"Bis": "178"}, {"Feld": "?"}, {"Programm": "falsch"}]:
            with self.assertRaises(ValueError):
                p.seitenindex([{**self.befunde[0], **aenderung}], self.felder)

    def test_keine_stille_auslassung(self):
        with self.assertRaisesRegex(ValueError, "Einordnung"):
            p.seitenindex(self.befunde + [self.befunde[0]], self.felder)
        with self.assertRaises(ValueError):
            p.eindeutig(self.befunde + [self.befunde[4]], "ID")

    def test_ohne_signal_und_mit_aufzaehlung(self):
        self.assertEqual(p.teilen("Beispiel. Ohne Hinweis? • 100.000 Euro."), [
            "Beispiel.", "Ohne Hinweis?", "• 100.000 Euro."])
        self.assertEqual(p.normieren("Einwan-\nderung und\n Arbeit"), "Einwanderung und Arbeit")
        self.assertEqual(p.teilen(""), [])

    def test_keine_annahme_aus_fehlender_position(self):
        text = p.themen(self.felder, self.befunde)
        self.assertIn("Offen. Kein eigener Beleg", text)
        self.assertEqual((p.ORT / "themen.md").read_text(encoding="utf-8"), text)
        self.assertEqual(text.count("| Programm |"), 35)
        self.assertEqual(text.count("#page="), 496)

    def test_anker_und_unterschiedliche_bezugsgrössen(self):
        v = p.eindeutig(self.vergleiche, "ID")
        self.assertEqual(len(v), 105)
        self.assertEqual(v["V04-afd"]["Seite"], "102")
        self.assertIn("Nettoeinkommens", v["V03-afd"]["Lesart"])
        self.assertIn("48 %", v["V03-spd"]["Lesart"])
        self.assertEqual(v["V09-union"]["Art"], "Q")
        self.assertEqual(v["V15-bsw"]["Art"], "D")

    def test_falsche_fassung_vor_extraktion_stoppen(self):
        with tempfile.TemporaryDirectory() as d:
            q = p.QUELLEN["afd"]
            (Path(d) / q["datei"]).write_bytes(b"falsche Datei")
            with self.assertRaisesRegex(ValueError, "Falsche PDF"):
                p.volltext(Path(d), q)

    def test_keine_rohtexte_im_arbeitsregister(self):
        with self.assertRaisesRegex(ValueError, "output"):
            p.lokal(p.ORT, [], {}, [], [])

    def test_auftraege_im_aktuellen_plan(self):
        plan = (p.WURZEL / "konzept/Entwicklungsplan-0.3.md").read_text(encoding="utf-8")
        for auftrag in p.AUFTRAEGE:
            self.assertIn("| " + auftrag + " ·", plan)
        self.assertIn("Phase −1", plan)
        self.assertNotIn("Phase −1", (p.WURZEL / "konzept/Entwicklungsplan.md").read_text(encoding="utf-8"))
