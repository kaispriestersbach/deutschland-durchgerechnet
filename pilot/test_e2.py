"""E2 · Nur synthetische Strukturtests und absichtlich abgewiesene Übergaben."""
from copy import deepcopy
from fractions import Fraction
import json
import unittest

from pilot.e2.pruefen import bericht, fuer_e4, lade, pruefe, zugang
from pilot.e2.struktur import (gemeinsame_verteilung, jahre, kalibrieren, kontrollweg,
                              modell, neff, quantile, schluessel)


class E2(unittest.TestCase):
    def setUp(self):
        self.plan = lade("pilot/e2/plan.json")
        self.m = lade("pilot/e2/muster.json")

    def test_schluessel(self):
        self.assertEqual(modell(self.m), {"haushalte": 26, "personen": 50, "jobs": 26,
                                         "steuerfaelle": 38, "leistungsgemeinschaften": 26})
        p = [("p1","h1",False,"s1","l1"), ("p2","h2",False,"s2","l2")]
        j = [("j1","p1","h1"), ("j2","p1","h1")]
        self.assertEqual(schluessel(["h1","h2"], p, j)["jobs"], 2)
        for personen, jobs in [(p+p, j), (p, j+j), (p, [("j3","p1","h2")]),
                               (p, [("j3","p3","h1")]),
                               (p+[("k","h1",True,"s1","l1")], [("j","k","h1")]),
                               (p+[("p3","h1",False,"s2","l1")], j),
                               (p+[("p3","h1",False,"s1","l2")], j)]:
            with self.assertRaises(ValueError):
                schluessel(["h1","h2"], personen, jobs)

    def test_b4_zeitlich_getrennt(self):
        b = bericht()["b4_getrennt_nach_monat"]
        self.assertEqual({k:v["haushalte"] for k, v in b.items()},
                         {"2024-07": 1, "2025-02": 21, "2027-01": 2})
        self.assertEqual(b["2025-02"]["jobs"], 20)
        for key in ("erhebungsjahr","einkommensjahr"):
            with self.assertRaisesRegex(ValueError, key):
                jahre(self.plan, {**self.m, key: 2023})

    def test_kalibrierung_ohne_pruefanteile(self):
        zellen, raender = kalibrieren(self.m, self.plan["kalibrierung"])
        self.assertEqual(raender["N"], {"vorher":25,"faktor":"2","nachher":50})
        self.assertEqual(raender["S"], {"vorher":10,"faktor":"1","nachher":10})
        self.assertEqual([w for _, w in zellen["N-A-V"]], [2,4,2,4])
        self.assertEqual(sum(w for _, w in zellen["S-F-T"]), 4)
        self.assertEqual(bericht()["gruppen"]["S-F-T"]["masse_soll"], 3)
        with self.assertRaises(ValueError):
            kalibrieren(self.m, {"N": 0, "S": 10})

    def test_gewichte(self):
        zellen, _ = kalibrieren(self.m, self.plan["kalibrierung"])
        self.assertEqual(neff(zellen["N-A-V"]), Fraction(18, 5))
        self.assertEqual(neff(zellen["N-F-V"]), Fraction(121, 67))
        self.assertEqual(neff([]), None)
        for wert in (False, 0, -1, 1.0, None):
            self.m["gruppen"]["S-A-T"][0][1] = wert
            with self.assertRaises(ValueError):
                modell(self.m)

    def test_quantile_und_grenzgleichheit(self):
        zeilen = [(260000,2),(220000,4),(330000,4),(190000,2)]
        for weg in (kontrollweg, quantile):
            self.assertEqual(weg(zeilen, [10,50,90]), [190000,220000,330000])
        g = bericht()["gruppen"]["N-A-V"]
        self.assertEqual(g["quantile"]["vollstaendig"]["absoluter_fehler_cent"], [1000,0,0])
        self.assertEqual(g["synthetischer_test"], "bestanden")

    def test_ergänzungen(self):
        g = bericht()["gruppen"]["N-F-T"]
        self.assertEqual(g["fehlend"], 1)
        self.assertEqual(g["n_eff_belegt"], 3)
        self.assertEqual([g["quantile"][k]["ist_cent"][1] for k in ("vollstaendig","unten","oben")],
                         [160000,150000,160000])
        self.assertIn("Fehlwert", g["sperrgruende"])

    def test_kleine_und_leere_zellen(self):
        d = bericht()["gruppen"]
        self.assertEqual(d["N-F-V"]["extremgewichte"], 1)
        self.assertIn("Keine Überlappung", d["S-F-V"]["sperrgruende"])
        for k in ("N-F-V","S-F-V","S-A-V"):
            self.assertEqual(d[k]["quantile"], {})
        self.assertEqual(d["S-A-T"]["sperrgruende"], ["Quantil vollstaendig"])

    def test_marginalgleichheit(self):
        probe = gemeinsame_verteilung()
        self.assertEqual(probe["dreifachanteil_prozent"], [0,25])
        self.assertIsNone(probe["reale_verteilung"])
        for welt in probe["synthetische_tafeln"]:
            self.assertEqual([sum(spalte) for spalte in zip(*welt)], [2,2,2])

    def test_keine_verknuepfung_oder_hochrechnung(self):
        for zweck in ("Deutschland", "Personenverknüpfung", "Hochrechnung", "gesamt", None):
            with self.assertRaisesRegex(ValueError, "gesperrt"):
                zugang(zweck)
            with self.assertRaises(ValueError):
                bericht(zweck)
        with self.assertRaises(ValueError):
            lade("../daten.json")
        d = bericht()
        self.assertEqual(d["empirisch"], "gesperrt")
        self.assertIsNone(d["plan"]["empirische_toleranz"])
        self.assertFalse(d["hochrechnung"])
        for zusatz in ({"hochrechnung": True}, {"summe_bund": 123}, {"personen": []}):
            with self.assertRaises(ValueError):
                pruefe({**d, **zusatz})

    def test_uebergabe_ohne_kennungen(self):
        d = fuer_e4()
        self.assertEqual({k for k,g in d["gruppen"].items() if g["werte"] is not None},
                         {"N-A-T", "N-A-V"})
        for gruppe in d["gruppen"].values():
            for zeile in gruppe["werte"] or []:
                self.assertEqual(set(zeile), {"gewicht","basis_cent"})
        protokoll = json.loads(json.dumps(bericht()))
        pruefe(protokoll)
        geaendert = deepcopy(protokoll)
        geaendert["gruppen"]["S-A-V"]["n"] += 1
        with self.assertRaises(ValueError):
            pruefe(geaendert)
