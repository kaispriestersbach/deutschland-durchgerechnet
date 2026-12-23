"""Annahmen, Zuordnungen und synthetische Grenzfälle für #79."""
from collections import Counter
from datetime import date
from decimal import Decimal as D
import unittest

from programmauftrag.r0.p1 import pruefen as p, proben as s


class Auslegung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = p.daten()
        cls.fragen, cls.r, cls.faelle, cls.index, cls.tests, cls.programme, cls.pfad, cls.fund = cls.daten

    def test_fragen_und_mehrfachbezuege(self):
        self.assertEqual(list(self.fragen), [f"Q{i:02}" for i in range(1, 19)])
        self.assertEqual(self.fragen["Q01"]["Bezüge"], "ALLE")
        self.assertEqual(len(self.r), 10309)
        self.assertEqual(len(self.faelle), 108)
        self.assertEqual(len(self.index), 268)
        ids = Counter(i for i, q in self.index)
        self.assertEqual(Counter(ids.values()), {1: 256, 2: 6})
        self.assertEqual({self.r[i]["Programm"] for i in ids}, self.programme.keys())
        self.assertEqual(self.index["N36", "Q02"], "Q02.12")
        self.assertIn(("N36", "Q12"), self.index)
        kontext = {i for f in self.faelle.values() for i in f["Mitlesen"].split()}
        self.assertEqual(len(kontext), 28)
        self.assertTrue(all(self.r[i]["Priorität"] == "P2" for i in kontext))

    def test_fehlende_oder_doppelte_zuordnung_stoppt(self):
        erster, *rest = self.faelle
        with self.assertRaises(ValueError):
            p.zuordnung(self.r, {k: self.faelle[k] for k in rest})
        with self.assertRaises(ValueError):
            p.zuordnung(self.r, {**self.faelle, "Q02.99": self.faelle[erster]})

    def test_positionen_und_alle_quellenanker(self):
        t = p.ab.register(p.ORT / "positionen.csv", "Regel")
        self.assertEqual(t.keys(), {i for i, q in self.index})
        for i, zeile in t.items():
            r = self.r[i]
            self.assertEqual(zeile["Fachstatus"], "offen")
            self.assertEqual(zeile["Belege"], r["Belege"])
            self.assertIn(zeile["Anker"], r["Belege"].split())
            self.assertEqual(zeile["Fälle"].split(),
                             [self.index[i, q] for q in r["Fragen"].split()])

    def test_ausgaben_reproduzierbar(self):
        for datei, inhalt in p.dateien(self.daten).items():
            self.assertEqual((p.ORT / datei).read_bytes(), inhalt, datei)
        link = p.belegseite(self.r["N70"], self.programme)
        self.assertIn("#page=21)", link)
        self.assertEqual(link.count("#page=148)"), 1)

    def test_beide_varianten_zu_jeder_frage(self):
        werte = s.szenarien(self.r, self.pfad)
        self.assertEqual(werte.keys(), self.fragen.keys())
        p.pruefe_proben(self.tests, werte)
        for falsch in [(2904,), (2904, 0), (2904, 2652, 0)]:
            with self.assertRaises(ValueError):
                p.pruefe_proben(self.tests, {**werte, "Q01": falsch})

    def test_stichtag_und_spaetere_geltung(self):
        monat = date(2026, 1, 1)
        self.assertTrue(s.zugelassen(s.SCHLUSS, monat, monat))
        self.assertFalse(s.zugelassen(s.SCHLUSS, monat, date(2025, 12, 31)))
        self.assertFalse(s.zugelassen(date(2025, 3, 24), date(2025, 3, 25), monat))
        self.assertIsNone(s.zugelassen(None, monat, monat))
        self.assertIsNone(s.zugelassen(s.SCHLUSS, None, monat))
        self.assertEqual(len(self.programme), 7)
        self.assertTrue(all(not z["erstverfuegbarkeit_datei"] for z in self.programme.values()))

    def test_historische_anker(self):
        for datum in ("offen", "2025-02-23"):
            with self.assertRaises(ValueError):
                p.pruefe_pfad(self.pfad, {**self.fund, "B01": {"Datum": datum}})
        with self.assertRaises(ValueError):
            p.pruefe_pfad({"2026": {**self.pfad["2026"], "Herkunft": "B06"}}, self.fund)
        self.assertEqual([j for j, r in self.pfad.items() if r["Herkunft"] == "B01"],
                         ["2025", "2026", "2027"])

    def test_identische_basis_und_vergleichssperren(self):
        a = dict(Modus="Wahl", Wissen=s.SCHLUSS.isoformat(), Daten="V1", Referenzrecht="V1",
                 Monat="2026-01", Population="A", Einheit="EUR", Preisbasis="2025",
                 Schocks="A", Abdeckung="A", Wert=52)
        self.assertEqual(s.vergleich(a, a), 0)
        self.assertEqual(s.vergleich(a, dict(a, Wert=49)), -3)
        for k in a:
            with self.assertRaises(ValueError, msg=k):
                s.vergleich(a, {**a, k: None if k == "Wert" else "abweichend"})
        for k, wert in (("Wissen", "2026-01-01"), ("Daten", "?")):
            b = {**a, k: wert}
            with self.assertRaises(ValueError):
                s.vergleich(b, b)

    def test_preisindex_und_freibetraege(self):
        preise = dict(s.zeitpfad(self.pfad))
        self.assertEqual(preise[2026], D("102.1"))
        self.assertEqual(preise[2029], D("102.1") * D("1.019")**3)
        t = list(s.fortschreibung(self.pfad, D(15000)))
        self.assertEqual(len(t), 16)
        self.assertEqual({x["Abstand"] for x in t if x["Jahr"] == 2026}, {2652})
        ziel = [z for z in t if z["Jahr"] == 2029 and z["Ziel_indexiert"] == "ja"]
        self.assertEqual(round(ziel[0]["Abstand"] - ziel[1]["Abstand"], 2), D("717.29"))
        self.assertEqual(round(ziel[1]["Abstand_in_Euro_2025"], 2), D("2597.45"))

    def test_wohnungsgrenze_und_kontrolle(self):
        a, b = set(range(1600)), set(range(1600, 3000))
        self.assertEqual(s.wohnungen([a, b], 3000, True), 0)
        self.assertEqual(s.wohnungen([a, b | {1, 2}], 3000, True), 0)
        b.add(3000)
        self.assertEqual(s.wohnungen([a, b], 3000, True), 3001)
        self.assertEqual(s.wohnungen([a, b], 3000, False), 0)
        with self.assertRaises(ValueError):
            s.wohnungen([a, b], 3000, None)

    def test_status_und_ereignis(self):
        self.assertEqual(s.gesetz(True, True, False), "beschlossen")
        self.assertEqual(s.gesetz(False, False, False), "offen")
        with self.assertRaises(ValueError):
            s.gesetz(True, False, True)
        with self.assertRaises(ValueError):
            s.wegzug({"A"}, {"A"}, {"A"})

    def test_versicherungszeit_und_kohorte(self):
        for m, soll in [(35, 0), (36, 6), (48, 6), (59, 6), (60, 7)]:
            self.assertEqual(s.anspruch(m, date(2026, 1, 1), self.r), soll)
        for wann in (None, date(2025, 12, 31)):
            self.assertIsNone(s.anspruch(60, wann, self.r))
        with self.assertRaises(ValueError):
            s.anspruch(-1, date(2026, 1, 1), self.r)


class Finanzierung(unittest.TestCase):
    def test_konsolidierung(self):
        k = s.bedarf(s.muster())
        self.assertEqual(k, dict(Bund=70, Länder=10, Kommunen=0, Kassen=0, EU=10,
                                 Haushalte=10, Betriebe=-100))
        self.assertEqual(sum(k.values()), 0)
        plus = s.bedarf(s.muster() + [("Weiterleitung", "Länder", "Kommunen", 1)])
        self.assertEqual(sum(plus[x] for x in s.INLAND), 80)
        self.assertEqual(plus["Kommunen"], -1)

    def test_buchungsfehler(self):
        for z in [("Projekt", "Bund", "EU", 1), ("B", "Bund", "Bund", 1),
                  ("B", "Unbekannt", "Bund", 1), ("B", "Bund", "EU", None)]:
            with self.assertRaises(ValueError):
                s.bedarf(s.muster() + [z])
        with self.assertRaises(ValueError):
            list(s.deckung(s.muster(), "automatisch"))

    def test_wege_und_haushalte(self):
        for weg, luecke, primaer in [("Offen", 80, 80), ("Steuer", 0, 0),
                                     ("Kürzung", 0, 0), ("Kredit", 0, 80)]:
            k = [z for z in s.deckung(s.muster(), weg) if z["Jahr"] == 2026]
            self.assertEqual(sum(x["Kassenlücke"] for x in k), luecke)
            self.assertEqual(sum(x["Primärbedarf"] for x in k), primaer)
            self.assertEqual(sum(x["Restschuld"] for x in k), 80 if weg == "Kredit" else 0)
        self.assertEqual(s.verteilung(80, (3000, 1000)), (D("0.02"), (60, 20)))
        self.assertEqual(s.verteilung(80, (0, 400), True), (D("0.20"), (0, 80)))
        with self.assertRaises(ValueError):
            s.verteilung(80, (0, 79), True)

    def test_schuldendienst_ueber_vergleichszeitraum_hinaus(self):
        for zins, last in [("0.01", 2), ("0.03", 6), ("0.05", 10)]:
            k = list(s.deckung(s.muster(), "Kredit", D(zins)))
            self.assertEqual(sum(x["Zins"] for x in k), last)
            self.assertEqual(sum(x["Tilgung"] for x in k), 80)
            self.assertEqual(sum(x["Nettokredit"] for x in k), 0)
            for jahr, rest in [(2026, 80), (2029, 20), (2030, 0)]:
                self.assertEqual(sum(x["Restschuld"] for x in k if x["Jahr"] == jahr), rest)
            self.assertEqual(sum(x["Kassenlücke"] for x in k), 80 + last)

    def test_mehrfachverwendung_von_einnahmen(self):
        self.assertEqual(s.co2(120, 20, 50, 40), (10, 0))
        self.assertEqual(s.co2(120, 20, 50, 40, 10), (0, 0))
        self.assertEqual(s.co2(120, 20, 50, 40, 11), (0, 1))
