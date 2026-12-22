from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import dynamik as d


class Dynamik(TestCase):
    def test_zeitpunkt_und_centgrenzen(self):
        def minimum(werte, anteil):
            return d.reserve([dict(bedarf_cent=100, verfuegbar_cent=100+x) for x in werte], anteil)
        self.assertEqual(minimum([-50, 50], 100), 50)
        self.assertEqual(minimum([50, -50], 100), 0)
        self.assertEqual(minimum([51, -50], 50), 25)
        self.assertEqual(minimum([50, -50], 0), 50)
        with self.assertRaises(ValueError):
            minimum([], 100)
        with self.assertRaises(ValueError):
            minimum([1.5], 50)

    def test_anfangsbestand_reicht_genau(self):
        for haushalt in d.l.beispiele().values():
            for beispiel in haushalt.values():
                for anteil, minimum in d.beispiel(beispiel)["reserve"].items():
                    def reicht(anfang):
                        for z in beispiel["monate"]:
                            diff = z["verfuegbar_cent"]-z["bedarf_cent"]
                            anfang += diff if diff < 0 else (diff*anteil)//100
                            if anfang < 0:
                                return False
                        return True
                    self.assertTrue(reicht(minimum))
                    if minimum:
                        self.assertFalse(reicht(minimum-1))

    def test_auszahlung_und_saldo(self):
        v = d.l.beispiele()["alleinerziehend"]["verzoegert"]
        self.assertEqual(d.beispiel(v)["reserve"], {0: 314644, 50: 199586, 100: 84934})
        v["monate"][1]["offen_cent"] += 1
        with self.assertRaises(ValueError):
            d.beispiel(v)
        v["monate"].pop()
        with self.assertRaises(ValueError):
            d.beispiel(v)

    def test_nenner(self):
        b = dict(alle=100, richtig=0, falsch=10, offen_trotz_wahl=70, gesperrt=20)
        self.assertEqual(d.zaehler(b, 100, 80), [0, 10, 70, 20])
        for n, t in [(80, 80), (100, 100)]:
            with self.assertRaises(ValueError):
                d.zaehler(b, n, t)

    def test_zwilling(self):
        s = d.s
        a = {u: s.pruefen(s.festlegen(20, v), v) for u, v in s.UMGEBUNG.items()}
        bericht = dict(n=20, umgebungen=a)
        self.assertEqual(set(d.schocks(bericht)), set(s.UMGEBUNG))
        b = a["branche"]["wirkung"]["branche"]["eng"]
        b["zwilling"] = b["plus"]
        with self.assertRaises(ValueError):
            d.schocks(bericht)
