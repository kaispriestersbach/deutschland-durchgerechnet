"""G4 · Kunsthaushalt und unveränderliche G1-Pfade."""
from copy import deepcopy
from unittest import TestCase
from unittest.mock import patch

from pilot.g1.pruefen import aussenpfad
from pilot.g4 import pruefen as g4


class Energie(TestCase):
    def setUp(self):
        self.b = aussenpfad("W2", "bruch")
        self.r = deepcopy(self.b)
        self.plan = g4.lade()

    def test_pfade(self):
        d = g4.bericht()
        self.assertEqual(len(d["paare"]), 6)
        self.assertTrue(all(len(v) == 3 for v in d["paare"].values()))
        self.assertFalse(d["kopplung"])
        self.assertIsNone(d["fachvotum"])
        self.assertIsNone(d["empirisch"])
        self.assertEqual(d["q31_ticket_monat_euro"], {"MMS": {"2025": 58, "2026": None},
                                                     "MWMS": {"2025": 58, "2026": 58}})
        with self.assertRaises(ValueError):
            g4.ticketprobe(self.plan["q31"], 2026, "plan")

    def test_preis_einmal(self):
        jahre = g4.lauf(self.b, self.r)["jahre"]
        self.assertEqual(len(jahre), 21)
        self.assertEqual(jahre["2029"]["basis"]["laufend_cent"], 263000)
        b = jahre["2030"]["basis"]
        self.assertEqual(b["laufend_cent"], 282000)
        self.assertEqual(b["davon_preisschock_cent"], 19000)
        self.assertEqual(b["ausgaben_cent"], b["laufend_cent"])
        self.assertEqual(b["direkt_g_co2"], 4010000)
        self.assertEqual(b, jahre["2030"]["reform"])
        self.assertEqual(b["preise_cent"], {"gas_kwh": 13, "benzin_l": 180, "strom_kwh": 32})

    def test_vorlauf_und_buchung(self):
        j = g4.lauf(self.b, self.r)["jahre"]
        self.assertEqual(j["2031"]["reform"]["mengen"]["gas_kwh"], 9000)
        self.assertEqual(j["2033"]["reform"]["mengen"]["strom_kwh"], 0)
        self.assertEqual(j["2034"]["reform"]["mengen"]["strom_kwh"], 3000)
        r = j["2035"]["reform"]
        self.assertEqual(r["mengen"], {"gas_kwh": 0, "benzin_l": 0, "strom_kwh": 5000})
        self.assertEqual(r["laufend_cent"], 160000)
        self.assertEqual(r["ausgaben_cent"], 2560000)
        self.assertEqual(r["direkt_g_co2"], 0)
        self.assertEqual(j["2036"]["reform"]["ausgaben_cent"], 160000)
        self.assertEqual(sum(row["delta"]["ausgaben_cent"] for row in j.values()), 4181000)

    def test_zeitliche_varianten(self):
        spaet = g4.lauf(self.b, self.r, "spaet")
        self.assertEqual(spaet["start"]["elektroauto"], 2038)
        knapp = g4.lauf(self.b, self.r, "begrenzt")
        for key in ("bus", "stromnetz", "waermepumpe", "elektroauto"):
            self.assertIsNone(knapp["start"][key])
        self.assertEqual(knapp["jahre"]["2045"]["reform"]["direkt_g_co2"], 3410000)
        with self.assertRaises(ValueError):
            g4.lauf(self.b, self.r, "MMS")

    def test_zugang_ist_keine_nutzung(self):
        j = g4.lauf(self.b, self.r)["jahre"]
        alt, neu = (j[k]["reform"] for k in ("2031", "2032"))
        self.assertEqual(alt["laufend_cent"], neu["laufend_cent"])
        for ziel in ("arbeit", "versorgung"):
            self.assertTrue(alt["zugang"]["mit_auto"][ziel]["erreichbar"])
            self.assertFalse(alt["zugang"]["ohne_auto"][ziel]["erreichbar"])
            self.assertTrue(neu["zugang"]["ohne_auto"][ziel]["erreichbar"])
        self.assertEqual(alt["zugang"]["ohne_auto"]["versorgung"]["minuten"], 35)
        with self.assertRaises(ValueError):
            g4.erreichbar(self.plan["wege"]["arbeit"], None, True)

    def test_pfadwechsel(self):
        for key, wert in [("energiepreis_index", 132), ("importpreis_index", 100), ("zinsveraenderung_basispunkte", 0)]:
            falsch = deepcopy(self.b)
            falsch["jahre"]["2030"][key] = wert
            for b in (self.b, falsch):
                with self.assertRaises(ValueError):
                    g4.lauf(b, falsch)
        del self.b["jahre"]["2035"]
        with self.assertRaises(ValueError):
            g4.lauf(self.b, self.b)

    def test_uebergabe(self):
        d = g4.uebergabe(self.b, self.r)
        self.assertEqual(len(g4.pruefe_uebergabe(d, self.b, self.r)["zeilen"]), 42)
        with self.assertRaises(ValueError):
            g4.pruefe_uebergabe(d, self.b, self.r, gebucht=[d["zeilen"][0]["schluessel"]])
        for fehler in ("zweimal", "fehlend", "zusaetzlich", "abgabe", "kopplung"):
            probe = deepcopy(d)
            if fehler == "zweimal":
                probe["zeilen"].append(probe["zeilen"][0])
            elif fehler == "fehlend":
                probe["zeilen"].pop()
            elif fehler == "zusaetzlich":
                probe["zeilen"][10]["energieausgaben_cent"] += 19000
            elif fehler == "abgabe":
                probe["importrechnung"] = 19000
            else:
                probe["kopplung"] = True
            with self.assertRaises(ValueError):
                g4.pruefe_uebergabe(probe, self.b, self.r)

    def test_unbelegte_werte(self):
        for wert in (None, -1, True):
            with self.assertRaises(ValueError):
                g4.energiekonto(self.plan, {"gas_kwh": wert, "strom_kwh": 0, "benzin_l": 700}, 120)
        d = g4.bericht()
        d["fachvotum"] = "Weiter"
        with self.assertRaises(ValueError):
            g4.pruefe(d)
        with patch.object(g4, "PLAN", "0" * 64), self.assertRaises(ValueError):
            g4.bericht()
