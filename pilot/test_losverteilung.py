from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import unittest

from pilot.g7.losverteilung import auswertung, bericht, gemeinsam, WEGE


class Losverteilung(unittest.TestCase):
    def test_vollstaendige_rangfolgen(self):
        for key, n in (("agenten", 20), ("los_fest", 13)):
            counts = Counter()
            for direkt in combinations(range(n), 10):
                # Die ersten drei Plätze in der Spätdienst-Reihenfolge sind zulässig.
                ids = sorted(set(range(n)) - set(direkt))[:3]
                folge = sorted(direkt + tuple(ids))
                counts[tuple(len(set(folge[:m]) & set(ids)) for m in (8, 12))] += 1
            self.assertEqual(gemeinsam(key, 3), {k: F(v, sum(counts.values()))
                                                 for k, v in counts.items()})

    def test_grenzen(self):
        for i in range(11):
            a = [auswertung(w, i) for w in WEGE]
            self.assertEqual(len({x["erwartete_wartemonate"]["gesamt"] for x in a}), 1)
        for i in [0, 10]:
            self.assertEqual(auswertung("agenten", i), auswertung("los_fest", i))
        for i in [True, -1, 11]:
            with self.assertRaises(ValueError):
                gemeinsam("agenten", i)

    def test_ungleiche_chancen(self):
        d = bericht()
        self.assertFalse(d["freigabe"])
        r = d["rechte"]["3"]
        self.assertEqual(r["los_fest"]["chance_diensttausch_je_kind"], ["12/13"]*3+["0"]*7)
        self.assertEqual(len(set(r["agenten"]["chance_diensttausch_je_kind"])), 1)
        self.assertEqual(r["warteschlange"]["erwartete_wartemonate"]["gesamt"], "28/5")
