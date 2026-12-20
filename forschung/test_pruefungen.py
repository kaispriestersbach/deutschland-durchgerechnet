"""Negativtests für die Arbeitsunterlagen aus P01 bis P03, ohne Netz und Mikrodaten."""

import json
from pathlib import Path
import unittest

from p01.pruefung import pruefe_rollen, zeitlich_zulaessig
from p03.pruefen import pruefe_katalog
from pruefen import check_models

HERE = Path(__file__).resolve().parent


def lade(pfad):
    return json.loads((HERE / pfad).read_text(encoding="utf-8"))


class TestForschungsauftrag(unittest.TestCase):
    def test_interessenkonflikte(self):
        rollen = {rolle: rolle for rolle in "LABDTZU"}
        pruefe_rollen(rollen)
        for rolle, andere in (("U", "T"), ("U", "L"), ("A", "B"), ("D", "B"), ("A", "L")):
            with self.subTest(rolle=rolle, andere=andere), self.assertRaises(ValueError):
                pruefe_rollen({**rollen, rolle: rollen[andere]})

    def test_zeitliche_abgrenzung(self):
        tag = lade("register.json")["historischer_stichtag"]
        self.assertFalse(zeitlich_zulaessig(None, tag))
        self.assertFalse(zeitlich_zulaessig("2025-02-23", tag))
        self.assertTrue(zeitlich_zulaessig("2025-02-22", tag))


class TestModellinventar(unittest.TestCase):
    def test_doppelte_modelle(self):
        register = lade("register.json")
        register["modelle"].append(register["modelle"][0])
        with self.assertRaisesRegex(ValueError, "Kandidaten"):
            check_models(register)


class TestKatalog(unittest.TestCase):
    def setUp(self):
        self.katalog = lade("p03/katalog.json")
        self.register = lade("register.json")

    def test_wissensstand(self):
        self.katalog["quellen"]["SOEP"]["historisch"] = "vorher"
        with self.assertRaisesRegex(ValueError, "Zeitbezug"):
            pruefe_katalog(self.katalog, self.register)

    def test_unbelegte_genehmigung(self):
        self.katalog["quellen"]["PASS"]["zugang"] = "genehmigt"
        with self.assertRaisesRegex(ValueError, "Zugangsstatus"):
            pruefe_katalog(self.katalog, self.register)

    def test_fehlender_indikator(self):
        self.katalog["felder"] = [f for f in self.katalog["felder"] if f["indikator"] != "K1"]
        with self.assertRaisesRegex(ValueError, "Indikatoren"):
            pruefe_katalog(self.katalog, self.register)

    def test_leere_alternative(self):
        self.katalog["felder"][0]["alternative"] = " "
        with self.assertRaisesRegex(ValueError, "alternative"):
            pruefe_katalog(self.katalog, self.register)


if __name__ == "__main__":
    unittest.main()
