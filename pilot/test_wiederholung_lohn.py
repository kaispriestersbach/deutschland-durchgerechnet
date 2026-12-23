"""Messdiagnose für Stundenkürzungen. Kein Abgleich mit empirischen Personenquoten."""
import unittest
from types import SimpleNamespace

try:
    import numpy as np
except ModuleNotFoundError as e:
    raise unittest.SkipTest("Für die Messdiagnose wird NumPy benötigt.") from e

from pilot.pruefungen.lohnmodell.wiederholung import Probe, jahr, messen, zaehlen
from pilot.pruefungen.lohnmodell.robustpfade import Stand


def zustand(zeit, satz, gekuerzt):
    n = len(zeit)
    h = np.array(zeit)
    w = np.full(n, satz)
    return Stand(np.zeros(n, int), w, h, np.zeros(n, int), np.ones(n, bool), h*w,
                 h, w, np.full(n, gekuerzt), np.zeros(n, bool))


class Messung(unittest.TestCase):
    def test_keine_erste_kuerzung(self):
        z = zaehlen(np.zeros((3, 5), bool), np.ones(5, bool))
        self.assertEqual(z["prozent"], 0)
        self.assertIsNone(z["bedingt_prozent"])

    def test_persistenz_erneute_kuerzung_und_wechsel(self):
        # Vier Fälle. 1 hält die Kürzung. 2 verliert eine weitere Stunde.
        # 3 wechselt vor dem zweiten Rückgang. 4 verliert nur eine halbe Stunde.
        basis = zustand([160]*4, 1100, False)
        weg = [zustand([159]*4, 1200, True), zustand([159,158,158,158.5], 1200, True)]
        def paar(proben):
            for z in weg:
                yield basis, Stand(**{k: v[None,:] for k,v in vars(z).items()})

        def normal(z, t, grenze):
            return None, np.full(4,1100), None, np.array([False,False,t == 2,False])

        lauf = SimpleNamespace(panel=SimpleNamespace(vor=1,boden=1200), basis=[basis],
                               paar=paar, normal=normal)
        r = messen(lauf, Probe(grenze=52000))
        self.assertEqual(r["unter"]["regel"]["mindestens_zwei"], 3)
        self.assertEqual(r["unter"]["beides"]["mindestens_zwei"], 2)
        self.assertEqual(r["unter"]["beides_eine_stunde"]["mindestens_zwei"], 1)
        self.assertEqual(r["unter"]["spaetere_regel_mit_lohnplus"]["mindestens_eins"], 0)
        self.assertEqual(r["durchgehend"]["regel"]["n"], 3)

    def test_zwischenbilanz_und_kontrollen(self):
        for y, alt in ((2015,570), (2022,2152)):
            d = jahr(y)
            self.assertEqual(d["referenz"]["bisher_alle_betriebsphasen"], alt)
            for name, a in d.items():
                tmp = a["unter"]
                for key, werte in tmp.items():
                    for feld in ("mindestens_eins","mindestens_zwei","n"):
                        self.assertEqual(sum(a[g][key][feld] for g in ("voll","teil","mini")),
                                         werte[feld])
                self.assertLessEqual(tmp["beides"]["mindestens_zwei"],
                                     tmp["rueckgang"]["mindestens_zwei"])
                self.assertLessEqual(tmp["beides_eine_stunde"]["mindestens_zwei"],
                                     tmp["beides"]["mindestens_zwei"])
                self.assertEqual(tmp["spaetere_regel_mit_lohnplus"]["mindestens_eins"], 0)
                if name.startswith("einmal"):
                    self.assertEqual(tmp["regel"]["mindestens_zwei"], 0)
                if name == "basis":
                    self.assertEqual(tmp["regel"]["mindestens_eins"], 0)
