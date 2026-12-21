from datetime import date, timedelta
from itertools import product
import unittest

from p07 import teilhabe as t


def merkmale(fragen, n):
    return {f: ("zu_teuer" if i < n else "verfuegbar") for i, f in enumerate(fragen)}


def person(i, alter, n, gewicht=1):
    return dict(id=i, alter=alter, gewicht=gewicht,
                merkmale=merkmale(t.PERSON, n) if alter >= 16 else None)


def familie(n, *mitglieder):
    return dict(merkmale=merkmale(t.HAUSHALT, n), mitglieder=list(mitglieder))


class Teilhabe(unittest.TestCase):
    def test_kind_braucht_drei_gemeinsame(self):
        for h, p in product(range(8), range(7)):
            f = familie(h, person("A", 16, p), person("K", 15, 0))
            b = t.s7([f])["beantwortet"]
            for gruppe, status in [("ab16", h+p >= 7), ("unter16", h >= 3 and h+p >= 7)]:
                self.assertEqual(b[gruppe]["grenzen"], [int(status)]*2)

    def test_genau_die_haelfte_ohne_personengewichtung(self):
        f = familie(3, person("A", 29, 4), person("B", 28, 0, 7), person("K", 15, 0, 2))
        d = t.s7([f])["beantwortet"]
        self.assertEqual(d["unter16"]["grenzen"], [1, 1])
        self.assertEqual(d["alle"]["grenzen"], [.3, .3])
        self.assertEqual(d["ab16"]["grenzen"], [.125, .125])

    def test_fehlende_nicht_als_entbehrung(self):
        f = familie(3, person("A", 18, 4), person("B", 40, 0),
                    person("C", 60, 0), person("K", 12, 0))
        f["mitglieder"][2]["merkmale"] = dict.fromkeys(t.PERSON, None)
        d = t.s7([f])
        self.assertEqual(d["beantwortet"]["unter16"]["grenzen"], [1, 1])
        self.assertEqual(d["ausfallgrenze"]["unter16"]["grenzen"], [0, 1])
        f["mitglieder"][0]["merkmale"]["kleidung"] = "anderer_grund"
        self.assertEqual(t.s7([f])["beantwortet"]["unter16"]["grenzen"], [0, 0])

    def test_ohne_auskunftsperson(self):
        d = t.s7([familie(3, person("K", 10, 0))])["beantwortet"]
        self.assertIsNone(d["ab16"]["grenzen"])
        self.assertEqual(d["unter16"]["grenzen"], [0, 1])

    def test_sperren(self):
        p = person("1", 16, 0)
        for f in ([], [familie(1, p), familie(3, p)], [familie(1, dict(p, alter=15))],
                  [familie(3, dict(p, gewicht=0))], [familie(3, dict(p, merkmale={}))],
                  [familie(3, dict(p, merkmale=dict.fromkeys(t.PERSON, True)))]):
            with self.assertRaises(ValueError):
                t.s7(f)

    def test_teilnahmetage(self):
        tage = {(date(2016, 1, 31)-timedelta(days=i)).isoformat(): [False, False] for i in range(1, 29)}
        tage.update({"2016-01-30": [True, True], "2016-01-29": [None, True], "2016-01-28": [None, False]})
        self.assertEqual(t.g3("2016-01-31", tage), dict(vor_ort=[1, 3], digital=[2, 2], gemeinsam=[2, 3]))
        tage.pop("2016-01-29")
        with self.assertRaises(ValueError):
            t.g3("2016-01-31", tage)

    def test_reserve(self):
        self.assertEqual(t.r3(1000, 0, 2500), -1500)
        self.assertIsNone(t.r3(500, None, 1000))
        with self.assertRaises(ValueError):
            t.r3(0, -1, 0)

    def test_frist_und_grund(self):
        z = dict(id="1", art="energie", frist="2015-02-01", bezahlt="2015-02-02", geldmangel=True)
        for a, status in [({}, True), (dict(frist="2015-01-31"), False), (dict(geldmangel=None), None),
                          (dict(bezahlt="2015-02-01"), False), (dict(geldmangel=False), False),
                          (dict(bezahlt=None), True), (dict(frist=None), None)]:
            self.assertIs(t.r4("2016-01-31", [dict(z, **a)], vollstaendig=True), status)
        self.assertIsNone(t.r4("2016-01-31", [], vollstaendig=False))
        with self.assertRaises(ValueError):
            t.r4("2016-01-31", [z, z], vollstaendig=True)
        with self.assertRaises(ValueError):
            t.r4("2016-01-31", [dict(z, bezahlt="2016-02-01")], vollstaendig=True)
