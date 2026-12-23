"""Verteilungsprobe #81 × #92. Handfälle, Bezugsgruppen, Gegenkonten."""
from collections import Counter
from dataclasses import replace
import unittest

from bevoelkerung.modell import haushalte
from programmauftrag.r2.haushalte import modell as m, pruefen as pr
from programmauftrag.r2.modell import Modell


class Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hh = {h.id: h for h in haushalte()}
        cls.w = Modell().w
        cls.tab = pr.tabellen()

    def test_populationen(self):
        for name, n, masse in [("profile", 200, 35413000), ("transfer", 96, 16411000)]:
            parteien = []
            for p in m.PARTEIEN:
                rows = [z for z in self.tab[name] if z["Partei"] == p]
                self.assertEqual(len(rows), 267)
                self.assertEqual({z["ID"]: z["Gewicht"] for z in rows},
                                 {i: h.gewicht for i, h in self.hh.items()})
                ids = {z["ID"] for z in rows if z["Vorteil"] is not None}
                self.assertEqual(len(ids), n)
                self.assertEqual(sum(self.hh[i].gewicht for i in ids), masse)
                parteien.append(ids)
            self.assertTrue(all(s == parteien[0] for s in parteien))

    def test_luecken_bleiben_offen(self):
        for h in self.hh.values():
            z = m.vergleich(h, "spd", self.w, m.PROBEN["Antrag bei Bezug"])
            if h.algii is None or h.kinder in ("Anzahl offen", "offen") or m.luecke(h):
                self.assertTrue(z["Lücke"])
                self.assertIsNone(z["Vorteil"])
                self.assertIsNone(z["Bezug_neu"])
                self.assertGreater(z["Preis"], 0)

    def test_budget_und_konten(self):
        for name in ("profile", "transfer"):
            for z in self.tab[name]:
                h = self.hh[z["ID"]]
                if z["Lücke"]:
                    continue
                self.assertEqual(z["Netto"], 1200*h.netto)
                self.assertEqual(z["Rest"]-1200*h.rest, z["Vorteil"])
                self.assertEqual(z["Nach_Wohnen"], 1200*(h.netto-h.wohnen)+z["Nettoänderung"])
                self.assertEqual(z["Vorteil"]+z["Staat"]+z["Handel"], 0)
                self.assertEqual(z["Vorteil"], sum(z[k] for k in
                                 ("ESt", "Abzug", "Soli", "Vermögensteuer", "Preis", "Transfer")))
                self.assertLessEqual(z["Kapital"], max(0, 1200*h.vermoegenseinkommen))

    def test_echter_teilkorb_und_weitergabe(self):
        h = self.hh["Allein-0-0-1-1"]
        self.assertEqual(m.preise(replace(h, teilkorb_cent=10700), "spd", self.w, m.Probe()),
                         (2400, 0, 2400))
        self.assertEqual(m.preise(replace(h, teilkorb_cent=0), "spd", self.w, m.Probe()), (0, 0, 0))
        a, b, c = m.preise(h, "spd", self.w, m.Probe(weiter=0))
        self.assertEqual(a, 0)
        self.assertEqual(b, c)
        self.assertGreater(c, 0)

    def test_auszahlung_nicht_zweimal(self):
        h = self.hh["Allein-0-0-1-1"]
        z = m.vergleich(h, "linke", self.w, m.PROBEN["Antrag bei Bezug"])
        # 1250 Bedarf, 99 angerechneter Lohn, 8 weitere Transfers, 11 Kapital.
        self.assertEqual(z["Anspruch_alt"], 1132*1200)
        self.assertEqual(z["Transfer"], 150*1200)
        self.assertEqual(z["Vorteil"], 185568)
        self.assertEqual(z["Netto"], 736*1200)
        self.assertNotEqual(z["Bezug_alt"], h.algii*1200)
        ohne = m.vergleich(replace(h, algii=0), "linke", self.w, m.PROBEN["Antrag bei Bezug"])
        self.assertGreater(ohne["Anspruch_alt"], 0)
        self.assertEqual(ohne["Bezug_alt"], 0)
        self.assertEqual(ohne["Transfer"], 0)

    def test_schonbetrag(self):
        h = self.hh["Allein-0-0-1-1"]
        for geld, verlust in [(15000, False), (15001, True), (40000, True), (40001, False)]:
            z = m.vergleich(replace(h, geld=geld), "union", self.w, m.PROBEN["Antrag bei Bezug"])
            self.assertEqual(z["Transfer"] < 0, verlust)
            if verlust:
                self.assertEqual(z["Transfer"], -z["Bezug_alt"])

    def test_vorschuss_und_anrechnung(self):
        h = self.hh["Alleinerziehend-1500-1-1-1"]
        for zahlung, netto in [(571, 0), (0, 150000)]:
            z = m.vergleich(replace(h, algii=zahlung), "gruene", self.w, m.PROBEN["Mit Vorschuss"])
            self.assertEqual(z["Vorschuss"], 150000)
            self.assertEqual(z["Transfer"], netto)

    def test_zusaetzlicher_lohn(self):
        for t, wert in [("profile", 10800), ("transfer", 3600)]:
            z = next(z for z in self.tab[t] if z["ID"] == "Allein-0-0-1-1")
            # 120 Euro abzüglich 12 Beitrag und ggf. 72 Entzug, unter Tarifgrenze.
            self.assertEqual(z["Mehrnetto_alt"], wert)
            self.assertEqual(z["Mehrnetto_neu"], wert)

    def test_paar(self):
        z = next(z for z in self.tab["wahl"] if z["ID"] == "PaarMitKind-5000-2-0-x"
                 and z["Partei"] == "linke")
        self.assertEqual(z["Basis"], -27380)
        self.assertEqual(z["Zwei gleiche Einkommen"], 317520)
        self.assertIsNone(z["Vollbezug"])

    def test_ranggewichte(self):
        g = pr.gruppen(list(self.hh.values()))
        for achse in {k[0] for k in g}:
            gewichte = Counter()
            for (a, _), teil in g.items():
                if a == achse:
                    gewichte.update(teil)
                    if a in ("Einkommen", "Vermögen"):
                        self.assertEqual(sum(teil.values()), 8125200)
            self.assertEqual(gewichte, {i: h.gewicht for i, h in self.hh.items()})

    def test_anteile_und_nenner(self):
        for p in m.PARTEIEN:
            gruppen = [z for z in self.tab["gruppen"] if z["Variante"] == "Basis"
                       and z["Achse"] == "Einkommen" and z["Partei"] == p]
            for z in gruppen:
                self.assertAlmostEqual(sum(z[k] for k in ("Gewinn_pct", "Gleich_pct", "Verlust_pct")),
                                       100, delta=.0002)
            for k in ("Anteil_Gewinn_pct", "Anteil_Last_pct"):
                werte = [z[k] for z in gruppen]
                if k == "Anteil_Last_pct" and p in ("afd", "fdp", "gruene", "union"):
                    self.assertEqual(werte, [None]*5)
                else:
                    self.assertAlmostEqual(sum(werte), 100, delta=.0003)

    def test_umlage_deckel_und_ueberschuss(self):
        for saldo, ziel in [(-801, 800), (-13, 26), (25, 0)]:
            rows = {i: dict(Gewicht=1, Staat=saldo, Lohn=x, Kapital=0, Vorteil=-saldo)
                    for i, x in enumerate([3000, 5000])}
            staat, betrag = pr.finanzierung(rows)
            self.assertEqual(betrag, ziel)
            self.assertEqual(sum(z["Finanziert"] for z in rows.values()), -staat-ziel)

    def test_falsche_zuordnung(self):
        with self.assertRaises(ValueError):
            m.Probe(weiter=10001)
        with self.assertRaises(ValueError):
            list(pr.auswertung({}, {("Gesamt", "Alle"): {"falsch": 1}}, "Basis", "afd"))
        for z in self.tab["varianten"]:
            if z["Variante"] == "Bezug unabhängig":
                self.assertIsNone(z["Vorzeichenwechsel_pct"])
