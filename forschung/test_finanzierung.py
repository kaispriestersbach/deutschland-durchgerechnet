"""Unabhängige Summen- und Grenzkontrollen der ausgegebenen R1-Tabellen."""
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

from forschung.simulation.finanzierung.ansicht import schreiben
from forschung.simulation.finanzierung.faelle import steuerkonto
from forschung.simulation.steuer.regeln import FELDER, PROGRAMM
from forschung.simulation.finanzierung.pruefen import ERGEBNIS, lesen
from forschung.simulation.finanzierung.rechnung import EBENEN, grenze
from forschung.simulation.modell import WEGE
from forschung.simulation.steuer.vergleich import DEZILE, PARTEIEN, TYPEN


def daten(name):
    return lesen(ERGEBNIS/(name+".csv"))


class Finanzierung(unittest.TestCase):
    def test_steuerkonto_trennt_arbeitgeber_vom_netto(self):
        zeile = tuple(range(1, len(FELDER)+1)) + (-20,)
        netto, posten = steuerkonto([{"w": 2}], {("spd", PROGRAMM): [zeile]}, "spd", PROGRAMM)
        self.assertEqual(netto, [sum(zeile[:-1])])
        self.assertEqual(tuple(posten), (*FELDER, "ag"))
        self.assertEqual(posten["ag"], -0.04)
        self.assertEqual(posten["est"], 0.002)

    def test_schuld_und_gegenkonten(self):
        konten = defaultdict(float)
        for z in daten("konten"):
            h, b, s = (float(z[k]) for k in ("haushalte", "betriebe", "oeffentlich"))
            self.assertAlmostEqual(h+b+s, 0, delta=2e-6)
            self.assertAlmostEqual(sum(float(z[k]) for k in EBENEN), s, delta=3e-6)
            konten[z["partei"], z["jahr"]] += s
        vorher = defaultdict(float)
        jahre = daten("jahre")
        self.assertEqual(len(jahre), 112)
        for z in jahre:
            p, w = z["partei"], z["weg"]
            saldo = float(z["saldo"])
            self.assertAlmostEqual(konten[p, z["jahr"]], float(z["direkt"]), delta=1e-5)
            self.assertAlmostEqual(float(z["zins"]), vorher[p, w]*.01, delta=1e-6)
            self.assertAlmostEqual(float(z["schuld"]), vorher[p, w]-saldo, delta=2e-6)
            self.assertAlmostEqual(sum(float(z[k]) for k in ("zins", "haushalte", "betriebe", "saldo")),
                                   0, delta=3e-6)
            self.assertAlmostEqual(float(z["plus_mrd"])+float(z["minus_mrd"]),
                                   float(z["haushalte"]), delta=2e-6)
            vorher[p, w] = float(z["schuld"])

    def test_schwelle_mit_deckel(self):
        hh = [dict(netto=100, w=1), dict(netto=100, w=1)]
        # 200 Euro Gesamtbedarf, erster Fall trägt höchstens 10.
        e = dict(budget=[20, 40], geld=[-90, 0])
        self.assertAlmostEqual(grenze(hh, [0, 1], e, .2), 50)
        self.assertIsNone(grenze(hh, [0], e, .2))
        self.assertIsNone(grenze(hh, [1], e, 0))

    def test_gruppen_und_varianten(self):
        stand = {}
        for z in daten("gruppen"):
            g = z["gruppe"]
            self.assertEqual(stand.setdefault(g, z["mio"]), z["mio"])
            self.assertAlmostEqual(sum(float(z[k]) for k in ("gewinn", "verlust", "gleich")),
                                   100, delta=2e-6)
            self.assertAlmostEqual(float(z["vor"])-float(z["umlage"]), float(z["nach"]), delta=2e-6)
        self.assertEqual(len(stand), 26)
        w = daten("wechsel")
        for achse, ziel in ((DEZILE, 44), (TYPEN, 25)):
            self.assertEqual(sum(int(z["wechsel"]) for z in w if z["gruppe"] in achse), ziel)
        for z in daten("bruecke"):
            self.assertAlmostEqual(sum(float(z[k]) for k in ("alt", "ohne_reaktion",
                                    "bestand_und_nachbau", "programmannahmen")), float(z["neu"]), delta=3e-6)
        proben = {(z["partei"], z["annahme"]): float(z["nach"]) for z in daten("annahmen")
                  if z["gruppe"] == "Gesamt"}
        for p in PARTEIEN:
            self.assertEqual(proben[p, "null"], 0)
        for p in ("gruene", "spd"):
            self.assertLess(proben[p, "haupt"], 0)
            self.assertGreater(proben[p, "halbe_basis"], 0)
        self.assertLess(proben["linke", "konzentriert"], 0)
        self.assertGreater(proben["linke", "haupt"], 0)

    def test_ansicht(self):
        with tempfile.TemporaryDirectory() as ziel:
            schreiben(Path(ziel))
            html = (Path(ziel)/"index.html").read_text(encoding="utf-8")
            self.assertNotIn("__DATEN__", html)
            self.assertNotIn("https://", html)
            for w in WEGE:
                self.assertIn(f'"weg":"{w}"', html)

    def test_tabellen_im_bericht(self):
        zeilen = (ERGEBNIS.parent/"README.md").read_text(encoding="utf-8").splitlines()
        def pruefen(zellen, werte):
            self.assertEqual(len(zellen), len(werte))
            for zelle, wert in zip(zellen, werte):
                if not wert:
                    self.assertEqual(zelle, "kein Wechsel")
                    continue
                text = zelle.replace("−", "-").replace(".", "").replace(" %", "").replace(",", ".")
                self.assertAlmostEqual(float(text), float(wert), delta=.05001 if "." in text else .50001)
        jahre, gruppen, wechsel = daten("jahre"), daten("gruppen"), daten("wechsel")
        for p, name in PARTEIEN.items():
            t = [list(map(str.strip, x.split("|")[2:-1])) for x in zeilen
                 if x.startswith("| "+name+" |") and x.count("|") > 5]
            r, s = [z for z in jahre if z["partei"] == p and z["jahr"] in ("2026", "2029") and z["weg"] == "mix"]
            g = {z["gruppe"]: z["nach"] for z in gruppen
                 if z["partei"] == p and z["jahr"] == "2026" and z["weg"] == "mix"}
            w = next(z for z in wechsel if z["partei"] == p and z["gruppe"] == "Gesamt")
            pruefen(t[0], [r[k] for k in ("nach", "median", "gewinn", "verlust")]+
                    [g[k] for k in ("D1", "D10", "Transferbezug", "Rentenbezug")])
            pruefen(t[1], [r["luecke"], r["umlage"], -float(r["saldo"]), r["haushalte"], r["betriebe"], s["schuld"]])
            pruefen(t[2], [w[k] for k in ("kredit", "mix", "netto", "kopf", "netto_grenze")])
