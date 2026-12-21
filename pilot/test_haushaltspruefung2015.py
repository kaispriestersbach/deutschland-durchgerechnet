"""Offline-Tests der Übergabe an externe Rechner und der veröffentlichten Grenzwerte."""
from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import haushaltspruefung as h
from pilot.pruefungen.lohn2015.ruecktest.simulation import pruefbericht, wohngeldabgleich as w


class Haushaltspruefung(TestCase):
    dezember = h.Fall(2015, 12, "allein", (125000,), 35000, 44000, 2)

    def test_besetzung(self):
        panel = list(h.faelle())
        self.assertEqual(panel, list(h.faelle()))
        self.assertEqual(len(set(panel)), 10000)
        n = Counter((f.jahr, f.monat, f.typ) for f in panel)
        self.assertEqual(len(n), 20)
        self.assertEqual(set(n.values()), {500})
        self.assertEqual({f.stufe for f in panel}, set(range(1, 7)))
        self.assertEqual(sum(len(list(h.loehne(f))) for f in panel), 14050)

    def test_uebergabe(self):
        def werte(*jobs, typ="allein"):
            return list(h.loehne(self.dezember._replace(jobs=jobs, typ=typ)))
        self.assertEqual(werte(20000, 25000), [])
        self.assertEqual(werte(20000, 25001), [(20000, 1), (25001, 6)])
        self.assertEqual(werte(45000, 45001, typ="ein_elternteil"), [(45001, 2)])
        self.assertEqual(werte(125000, typ="paar_teil"), [(125000, 4), (100000, 4)])

    def test_fehlende_referenz(self):
        self.assertIsNone(h.pruefen([self.dezember], None)[0]["extern"])
        leer = self.dezember._replace(jobs=())
        z, daten = h.pruefen([leer], self.fail)
        self.assertIsNone(z["extern"])
        self.assertIsNone(daten[0]["diff_lst"])
        z, daten = h.pruefen([leer, self.dezember], lambda text: ["0 2075 0"])
        self.assertEqual(z["extern"]["haushalte_mit_abzugstest"], 1)
        self.assertEqual(z["extern"]["abweichende_haushalte"], 0)
        self.assertFalse(z["freigabe"])

    def test_centfehler(self):
        def rechner(text):
            self.assertEqual(text, "0 2015 12 125000 1 0\n")
            return ["0 2074 1"]
        z, daten = h.pruefen([self.dezember], rechner)
        self.assertEqual(z["extern"]["abweichende_haushalte"], 1)
        self.assertEqual((daten[0]["diff_lst"], daten[0]["diff_soli"]), (1, -1))

    def test_antwortfehler(self):
        for panel in ([], [self.dezember]*2):
            with self.assertRaises(ValueError):
                h.pruefen(panel, None)
        paar = self.dezember._replace(typ="paar_voll")
        for antwort in (["0 0 0"], ["1 0 0", "0 0 0"], ["0 0 0", "0 0 0"], ["0 -1 0", "1 0 0"]):
            with self.assertRaises(ValueError):
                h.abrechnen([paar], lambda text: antwort)

    def test_fremde_fassung(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp)/next(iter(h.QUELLEN))
            pfad.write_bytes(b"fremd")
            with self.assertRaises(ValueError):
                h.referenz(pfad.parent, "")
            with self.assertRaises(ValueError):
                w.tabelle(pfad)

    def test_einkommensgrenzen(self):
        z = w.bericht()
        self.assertIsNone(z["tabelle_2015"])
        werte = z["orientierung_2016"]["werte"]
        self.assertEqual(len(werte), 18)
        self.assertEqual(Counter(x["differenz_euro"] for x in werte), {0: 11, 1: 7})
        for x in werte:
            args = (2016, x["n"], x["stufe"], 100000)
            self.assertGreater(w.wohngeld(*args, x["modell_euro"]*100), 0)
            self.assertEqual(w.wohngeld(*args, (x["modell_euro"]+1)*100), 0)

    def test_keine_teilberichte(self):
        with TemporaryDirectory() as tmp:
            ziel = Path(tmp)
            (ziel/"gettsim").mkdir()
            for name in ("haushalte.json", "statistik.json", "gettsim/bericht.json", "wohngeld.json"):
                (ziel/name).write_text(json.dumps(dict(empirisch=None, freigabe=False, extern=None)))
            with self.assertRaisesRegex(ValueError, "externe Vergleiche"):
                pruefbericht.erstellen(ziel)
            (ziel/"statistik.json").write_text(json.dumps(dict(empirisch=None, freigabe=True)))
            with self.assertRaisesRegex(ValueError, "technische Prüfungen"):
                pruefbericht.erstellen(ziel)
            self.assertFalse((ziel/"Pruefbericht.html").exists())
