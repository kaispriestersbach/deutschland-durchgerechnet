"""Tagebuch und Ansichten mit vollständig sichtbarem Rechenweg."""
import unittest
from pilot.zeit import bauen as z


class Zeitbild(unittest.TestCase):
    def test_ausgabe(self):
        seite = z.render()
        self.assertEqual(seite, (z.HIER / "zeit.html").read_text(encoding="utf-8"))
        self.assertEqual(seite.count("<td>24:00</td>"), 6)
        self.assertEqual(seite.count("Parallel 17:00–17:30"), 3)
        self.assertIn("76 Minuten Unterschied am Tag", seite)
        self.assertEqual(((29-20)*60+18-26)/7, 76)
        self.assertIn("Offen · Wirkung im Beispiel", seite)

    def test_tageswechsel(self):
        self.assertEqual(z.ab_vier([[0, 360, "Z4"], [1320, 1440, "Z4"]]),
                         [(0, 120, "Z4"), (1080, 1200, "Z4"), (1200, 1440, "Z4")])
        self.assertEqual([z.zeitpunkt(t) for t in (0, 600, 1200, 1440)],
                         ["04:00", "14:00", "00:00", "04:00"])

    def test_minutengenau(self):
        d = z.pruefe(z.bericht())
        self.assertIsNone(d["gesamtindex"])
        self.assertEqual(d["freigegebene_wirkungen"], [])
        for v, soll in dict(basis=[210,60], wechsel=[270,0], kita=[210,0]).items():
            for name, zeit in zip(z.PERSONEN, soll):
                f = d["zeit"]["varianten"][v][name]
                def minuten(key):
                    return [(m, k) for a,b,k in z.ab_vier(f[key]) for m in range(a,b)]
                haupt = minuten("haupt")
                self.assertEqual([m for m,k in haupt], list(range(1440)))
                sorge = {m for m,k in haupt + minuten("parallel") if k == "Z3"}
                self.assertEqual(len(sorge), zeit)
                self.assertEqual(f["sorge_eindeutig"], zeit)
