from datetime import date
import unittest
from pilot.e1.rechte import vorlage, pruefen, eindeutig


class Rechte(unittest.TestCase):
    def setUp(self):
        self.b, self.d = vorlage()
        self.t = date(2026, 12, 22)

    def test_inventar(self):
        self.assertEqual(len(pruefen(self.d, self.t)["luecken"]), 63)
        self.d["felder"].popitem()
        with self.assertRaises(ValueError):
            pruefen(self.d, self.t)

    def test_status(self):
        key = "L1-VE/gesamtbrutto_eur"
        zeile = self.d["felder"][key]
        zeile["entscheidung"] = "oeffentliche_referenz"
        with self.assertRaises(ValueError):
            pruefen(self.d, self.t)
        zeile["entscheidung"] = "zusage_dokumentiert"
        d = pruefen(self.d, self.t)
        self.assertFalse(d["falldaten"] or d["freigabe"])
        self.assertIn("fachliche_und_vertragliche_pruefung", d["luecken"]["felder/"+key])

    def test_wiedervorlage(self):
        r = self.d["produkte"]["VE"]
        r.update(pruefdatum="2026-01-03", wiedervorlage="2026-12-22")
        self.assertIn("erneut_pruefen", pruefen(self.d, self.t)["luecken"]["produkte/VE"])
        r.update(pruefdatum="2027-01-01")
        with self.assertRaises(ValueError):
            pruefen(self.d, self.t)

    def test_fassung(self):
        self.d["basis_sha256"] = ""
        with self.assertRaises(ValueError):
            pruefen(self.d, self.t)
        with self.assertRaises(ValueError):
            eindeutig([("VE", None), ("VE", None)])
