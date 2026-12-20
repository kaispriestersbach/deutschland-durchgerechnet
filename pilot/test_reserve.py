from unittest import TestCase
from pilot.reserve import kasse, probe


class Liquiditaet(TestCase):
    def test_zeitpunkt(self):
        r = probe()["faelle"]
        for key in ["sofort", "spaet"]:
            self.assertEqual(r[key]["62000"]["saldo_cent"]["2025-04"], 2000)
        self.assertEqual(r["sofort"]["62000"]["zusaetzliche_reserve_cent"], 0)
        self.assertEqual(r["spaet"]["62000"]["zusaetzliche_reserve_cent"], 12000)
        self.assertEqual(r["kein_antrag"]["62000"]["zusaetzliche_reserve_cent"], 18000)
        self.assertIsNone(r["beleg_fehlt"]["62000"]["zusaetzliche_reserve_cent"])
        self.assertEqual(r["spaet"]["56000"]["zusaetzliche_reserve_cent"], 0)
        self.assertEqual(r["spaet"]["65000"]["zusaetzliche_reserve_cent"], 18000)

    def test_ausgleich_und_luecke(self):
        rest = {"2025-04": 76000, "2025-03": 56000, "2025-02": 56000}
        kosten = dict.fromkeys(rest, 62000)
        for start in [0, 11999, 12000, 12001]:
            self.assertEqual(kasse(rest, kosten, start)["zusaetzliche_reserve_cent"], max(0, 12000-start))
        rest["2025-03"] = None
        r = kasse(rest, kosten)
        self.assertIsNone(r["saldo_cent"]["2025-04"])
        self.assertIsNone(r["zusaetzliche_reserve_cent"])
        self.assertEqual(r["bereits_belegter_mindestbedarf_cent"], 6000)
        with self.assertRaises(ValueError):
            kasse(rest, {})
