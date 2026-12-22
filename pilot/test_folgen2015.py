"""Gegenproben für die Offline-Ansicht."""
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import folgen as f


class Ansicht(TestCase):
    def test_nachkaeufe(self):
        from pilot.pruefungen.lohn2015.ruecktest.simulation import aufschub
        h = aufschub.versuch(2, 2)
        with self.assertRaises(ValueError):
            f.nachkaeufe(h, {})
        h["n"] = 4608
        paare = {"bestand": {v: {"verzicht_cent": [None, None,
                   q["0"]["beides"]["luecke_cent"]["mit"]]} for v, q in h["vergleich"].items()}}
        d = f.nachkaeufe(h, paare)
        self.assertEqual(len(d["miete_zuerst"]), 3)
        h["vergleich"]["kredit"]["50"]["beides"]["offen_cent"]["mit"] += 1
        with self.assertRaises(ValueError):
            f.nachkaeufe(h, paare)

    def test_paarung(self):
        h = f.resilienz.versuch(2, 2)
        with self.assertRaises(ValueError):
            f.panel(h)
        # Replizierte Kunstfälle für den Nenner des Berichts.
        faktor = 4608//h["panel"]["n"]
        h["panel"]["n"] *= faktor
        for varianten in h["panel"]["vergleich"].values():
            for pfade in varianten.values():
                for daten in pfade.values():
                    for x in daten.values():
                        x["anzahl"] = {k: v*faktor for k, v in x["anzahl"].items()}
        self.assertEqual(f.panel(h)["sofort"]["null"]["belastet"], [0, 0, 0])
        h["panel"]["vergleich"]["bestand"]["kredit"]["beides"]["belastet"]["ohne"] += .001
        with self.assertRaises(ValueError):
            f.panel(h)

    def test_ergebnis_und_register(self):
        g = f.g
        audit = f.ereignisse.audit()
        with patch.object(g.s, "N", 20):
            d = dict(n=20, register=audit, freigabe=False, empirisch=None,
                     historischer_radius_cent=None, unabhaengig_verblindet=False,
                     zugelassen=0, raster=g.rechnen([(None, False, None)]*20))
            self.assertEqual(f.vergleich(d, audit)["zeit"][0], [20, 0, 0])
            with self.assertRaises(ValueError):
                f.vergleich(d, dict(audit, register_sha256=""))
            d["historischer_radius_cent"] = 0
            with self.assertRaises(ValueError):
                f.vergleich(d, audit)
            d["historischer_radius_cent"] = None
            d["raster"]["zeit"].pop()
            with self.assertRaises(ValueError):
                f.vergleich(d, audit)
