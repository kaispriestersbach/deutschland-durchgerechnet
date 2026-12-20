"""Gezielte Fehlversuche zur technischen Vorbereitung der unabhängigen Prüfung."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from p11.pruefen import (abgleichen, auswahl, blindprobe, gegenproben, lade,
                         manifest, namenswechsel, pruefe_kohorte, pruefe_verbund,
                         studienhinweis, zeitfenster)


class Gegenproben(unittest.TestCase):
    def test_integration(self):
        self.assertIn("Keine Messung der K1-Minuten", gegenproben()["uebertragung"])

    def test_ausfall(self):
        for fall in ({"weiter": 150000, "unbekannt": None},
                     {"weiter": 150000, "ohne": 0},
                     {"weiter": 150000, "ohne": 0, "unbekannt": 0}):
            with self.subTest(fall=fall), self.assertRaises(ValueError):
                pruefe_kohorte(fall)

    def test_verlagerung(self):
        probe = lade("p06/register.json")["kapazitaetsprobe"]
        for rest, netto, dritte in [(4, 8, 1200), (0, 12, 1200), (0, 8, 0)]:
            with self.subTest(rest=rest, netto=netto, dritte=dritte), self.assertRaisesRegex(ValueError, "Abgänge"):
                pruefe_verbund(((0, 4), (12, rest)), {"netto_plaetze": netto, "dritte": dritte}, probe)

    def test_eltern_sind_keine_kinder(self):
        karte = next(k for k in lade("p05/betreuung.json") if k["id"] == "Q27")
        for ziel in ("K1", "K3", "S1"):
            with self.subTest(ziel=ziel), self.assertRaisesRegex(ValueError, "Zielgruppe"):
                studienhinweis(karte, {"id": ziel, "einheit": "Kind", "wirkung": "gesperrt"})

    def test_verfuegbarkeit(self):
        tag = "2025-02-22"
        self.assertEqual(zeitfenster(tag, tag), "historisch")
        self.assertEqual(zeitfenster("2025-02-23", tag), "Gegenprüfung")
        self.assertEqual(zeitfenster(None, tag), "ungeklärt")

    def test_parteiabhaengige_sonderbehandlung(self):
        namen = lade("p01/register.json")["programme"]
        for index, ersatz in enumerate(((1330, 1500, 6000), "freigegeben", 15001)):
            def fehler(auftrag):
                result = list(blindprobe(auftrag))
                if auftrag["name"] == namen[-1]:
                    result[index] = ersatz
                return tuple(result)

            with self.subTest(index=index), self.assertRaisesRegex(ValueError, "abweichend"):
                namenswechsel(namen, (1350, 1500, 6000), fehler)


class Paket(unittest.TestCase):
    def test_bindung(self):
        with TemporaryDirectory() as ort:
            root = Path(ort).resolve()
            for pfad, rolle in auswahl():
                self.assertTrue(set(rolle.split("/")) <= set("LABDTZ"))
                datei = root / pfad
                datei.parent.mkdir(parents=True, exist_ok=True)
                datei.write_bytes(b"synthetisch")
            vorher = manifest(root)
            (root / "forschung/p11/intern.json").write_bytes(b"keine Uebergabe")
            abgleichen(vorher, manifest(root))
            for feld, wert in (("freigabe", True), ("freigabe", 0), ("status", "geprüft"),
                               ("externes_votum", "KI"), ("paket_sha256", "geändert")):
                with self.subTest(feld=feld), self.assertRaises(ValueError):
                    abgleichen({**vorher, feld: wert}, manifest(root))
            matrix = root / "forschung/p10/matrix.json"
            matrix.write_bytes(b"neu")
            with self.assertRaisesRegex(ValueError, "weicht ab"):
                abgleichen(vorher, manifest(root))
            matrix.unlink()
            with self.assertRaisesRegex(ValueError, "fehlt"):
                manifest(root)
