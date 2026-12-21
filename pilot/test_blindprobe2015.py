"""Kunstprobe F1. Prüft Trennung und Rechenidentitäten ohne Forschungsdaten."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import blinddaten as d
from pilot.pruefungen.lohn2015.ruecktest.simulation import blindprobe as p
from pilot.pruefungen.lohn2015.ruecktest.simulation import blindverfahren as v


class Blindverfahren(TestCase):
    def setUp(self):
        self.analyse = v.Auswertung(d.basis())
        self.faelle = {w["fall"]: (x, w) for x, w in d.ziehen(17, 1)}

    def test_identische_monate_gegensaetzliche_wirkungen(self):
        x, w = self.faelle["untergrenze"]
        y, z = self.faelle["zwilling"]
        self.assertEqual(p.kodieren(x), p.kodieren(y))
        self.assertEqual(w["brutto_cent"], z["brutto_cent"])
        self.assertEqual((w["wirkung_cent"], z["wirkung_cent"]), (4000, -4000))
        self.assertEqual(self.analyse.messen(x), self.analyse.messen(y))
        self.assertIsNone(self.analyse.messen(x)["kausale_richtung"])

    def test_ausfaelle_und_belegte_nullen(self):
        verlust, w = self.faelle["austritte"]
        e = self.analyse.messen(verlust)
        self.assertEqual((e["null"], e["fehlt"]), (4, 0))
        self.assertEqual(e["brutto_cent"], w["brutto_cent"])
        self.assertLess(w["wirkung_cent"], 0)
        luecken = self.analyse.messen(self.faelle["luecken"][0])
        self.assertEqual((luecken["null"], luecken["fehlt"]), (0, 6))
        for feld in ("haupt", "fern", "brutto_cent", "huelle"):
            self.assertIsNone(luecken[feld])
        # Fehlende Vergleichsperson sperrt nur den betroffenen Vergleich.
        verlust["2016-01"][2] = None
        e = self.analyse.messen(verlust)
        self.assertIsNone(e["haupt"])
        self.assertIsNotNone(e["fern"])
        self.assertEqual(e["brutto_cent"], w["brutto_cent"])

    def test_handrechnung_und_komponenten(self):
        e = {k: self.analyse.messen(x) for k, (x, _) in self.faelle.items()}
        normal = e["untergrenze"]
        c = normal["haupt"]["c"]
        # Zwei unter der Grenze, zwei im Vergleich, je Region dieselben Ausgangssätze.
        ziel = self.faelle["untergrenze"][0]["2016-01"]
        roh = sum(ziel[i]+ziel[i+1]-ziel[i+2]-ziel[i+3] for i in range(0, 120, 5))
        self.assertAlmostEqual(c, roh/48 - (790+830-860-910)*50)
        self.assertEqual(self.faelle["krise"][1]["wirkung_cent"], 0)
        self.assertAlmostEqual(e["krise"]["haupt"]["c"], c-4000-3500)
        self.assertAlmostEqual(e["boom"]["haupt"]["c"], c+4000)
        self.assertAlmostEqual(e["ausstrahlung"]["haupt"]["c"], c-3000)
        self.assertEqual(e["ausstrahlung"]["fern"], normal["fern"])
        self.assertEqual(e["vorziehen"]["haupt"], normal["haupt"])
        self.assertAlmostEqual(e["vorziehen"]["vorlauf"]["c"], normal["vorlauf"]["c"]+4000)

    def test_feldgrenzen(self):
        x, w = self.faelle["untergrenze"]
        for k in ("seed", "lauf", "fall", "wirkung_cent", "2016-02"):
            with self.assertRaises(ValueError):
                self.analyse.messen({**x, k: w.get(k)})
            daten = d.basis()
            daten[0][k] = 0
            with self.assertRaises(ValueError):
                v.vorbereiten(daten)
        for fehler in (-1, float("nan"), True, "0"):
            x["2016-01"][0] = fehler
            with self.assertRaises(ValueError):
                self.analyse.messen(x)
        x["2016-01"].pop(0)
        with self.assertRaises(ValueError):
            self.analyse.messen(x)
        daten = d.basis()
        daten[0]["stunden"].append(100)
        with self.assertRaises(ValueError):
            v.vorbereiten(daten)

    def test_huelle_kann_beide_richtungen_anzeigen(self):
        basis = [p["satz"]*100 for p in d.basis()]
        for schritt, erwartung in ((12000, "positiv"), (-12000, "negativ"), (0, None)):
            ziel = [v+schritt if v < 85000 else v for v in basis]
            x = self.analyse.messen({"2014-12": basis, "2016-01": ziel})
            h = x["huelle"]
            self.assertEqual(h["richtung"], erwartung)
            self.assertEqual((h["unten_cent"], h["oben_cent"]), (schritt-8000, schritt+11000))
            self.assertIsNone(x["kausale_richtung"])
            bericht = p.diagnose([(x, {"wirkung_cent": schritt})]*2,
                                 dict(m_cent=0, r1_cent=0, m_wirkung_cent=0, r1_wirkung_cent=0))
            self.assertEqual(bericht["huelle"]["richtung"]["mittel"], int(erwartung is not None))
            self.assertEqual(bericht["huelle"]["abdeckung"]["mittel"], 1)

    def test_r0_r1_und_vorteil(self):
        plan = v.prognose(d.basis(), 2)
        self.assertEqual((plan["n"], plan["r0_cent"], plan["r1_cent"]), (48, 81000, 85000))
        self.assertEqual(plan["r1_wirkung_cent"], 4000)
        self.assertEqual(p.fehler([25, 30], 25, 40)["vorteil_m_cent"]["mittel"], 10)


class Protokoll(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ordner = Path(tmp.name)
        p.planen(self.ordner, kurz=True)

    def test_abgabe_vor_ziel_und_messung_ohne_schluessel(self):
        o = self.ordner
        self.assertEqual({f.name for f in o.iterdir()}, {"abgabe.json", "basis.json"})
        plan = (o/"abgabe.json").read_bytes()
        p.ziehen(o, seed=13)
        self.assertEqual(plan, (o/"abgabe.json").read_bytes())
        schluessel = o/"wahrheit.jsonl"
        schluessel.rename(o/"gesperrt")
        with patch.object(d, "ziehen", side_effect=AssertionError):
            p.messen(o)
        self.assertFalse((o/"ergebnis.json").exists())
        with self.assertRaises(FileNotFoundError):
            p.oeffnen(o)
        (o/"gesperrt").rename(schluessel)
        ergebnis = p.oeffnen(o)
        self.assertEqual(ergebnis["seed"], 13)
        self.assertEqual(ergebnis["n"], 32)
        self.assertEqual(ergebnis["zwillingspaare"], 4)
        self.assertFalse(ergebnis["freigabe"])
        self.assertFalse(ergebnis["unabhaengig_verblindet"])
        self.assertIsNone(ergebnis["empirisch"])
        self.assertIsNone(ergebnis["versuche"]["luecken"]["verdienst"])
        self.assertEqual(ergebnis, json.loads((o/"ergebnis.json").read_bytes()))
        self.assertEqual(ergebnis, p.laufen(o, kurz=True, seed=13))
        with self.assertRaises(ValueError):
            p.ziehen(o, seed=14)

    def test_unerlaubte_aenderungen(self):
        o = self.ordner
        p.ziehen(o, 9)
        with self.assertRaises(FileNotFoundError):
            p.oeffnen(o)
        with patch.object(p, "rechenstand", return_value={}):
            with self.assertRaises(ValueError):
                p.messen(o)
        p.messen(o)
        for name in ("basis.json", "abgabe.json", "ziel.jsonl", "wahrheit.jsonl", "messung.jsonl"):
            f = o/name
            original = f.read_bytes()
            f.write_bytes(original+b" ")
            with self.assertRaisesRegex(ValueError, "Prüfsumme"):
                p.oeffnen(o)
            f.write_bytes(original)
        self.assertFalse((o/"ergebnis.json").exists())
