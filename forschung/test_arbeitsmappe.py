import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from p07 import arbeitsmappe as a


class Arbeitsmappe(unittest.TestCase):
    def setUp(self):
        self.karten = a.karten()

    def test_instrumente(self):
        self.assertEqual(len(self.karten), 58)
        for i, karte in self.karten.items():
            self.assertTrue(karte["beobachtung"])
            self.assertEqual({x["id"] for x in karte["datenwege"]}, set(karte["blatt"]["p03"]))
            z = a.vorlage(karte)
            self.assertIsNone(a.auswerten(karte, z)["rechenprobe"])
            probe = a.planung.beispiel(karte["blatt"])
            z["eingaben"].update(probe["beispiel"])
            if i in ("E2", "P4"):
                z["klassengrenzen_prozent"] = [0, 20, 40, 60, 80, 100]
            d = a.auswerten(karte, z)
            self.assertEqual(d["rechenprobe"]["start_je_gruppe"], probe["start_je_gruppe"])
            self.assertEqual(d["offene_belege"], list(a.BELEGE))
            z["belege"] = dict.fromkeys(a.BELEGE, "Test")
            d = a.auswerten(karte, z)
            self.assertFalse(d["nachweise_geprueft"])
            self.assertIsNone(d["mindestfallzahl"])
            self.assertEqual(d["vergleich"], "gesperrt")
            self.assertEqual(d["wirkung"], "gesperrt")

    def test_klassierung(self):
        k = self.karten["P4"]
        z = a.vorlage(k)
        z["eingaben"].update(a.planung.beispiel(k["blatt"])["beispiel"])
        self.assertIn("klassengrenzen_prozent", a.auswerten(k, z)["offene_parameter"])
        for grenzen in ([0, 100], [0, 1, 2, 3, 4, 99], [0, 20, 30, 30, 50, 100], [0, True, 2, 3, 4, 100]):
            with self.assertRaises(ValueError):
                a.auswerten(k, dict(z, klassengrenzen_prozent=grenzen))

    def test_version_und_zuordnung(self):
        k = self.karten["S7"]
        for ersatz in (dict(id="K1"), dict(karte_sha256="X"), dict(freigabe=True), dict(belege={})):
            with self.assertRaises(ValueError):
                a.auswerten(k, dict(a.vorlage(k), **ersatz))
        with self.assertRaises(ValueError):
            json.loads('{"S1":1,"S1":2}', object_pairs_hook=a.eindeutig)

    def test_export_und_wiedervorlage(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)/"pruefung"
            a.schreiben(p, None)
            with (p/"Uebersicht.tsv").open() as f:
                self.assertEqual(len(list(csv.DictReader(f, delimiter="\t"))), 58)
            daten = json.loads((p/"eingaben.json").read_bytes())
            with self.assertRaises(FileExistsError):
                a.schreiben(p, daten)
            daten["S7"]["eingaben"].update(halbbreite=.05, ruecklauf=1, designeffekt=1)
            a.schreiben(p.parent/"neu", daten)
            d = json.loads((p.parent/"neu/pruefung.json").read_bytes())
            self.assertEqual(d["S7"]["rechenprobe"]["start_je_gruppe"], 385)
            self.assertIsNone(d["R4"]["rechenprobe"])
