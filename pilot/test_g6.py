"""G6 · Ausländische Finanzierung, alternative Reaktionen und Ausgabesperren."""
from copy import deepcopy
from unittest import TestCase
from unittest.mock import patch

from pilot.g1.pruefen import aussenpfad
from pilot.g4.pruefen import uebergabe
from pilot.g6 import pruefen as g6


class Aussenwirtschaft(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bericht = g6.bericht()
        cls.konstant = cls.bericht["paare"]["konstant"]["jahre"]
        cls.bruch = cls.bericht["paare"]["bruch"]["jahre"]

    def test_quellenkontrolle(self):
        r = self.bericht["referenz"]
        self.assertEqual(r["nachgerechnet_prozent"], {"vorjahr": 3.1, "vormonat": 1.1})
        self.assertEqual(r["nachgerechnet_prozentpunkte"], [0.1, -0.4, -1.4, 0.0])
        self.assertIsNone(r["parameter"])
        for name in g6.STAND:
            with patch.dict(g6.STAND, {name: "0" * 64}), self.assertRaises(ValueError):
                g6.bericht()

    def test_gleiche_pfade(self):
        self.assertEqual(list(self.bruch), list(map(str, range(2025, 2046))))
        for j in range(2025, 2030):
            self.assertEqual(self.bruch[str(j)], self.konstant[str(j)])
        for k, v in (("importpreis_index", 132), ("energiepreis_index", 121),
                     ("zinsveraenderung_basispunkte", 0), ("partnerreaktion", "Euro-Austritt")):
            basis = aussenpfad("W2", "bruch")
            reform = deepcopy(basis)
            reform["jahre"]["2030"][k] = v
            for b in (basis, reform):
                with self.assertRaises(ValueError):
                    g6.lauf(b, reform)
        pfad = aussenpfad("W1", "konstant")
        with self.assertRaises(ValueError):
            g6.lauf(pfad, pfad)

    def test_kredit_und_konten(self):
        for pfad, ende in ((self.konstant, 2429737), (self.bruch, 2677088)):
            for name in g6.STRUKTUREN:
                anfang = 0
                for j, r in pfad.items():
                    paar = r["strukturen"][name]
                    self.assertEqual(paar["basis"]["ende_cent"], 0)
                    self.assertEqual(paar["basis"]["zusatzimporte_cent"], 0)
                    d = paar["reform"]
                    self.assertEqual(d["anfang_cent"], anfang)
                    self.assertEqual(d["ende_cent"], anfang + d["transfer_cent"] + d["zinskosten_cent"])
                    self.assertEqual(d["zusatzimporte_cent"], 12000 if j >= "2026" else 0)
                    self.assertEqual(sum(d["zahlungsstroeme_cent"].values()), 0)
                    anfang = d["ende_cent"]
                self.assertEqual(anfang, ende)

    def test_nominal_und_preisbasis(self):
        a, b = [p["2030"]["strukturen"]["einfach"]["reform"] for p in (self.konstant, self.bruch)]
        self.assertEqual(a["anfang_cent"], 412161)
        self.assertEqual(a["anfang_cent"], b["anfang_cent"])
        self.assertEqual((a["zinskosten_cent"], b["zinskosten_cent"]), (8243, 12365))
        self.assertEqual((a["importe_zu_2025_cent"], b["importe_zu_2025_cent"]), (12000, 10909))
        self.assertEqual(a["zusatzimporte_cent"], b["zusatzimporte_cent"])
        halbcent = g6.finanzierung(self.bericht["transfer"], 2030, "reform", 25, 0)
        self.assertEqual(halbcent["zinskosten_cent"], 1)

    def test_getrennte_strukturen(self):
        soll = {"einfach": (450, 950000), "partner": (360, 950000),
                "investoren": (450, 665000), "beide": (360, 665000)}
        for name, werte in soll.items():
            for arm in g6.ARME:
                d = self.bruch["2035"]["strukturen"][name][arm]
                self.assertEqual((d["exportmenge_stueck"], d["investition_cent"]), werte)
                self.assertEqual(d["exportmenge_stueck"] + d["uebrige_exporte_stueck"], 900)
                self.assertEqual(d["investition_cent"] + d["uebrige_investitionen_cent"], 1900000)
                c = self.konstant["2035"]["strukturen"][name][arm]
                self.assertEqual((c["exportmenge_stueck"], c["investition_cent"]), (500, 1000000))

    def test_energie_nur_lesen(self):
        basis = aussenpfad("W2", "bruch")
        d = uebergabe(basis, basis)
        self.assertEqual(self.bruch["2035"]["g4"], {"basis_cent": 282000,
                         "reform_cent": 160000, "erneut_gebucht_cent": 0})
        with self.assertRaises(ValueError):
            g6.energie(basis, basis, d, gebucht=[d["zeilen"][0]["schluessel"]])
        d["zeilen"][10]["energieausgaben_cent"] += 19000
        with self.assertRaises(ValueError):
            g6.energie(basis, basis, d)

    def test_strukturbruch_sperrt(self):
        self.assertIsNone(self.bericht["externes_votum"])
        self.assertFalse(self.bericht["kopplung"])
        for j, r in self.bruch.items():
            self.assertEqual(r["strukturbruch"], j >= "2030")
            self.assertFalse(r["uebertragbar"])
            self.assertIsNone(r["gesamtwirkung"])
        for key, wert in (("gesamtwirkung", 0), ("uebertragbar", True), ("strukturbruch", False)):
            d = deepcopy(self.bericht)
            d["paare"]["bruch"]["jahre"]["2030"][key] = wert
            with self.assertRaises(ValueError):
                g6.pruefe(d)

    def test_falsche_eingaben(self):
        for n in (False, None, -1, 200.0):
            with self.assertRaises(ValueError):
                g6.finanzierung(self.bericht["transfer"], 2030, "basis", n, 0)
        with self.assertRaises(ValueError):
            g6.verteilung(self.bericht["teilprobe"], self.bruch["2030"]["aussenpfad"], "unbekannt")
