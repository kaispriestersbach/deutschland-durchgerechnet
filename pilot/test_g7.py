"""Vergabeprobe • künstliche Daten, unabhängige Handrechnungen, keine Fachprüfung."""
import json
from unittest import TestCase

from pilot.g7 import pruefen as g
from pilot.g7.modell import lauf, warteprofil, zeitbilanz


class G7(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = g.pruefe(g.bericht())

    def setUp(self):
        self.v = g.lade("forschung/p09/vertrag.json")
        self.p = g.lade("pilot/g7/plan.json")

    def test_p09_zeitlinie(self):
        m = self.d["monate"]
        self.assertEqual(len(m), 13)
        self.assertEqual([x["plaetze"] for x in m], [8]*4+[12]*9)
        self.assertEqual([x["verdraengt"] for x in m], [0]*4+[4]*9)
        self.assertEqual(sum(x["dienstantritte"] for x in m), 12)
        self.assertEqual(sum(x["aus_nachbarort"] for x in m), 4)
        self.assertEqual((m[0]["monat"], m[6]["monat"], m[12]["monat"]),
                         ("2026-01","2026-07","2027-01"))
        for x in m:
            self.assertEqual(x["netto"], 8)
            for k in g.WEGE:
                self.assertEqual(x[k]["entlastung_minuten"], 2400)
                self.assertEqual(x[k]["offen"] + x[k]["zugeteilt"], 20)
        self.assertEqual(m[6]["agenten"]["verlust_nachbar_minuten"], 1200)
        self.assertEqual(m[6]["agenten"]["luecke_minuten"], 120)

    def test_reihenfolge(self):
        m = self.d["monate"]
        self.assertEqual(m[0]["agenten"]["neu"], [13,18,0,15,9,3,5,6])
        self.assertEqual(m[4]["agenten"]["neu"], [4,14,10,17])
        for k in g.WEGE:
            ids = [i for z in m for i in z[k]["neu"]]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertEqual(ids, m[-1][k]["kinder"])
        self.assertEqual(m[-1]["warteschlange"]["kinder"], list(range(12)))

    def test_verspaetete_schicht(self):
        self.v["regeln"]["reform"]["dienstantritte"][1]["monat"] = 7
        m, z = lauf(self.v, self.p, "warteschlange", 10, 37)
        self.assertEqual(m[6]["nachbarplaetze"], 4)
        self.assertEqual(m[6]["vergabe"]["luecke_minuten"], 180)
        self.assertEqual(m[7]["vergabe"]["verlust_nachbar_minuten"], 1200)
        self.assertEqual(z[8], 7)

    def test_sperren(self):
        for k in (-1, 11, 0.5, True):
            with self.assertRaises(ValueError):
                lauf(self.v, self.p, "agenten", k, 37)
        self.v["regeln"]["reform"]["dienstantritte"][0]["aus_nachbarort"] = 1
        with self.assertRaises(ValueError):
            lauf(self.v, self.p, "agenten", 3, 37)

    def test_doppelte_entlastung(self):
        soll = {("Ort", 1): 300, ("Nachbar", 1): -300}
        ok = [("Ort", 1, 300), ("Nachbar", 1, -300)]
        self.assertEqual(zeitbilanz(ok, soll), 0)
        for fehler in (ok+ok, ok+ok[:1], ok[:1], [("Ort", 1, 0), ("Nachbar", 1, 0)],
                       ok+[("Betrieb", 1, 300)]):
            with self.assertRaises(ValueError):
                zeitbilanz(fehler, soll)

    def test_knappheit(self):
        for zahl, geteilt in ((0,10), (1,11), (3,12), (10,12)):
            for x in self.d["diensttauschprobe"][str(zahl)].values():
                self.assertEqual(x["frei"], 12-geteilt)
                self.assertEqual(x["netto_genutzt"], geteilt-4)
                self.assertEqual(x["entlastung_minuten"], 300*(geteilt-4))
                self.assertLessEqual(x["tausch_genutzt"], zahl)

    def test_zensierung(self):
        p = warteprofil([None, 0, 12, 4], [0,1,2,3])
        self.assertEqual(p["wartemonate_bis_t12"], 28)
        self.assertEqual(p["median_monate"], 4)
        self.assertEqual(p["zensiert"], 1)
        self.assertIsNone(warteprofil([None, None, 4], [0,1,2])["median_monate"])
        with self.assertRaises(ValueError):
            warteprofil([0,13], [0,1])

    def test_verteilung(self):
        r = self.d["knapp"]["verteilungen"]
        for k, direkt, tausch in [("warteschlange",0.8,10.4), ("los_fest",2.4,8.8), ("agenten",2.8,8.4)]:
            self.assertEqual(r[k]["gesamt"]["mittel_bis_t12"], 5.6)
            self.assertEqual(r[k]["direkt"]["mittel_bis_t12"], direkt)
            self.assertEqual(r[k]["diensttausch"]["mittel_bis_t12"], tausch)
            self.assertEqual(r[k]["gesamt"]["zensiert"], 8)
            self.assertEqual(r[k]["gesamt"]["median_monate"], 4)
            self.assertEqual(self.d["entwicklungstest"]["fehler"][k]["gesamt"]["abstand_verteilung_monate"], 0)

    def test_losstreuung(self):
        r = self.d["losprobe"]
        for k in ("los_fest", "agenten"):
            self.assertEqual(sum(r[k]["zuteilungen_je_kind"]), 1200)
        self.assertEqual(r["los_fest"]["zuteilungen_je_kind"][13:], [0]*7)
        self.assertGreater(min(r["agenten"]["zuteilungen_je_kind"]), 0)

    def test_keine_empirische_freigabe(self):
        self.assertEqual(self.d["referenz"]["kunstfall"]["agenten"]["nur_zugeteilte_nach_klasse"],
                         [8,0,4,0,0])
        self.assertIsNone(self.d["referenz"]["externer_fehler"])
        self.assertIsNone(self.d["uebernommenes_modell"])
        self.assertFalse(self.d["freigabe"])
        with self.assertRaises(ValueError):
            g.bericht("Empirische Modellwahl")
        d = json.loads(json.dumps(self.d))
        d["monate"][6]["agenten"]["entlastung_minuten"] += 1200
        with self.assertRaises(ValueError):
            g.pruefe(d)
