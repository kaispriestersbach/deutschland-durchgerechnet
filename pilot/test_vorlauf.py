"""Ankündigungszeit, gemeinsamer Ausgangsmonat und zeitliche Ausschlüsse nach P04."""
from datetime import date
from unittest import TestCase

from pilot.pruefungen.vorlauf import pruefen as v


class Zeitfenster(TestCase):
    def setUp(self):
        self.f1 = v.lesen("../../f1/plan.json")
        self.f6 = v.lesen("../../f6/plan.json")
        self.kita = v.betreuung(date(2025, 2, 19), date(2026, 1, 1))

    def test_bisherige_kandidaten(self):
        for plan in [self.f1, self.f6]:
            s = date.fromisoformat(plan["signal_spaetestens"])
            a = v.lohn(s, plan)
            self.assertEqual(a["vorlauf"], plan["vorlauf"])
            self.assertEqual(a["scheinvergleich"], [plan["vorlauf"][0], plan["placebo"]])
            self.assertEqual(a["zusätzlich_nötig"], [])
            self.assertEqual(a["entfallen"], [])

    def test_signal_am_monatsende(self):
        x = v.lohn(date(2013, 10, 31), self.f1)
        self.assertEqual(x["b"], "2013-09")
        self.assertEqual(x["scheinvergleich"], ["2012-10", "2013-03"])
        self.assertEqual(x["dreimonatsmittel_ab"], "2013-07")
        self.assertEqual(x["zusätzlich_nötig"], ["2012-10"])
        self.assertEqual(x["entfallen"], ["2013-10"])
        self.assertEqual(x["monate_bis_start"], {"einführung": 16})

    def test_jahreswechsel_und_kompletter_austausch(self):
        x = v.lohn(date(2019, 1, 1), self.f6)
        self.assertEqual(x["b"], "2018-12")
        self.assertEqual(x["vorverlegung_monate"], 17)
        self.assertEqual(x["zusätzlich_nötig"], x["vorlauf"])
        self.assertEqual(x["entfallen"], self.f6["vorlauf"])
        self.assertEqual(x["zielmonate"], {"juli": "2023-07", "oktober": "2023-10"})

    def test_spaete_nachricht_verschiebt_nie_nach_hinten(self):
        x = v.lohn(date(2022, 9, 30), self.f6)
        self.assertEqual(x["b"], "2020-05")
        self.assertEqual(x["monate_bis_start"], {"juli": 26, "oktober": 29})

    def test_letzte_volle_woche_und_schaltjahr(self):
        for tag in (21, 27):
            x = v.betreuung(date(2023, 8, tag), date(2023, 8, 31))
            self.assertEqual(x["b"], ["2023-08-14", "2023-08-20"])
            self.assertEqual(x["scheinvergleich"][0][0], "2023-05-29")
            self.assertEqual(x["scheinvergleich"][1][0], "2023-07-03")
            self.assertEqual(x["ziel"], ["2024-03-04", "2024-03-10"])
            self.assertEqual(x["vier_wochen"][1], "2024-03-31")
        with self.assertRaises(ValueError):
            v.betreuung(date(2023, 9, 1), date(2023, 8, 31))

    def test_kontrolle_am_letzten_tag_angekuendigt(self):
        ende = date(2026, 7, 12)
        for k in ("ankuendigung", "einfuehrung"):
            x = v.vergleichszeit(self.kita, **{k: ende})
            self.assertEqual(set(x.values()), {"ausgeschlossen"})
        with self.assertRaises(ValueError):
            v.vergleichszeit(self.kita, ruhe_bis=ende, ankuendigung=ende)

    def test_vier_wochen_und_zielwoche_getrennt(self):
        x = v.vergleichszeit(self.kita, date(2026, 7, 12), date(2026, 7, 13))
        self.assertEqual(x, {"ziel": "zeitlich möglich", "vier_wochen": "ausgeschlossen"})
        y = v.vergleichszeit(self.kita, einfuehrung=date(2027, 1, 1))
        self.assertEqual(set(y.values()), {"offen"})

    def test_keine_stillschweigende_wahl_des_monatsersten(self):
        k = v.bericht()["k1_bad_laasphe"]
        self.assertEqual(k["b"], ["2016-11-07", "2016-11-13"])
        self.assertEqual(k["vorlauf"][0][0], "2016-08-22")
        self.assertEqual(k["scheinvergleich"][1][0], "2016-09-26")
        varianten = k["varianten"]
        self.assertEqual(list(varianten), ["2018-02-05", "2018-02-12", "2018-02-19",
                                           "2018-02-26", "2018-03-05"])
        tage = [t for x in varianten.values() for t in x["starttage"]]
        self.assertEqual(tage, [f"2017-08-{i:02d}" for i in range(1, 32)])
        self.assertEqual(varianten["2018-03-05"]["vier_wochen"][1], "2018-04-01")
        for x in varianten.values():
            self.assertEqual(set(x["vergleich"].values()), {"offen"})

    def test_vor_einsicht_alle_moeglichen_zielwochen_zurueckhalten(self):
        b = v.bericht()
        zeiten = b["k1_bad_laasphe"]["zurückzuhalten"]
        self.assertEqual((zeiten[0], zeiten[-1], len(zeiten)), ("2018-02-05", "2018-04-01", 56))
        bund = b["k1_bundesmeldung"]
        self.assertEqual(bund["zurückzuhalten"], zeiten)
        self.assertEqual(bund["b"], ["2015-08-24", "2015-08-30"])
        self.assertEqual(bund["vorlauf"][0][0], "2015-06-08")

    def test_passung_keine_zusaetzliche_nutzung(self):
        d = v.bericht()["k1_mustertag"]
        self.assertEqual([d["zusatz"], d["vorher_passend"], d["zusätzlich_passend"]], [210, 420, 0])
        self.assertIsNone(d["reale_lücke"])
        self.assertEqual(v.rahmen([[360, 460], [960, 1200]])["zusätzlich_passend"], 210)

    def test_quelle_und_grenzen(self):
        b = v.bericht()
        self.assertFalse(b["freigabe"])
        self.assertIsNone(b["k1_rücktest"])
        self.assertIsNone(b["ausgangsgruppen"])
        self.assertIsNone(b["frühestes_glaubwürdiges_signal"])
        for key, e in b["belege"].items():
            if e["pfad"] == "K1" or e["stufe"] in {"umsetzung", "rueckblick"}:
                self.assertNotIn(key, b["lohn_sensitivität"])
                continue
            x = b["lohn_sensitivität"][key]
            self.assertLess(x["b"], e["datum"][:7])
            self.assertEqual(len(set(x["vorlauf"])), 12)
        belege = list(b["belege"].values())
        with self.assertRaises(ValueError):
            v.register(belege + belege)
        with self.assertRaises(ValueError):
            v.zeitfenster({}, self.f1, self.f6)
        self.f1["placebo"] = "2013-05"
        with self.assertRaises(ValueError):
            v.zeitfenster(b["belege"], self.f1, self.f6)
