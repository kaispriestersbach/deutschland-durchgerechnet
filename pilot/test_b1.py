"""B1 · Rechenproben, Fehlstatus und getrennte Rollen der Modellfamilie."""
from copy import deepcopy
import unittest

from a1.pruefen import abgleichen
from b1.faelle import bericht
from b1.kern import brutto, hilfe, kapazitaet, wochenplan, zerlegung


def montag(fenster):
    return [fenster] + [[] for _ in range(6)]


class Modelljob(unittest.TestCase):
    def test_varianten(self):
        l1 = bericht()["L1"]
        self.assertEqual(l1["basis"]["brutto_cent"], 135000)
        self.assertEqual([v["differenz_cent"] for v in l1["varianten"]],
                         [15000, 7500, 0, -7500, 30000])
        self.assertEqual(l1["varianten"][-1]["brutto_cent"], 165000)
        self.assertEqual(l1["eigener_fall"]["differenz_cent"], 14600)

    def test_drei_anteile_einmal(self):
        self.assertEqual(zerlegung(1350, 6000, 1500, 6600),
                         {"satz": 15000, "zeit": 13500, "zusammenspiel": 1500})
        self.assertEqual(zerlegung(1350, 6000, 1500, 5700),
                         {"satz": 15000, "zeit": -6750, "zusammenspiel": -750})
        self.assertEqual(zerlegung(1350, 6000, 1350, 6000),
                         {"satz": 0, "zeit": 0, "zusammenspiel": 0})

    def test_einheiten(self):
        for wert in (13.5, 6000.0, False, -1, "1500", None):
            for args in [(wert, 60), (1500, wert)]:
                with self.subTest(args=args), self.assertRaises(ValueError):
                    brutto(*args)
        self.assertEqual(brutto(1500, 0), 0)
        with self.assertRaises(ValueError):
            brutto(1350, 1)
        # Beide Endbeträge sind exakt. Der isolierte Zeiteffekt hat einen Centbruchteil.
        with self.assertRaises(ValueError):
            zerlegung(1350, 60, 1500, 61)


class Betreuungswoche(unittest.TestCase):
    def test_alle_angebote(self):
        zeilen = bericht()["K1"]["varianten"]
        self.assertEqual([v["offen"] for v in zeilen], [1500, 2100, 2100, 1680, 1995, None])
        self.assertEqual([v["passend"] for v in zeilen], [1500, 1800, 2100, 1680, 1755, None])
        self.assertEqual([v["luecke"] for v in zeilen], [600, 300, 0, 420, 345, None])
        self.assertEqual(zeilen[-1]["differenz_grenzen"], [-360, 60])

    def test_unsortiert_und_mehrfach(self):
        bedarf = montag([(500, 700), (450, 600), (450, 600)])
        angebot = montag([(590, 790), (470, 600), (470, 510)])
        vorher = deepcopy((bedarf, angebot))
        self.assertEqual(wochenplan(bedarf, angebot),
                         {"bedarf_minuten": 250, "offen": 320, "passend": 230,
                          "luecke": 20, "luecke_grenzen": [20, 20]})
        self.assertEqual((bedarf, angebot), vorher)

    def test_grenzen_und_nacht(self):
        bedarf = montag([[1435, 1440]])
        bedarf[1] = [[0, 20]]
        angebot = montag([[0, 1435]])
        angebot[1] = [[0, 10], [10, 15], [20, 25]]
        self.assertEqual(wochenplan(bedarf, angebot)["luecke"], 10)

    def test_null_und_unbekannt(self):
        bedarf = montag([(480, 900)])
        self.assertEqual(wochenplan(bedarf, montag([]))["luecke"], 420)
        self.assertEqual(wochenplan(bedarf, montag(None))["luecke_grenzen"], [0, 420])
        ergebnis = wochenplan(montag([]), montag(None))
        self.assertIsNone(ergebnis["offen"])
        self.assertEqual(ergebnis["luecke"], 0)

    def test_unbrauchbare_fenster(self):
        for tag in [35, "8–15", [(False, 50)], [(0, 1.0)], [(1,)], [(1, 1)], [(1, None)],
                    [(-1, 10)], [(800, 1441)], [(1300, 30)]]:
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                wochenplan(montag([]), montag(tag))
        for bedarf in [montag(None), [[]] * 5, None]:
            with self.assertRaises(ValueError):
                wochenplan(bedarf, montag([]))


class Rollen(unittest.TestCase):
    def test_entlastung_ohne_lohnreaktion(self):
        rollen = bericht()["rollen"]
        self.assertEqual(set(rollen), {"kind", "erwerbsperson", "angehoerige", "einrichtung"})
        self.assertEqual(rollen["angehoerige"]["entlastung_minuten"],
                         {"basis": 0, "frueher": 300, "laenger": 600})
        self.assertIsNone(rollen["angehoerige"]["beobachtete_entlastung"])
        self.assertEqual(rollen["kind"]["formelle_luecke_minuten"]["basis"], 600)
        self.assertIsNone(rollen["kind"]["anwesenheit_minuten"])
        self.assertEqual(rollen["einrichtung"]["offen_minuten"]["frueher"], 2100)
        person = rollen["erwerbsperson"]
        self.assertEqual(person["bezahlte_minuten_vorgegeben"]["kombiniert"], 6600)
        for key in ["mehrarbeit_aus_betreuung", "freizeitgewinn", "netto_cent", "zufriedenheit"]:
            self.assertIsNone(person[key])

    def test_kinder_und_personenzeiten_getrennt(self):
        a = montag([[60, 180]])
        b = montag([[120, 240]])
        self.assertEqual(hilfe({"V": {"A": a, "B": b}, "O": {"A": b}}),
                         {"je_person": {"V": 180, "O": 120}, "je_kind": {"A": 180, "B": 120}})
        doppelt = bericht()["K1"]["doppelhilfe"]
        self.assertEqual((doppelt["kindminuten"], doppelt["personenminuten"]), (240, 120))

    def test_unbelegte_hilfe(self):
        for plan in [{}, {"V": {}}, {"V": {"V": montag([])}}, {"V": {"A": montag(None)}}]:
            with self.assertRaises(ValueError):
                hilfe(plan)

    def test_verlagerung(self):
        zeile = bericht()["K1"]["kapazitaet"]
        self.assertEqual(zeile["netto_plaetze"], 8)
        self.assertEqual(zeile["ohne_neuen_platz"], 8)
        self.assertEqual(zeile["zusatzluecke_dritte"], 1200)
        self.assertEqual(kapazitaet(20, 2, 4, 300)["netto_plaetze"], -2)
        self.assertEqual(kapazitaet(2, 5, 1, 10)["netto_plaetze"], 1)
        with self.assertRaises(ValueError):
            kapazitaet(20, -1, 4, 300)


class Abgleich(unittest.TestCase):
    def test_beide_vollstaendig(self):
        daten = bericht()
        self.assertFalse(daten["pilotfreigabe"])
        for key in ("L1", "K1"):
            abgleichen(key + "-Muster", daten[key])

    def test_jeder_fehlwert_hat_grund_und_pruefschritt(self):
        def fehlwerte(wert, pfad=""):
            if wert is None:
                yield pfad
            elif isinstance(wert, (list, dict)):
                for key, eintrag in (enumerate(wert) if isinstance(wert, list) else wert.items()):
                    yield from fehlwerte(eintrag, f"{pfad}/{key}")

        daten = bericht()
        offen = daten["offene_felder"]
        self.assertEqual(sorted(fehlwerte(daten)), sorted(f["feldpfad"] for f in offen))
        self.assertTrue(all(f["grund"].strip() and f["naechster_schritt"].strip() for f in offen))
        for rolle, key in [("erwerbsperson", "arbeitsdruck"), ("kind", "wohlbefinden"),
                           ("einrichtung", "beobachtete_besetzung")]:
            self.assertIsNone(daten["rollen"][rolle][key])

    def test_ein_cent_oder_eine_minute(self):
        daten = bericht()
        daten["L1"]["eigener_fall"]["basis_cent"] += 1
        daten["K1"]["varianten"][-1]["luecke_grenzen"][0] += 1
        for key in ("L1", "K1"):
            with self.assertRaises(ValueError):
                abgleichen(key + "-Muster", daten[key])
        self.assertEqual(bericht()["L1"]["eigener_fall"]["basis_cent"], 131400)
