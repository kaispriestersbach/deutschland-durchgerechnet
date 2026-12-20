"""A2 · Offline-Tests ohne Originale und ohne Zugriff auf das Netz."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from a2.pruefen import (REGISTER, abgleich, einstufung, gegenprobe, lade,
                        normalisiere, originalvergleich, pruefe)


class A2(unittest.TestCase):
    def setUp(self):
        self.daten = lade()
        self.f = {f["id"]: f for f in self.daten["felder"]}

    def test_auswahl(self):
        pruefe(self.daten)
        self.daten["felder"][-1] = self.daten["felder"][0]
        with self.assertRaises(ValueError):
            pruefe(self.daten)

    def test_keine_stimmen_oder_freigaben(self):
        self.daten["stimmen"] = ["A"]
        with self.assertRaises(ValueError):
            pruefe(self.daten)
        self.daten["stimmen"] = []
        self.f["spd-arbeit"]["freigabe"] = True
        with self.assertRaises(ValueError):
            pruefe(self.daten)

    def test_zeitliche_sperre(self):
        self.daten["programme"]["fdp"]["datum"] = "2025-02-23"
        with self.assertRaises(ValueError):
            pruefe(self.daten)

    def test_kein_betrag_aus_verfahren(self):
        f = self.f["union-arbeit"]
        self.assertEqual(f["teilregel"]["status"], "beibehaltung")
        f.update(betrag=15, einheit="Euro je Stunde")
        with self.assertRaises(ValueError):
            pruefe(self.daten)

    def test_leermeldung(self):
        f = self.f["afd-arbeit"]
        self.assertEqual(f["status"], "schweigen")
        seiten = [""] * 22 + ["mindestlohn", "selbstbestimmtes"]
        abgleich(f, seiten)
        seiten[0] = normalisiere("LOHNUNTER-\ngrenze")
        with self.assertRaises(ValueError):
            abgleich(f, seiten)
        f["status"] = "beibehaltung"
        with self.assertRaises(ValueError):
            pruefe(self.daten)

    def test_gegenprobe_erkennt_ungleichbehandlung(self):
        def parteiisch(f):
            return einstufung(f) if f.get("programm") != "afd" else None
        with self.assertRaises(ValueError):
            gegenprobe(self.f["spd-familie"], parteiisch)

    def test_teilregel_und_seiten(self):
        self.f["linke-familie"]["teilregel"]["seite"] = 1
        with self.assertRaises(ValueError):
            pruefe(self.daten)
        with self.assertRaises(ValueError):
            abgleich(self.f["linke-wohnen"], [""] * 7 + ["wohngeld"])

    def test_p08(self):
        self.f["bsw-familie"]["p08"]["vollzug"] = " "
        with self.assertRaises(ValueError):
            pruefe(self.daten)

    def test_kein_abruf_ins_projekt(self):
        with self.assertRaises(ValueError):
            originalvergleich(self.daten, REGISTER.parent, abrufen=True)
        with self.assertRaises(FileNotFoundError):
            originalvergleich(self.daten, REGISTER.parent / "kein-archiv")

    @patch("a2.pruefen.subprocess.run")
    def test_abweichende_datei_niemals_ersetzen(self, abruf):
        with tempfile.TemporaryDirectory() as tmp:
            pfad = Path(tmp) / next(iter(self.daten["programme"].values()))["datei"]
            pfad.write_bytes(b"%PDF-ungeeignet")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                originalvergleich(self.daten, Path(tmp), abrufen=True)
            abruf.assert_not_called()
            self.assertEqual(pfad.read_bytes(), b"%PDF-ungeeignet")
