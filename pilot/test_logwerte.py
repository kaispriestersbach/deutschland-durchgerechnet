from unittest import TestCase

from pilot.logwerte import bericht, luecke


class LogIdentitaet(TestCase):
    def test_tabellen(self):
        r = bericht()
        self.assertEqual(r["Q35_juli"]["rest"], 0.0001)
        self.assertEqual(r["Q35_oktober"]["rest"], 0)
        self.assertEqual(r["Q36_anteilseinheit"]["rest"], -0.009)
        self.assertFalse(r["Q36_anteilseinheit"]["vereinbar"])
        self.assertTrue(all(v["parameter"] is None for v in r.values()))

    def test_rundungsgrenze(self):
        self.assertTrue(luecke([0, 0.0003, 0], 4, 2)["vereinbar"])
        self.assertFalse(luecke([0, -0.0004, 0], 4, 2)["vereinbar"])
