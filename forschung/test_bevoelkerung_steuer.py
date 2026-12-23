"""Integration der neuen EVS-Aufteilung mit denselben R2-Regeln wie in #98."""
import csv
from collections import Counter, defaultdict
from dataclasses import replace
import unittest

from bevoelkerung.steuer import pruefen as pr
from bevoelkerung.steuer.modell import FELDER, fein, haushalte
from programmauftrag.r2.abgleich import pruefen as basis


class Ausgangsgruppe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tab = pr.tabellen()
        cls.alt = {h.id: h for h in haushalte()}

    def test_erhalt(self):
        for probe in (False, True):
            gewichte = Counter()
            summen = defaultdict(Counter)
            for f in fein(ohne_klammern=probe):
                h, a = f.h, self.alt[f.quelle]
                gewichte[a.id] += h.gewicht
                self.assertEqual((h.algii, h.bestand, h.konsum), (a.algii, a.bestand, a.konsum))
                self.assertEqual(h.sonstiges_brutto, a.sonstiges_brutto)
                self.assertGreaterEqual(h.brutto, h.netto)
                gruppe = summen[h.typ, h.ab]
                gruppe["w"] += h.gewicht
                for feld in FELDER.values():
                    x, y = getattr(a, feld), getattr(h, feld)
                    self.assertEqual(x is None, y is None)
                    if x is not None:
                        gruppe[feld] += h.gewicht*(y-x)
            self.assertEqual(gewichte, {k: a.gewicht for k, a in self.alt.items()})
            for g in summen.values():
                for feld in FELDER.values():
                    self.assertLessEqual(abs(g[feld]), g["w"], feld)

    def test_alte_rechnung(self):
        gruppen = {}
        with (basis.ORT/"ergebnisse"/"gruppen.csv").open(encoding="utf-8") as datei:
            for z in csv.DictReader(datei, delimiter=";"):
                if z["Achse"] == "Gesamt":
                    gruppen[z["Partei"], z["Variante"]] = z
        for z in self.tab["vergleich"]:
            if z["Stufe"] == "Alt":
                alt = gruppen[z["Partei"], z["Weg"]]
                self.assertEqual(z["Gewicht"], int(alt["Auswertbar"]))
                self.assertAlmostEqual(z["Mittel"], float(alt["Saldo_EUR"]), delta=0.01)

    def test_gleiche_auswahl_und_bilanz(self):
        ids = defaultdict(dict)
        for z in self.tab["transfer"]:
            gruppe = ids[z["Partei"], z["Lauf"]]
            self.assertNotIn(z["ID"], gruppe)
            gruppe[z["ID"]] = z["Gewicht"]
            self.assertEqual(z["Staat"]+z["Vorteil"]+z["Handel"], 0)
        self.assertEqual(len(ids), 14)
        erste = next(iter(ids.values()))
        self.assertEqual(len(erste), 178)
        self.assertTrue(all(g == erste for g in ids.values()))
        self.assertEqual(sum(erste.values()), 28018601)

    def test_fehlwerte_erhalten(self):
        status = {z["ID"]: z["Status"] for z in self.tab["transfer"]}
        faelle = self.tab["haushalte"]
        self.assertEqual(len(faelle), len({z["id"] for z in faelle}))
        for z in faelle:
            if z["Status"] == "Fehlwert relevant":
                self.assertNotIn(z["id"], status)
                self.assertIsNone(z["algii"])
            if z["Status"] in ("EVS-Strich", "Unabhängig vom Fehlwert"):
                self.assertIsNone(z["algii"])
                self.assertIn(z["id"], status)
        self.assertEqual(self.tab["abdeckung"][-1]["Alt_pct"], 0)
        self.assertEqual(self.tab["abdeckung"][-1]["Neu_pct"], 70.34)

    def test_offene_faelle(self):
        m = pr.Modell()
        m.w = pr.parameter(pr.register(), m.w)
        f = next(f for f in fein() if f.h.id == "Paar-2600-0-1-x")
        status, rows = pr.bewerten(f, m)
        self.assertEqual(status, "Fehlwert relevant")
        for p in pr.PARTEIEN:
            basisfall = pr.rechnen(f.h, p, m, pr.Lauf(1))
            for weg in pr.WEGE:
                z = rows[p, weg]
                for x in range(0, f.h.oeffentlich-f.h.kindergeld_mittel+1, 37):
                    neu = pr.profil(replace(f.h, algii=x), p, weg, basisfall)
                    self.assertLessEqual(z.get("Unter", z["Vorteil"]), neu["Vorteil"])
                    self.assertGreaterEqual(z.get("Ober", z["Vorteil"]), neu["Vorteil"])
        for z in self.tab["vergleich"]:
            if z["Stufe"] == "Mit offenen Fällen":
                self.assertIsNone(z["Mittel"])
                self.assertLessEqual(z["Untergrenze"], z["Obergrenze"])

    def test_ursprungsprofil_als_einheit(self):
        for z in self.tab["vergleich"]:
            if z["Stufe"] == "Fein" and z["Weg"] in pr.WEGE:
                self.assertEqual((z["Ursprung"], z["Max_Anteil_pct"]), (96, 12.47))
        self.assertEqual(sum(z["Stufe"] == "Alt" for z in self.tab["wechsel"]), 4)
