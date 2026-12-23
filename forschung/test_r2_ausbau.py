"""Handrechnungen, gemeinsame Fälle und Gegenkonten für #81."""
from collections import Counter
import unittest

from bevoelkerung.modell import haushalte
from programmauftrag.r2.ausbau import regeln as r, pruefen as pr
from programmauftrag.r2.ausbau.ereignisse import geburt, kauf
from programmauftrag.r2.ausbau.register import register, parameter, lesen, ORT, KERN
from programmauftrag.r2.modell import Modell


class Ausbau(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = Modell()
        cls.reg = register()
        cls.w = cls.m.w = parameter(cls.reg, cls.m.w)
        cls.hh = {h.id: h for h in haushalte()}
        cls.details = {}
        cls.tab = pr.tabellen(cls.details)
        cls.profile = {(z["ID"], z["Partei"]): z for z in cls.tab["profile"]}

    def test_kern_und_belegpflicht(self):
        alle = lesen(ORT.parents[1]/"r0/konsens/register.csv")
        kern = {z["ID"] for z in alle if z["Feld"] in KERN}
        self.assertEqual(len(kern), 475)
        self.assertTrue(kern <= self.reg.keys())
        self.assertEqual(sum(z["R2_bisher"] for z in self.reg.values()), 68)
        self.assertTrue(all(z["Quelle"].startswith("https://") and z["Offen"]
                            and z["Umsetzung_oder_Grenze"] for z in self.reg.values()))
        self.assertEqual(self.w["N10"], (1, 2, 3))
        self.assertEqual(self.reg["bsw-20.1"]["Stand"], "Offen")

    def test_ereignisse_getrennt(self):
        ids = {i for z in self.tab["ereignisse"] for i in z["Regeln"].split()}
        self.assertTrue(all(self.reg[i]["Stand"] == "Einzelfall" for i in ids))
        self.assertTrue(all(z["R2_bisher"] or i in ids for i, z in self.reg.items()
                            if z["Stand"] == "Einzelfall"))
        self.assertEqual([z["Betrag"] for z in self.tab["ereignisse"]
                          if z["Regeln"].startswith("afd-20.1")], [0, 6, 6, 7])

    def test_kauf_und_geburt(self):
        self.assertEqual(kauf(900000, 2, 2, "union", self.w), 100000)
        self.assertEqual(kauf(900000, 2, 2, "union", self.w, False), 900000)
        self.assertEqual(kauf(900000, 2, 2, "fdp", self.w), 200000)
        self.assertEqual(geburt(19999, self.w), (0, 20000))
        self.assertEqual(geburt(20000, self.w), (20000, 0))

    def test_splitting(self):
        # Vier Tarifteile zu 15000 Euro. Grenze exakt erreicht.
        self.assertEqual(r.steuern(6123000, 0, 2, 2, 0, "afd", self.w, r.Lauf(), False), (0,)*4)
        self.assertGreater(r.steuern(6123000, 0, 2, 1, 0, "afd", self.w, r.Lauf(), False)[0], 0)

    def test_kindergeld_oder_freibetrag(self):
        for basis in (10000, 180000):
            t = r.steuern(100*(basis+1230), 0, 2, 1, 0, "", self.w, r.Lauf(), False)[0]
            ohne = 2*r.tarif(50*basis, "", self.w)
            mit = 2*r.tarif(50*(basis-9756), "", self.w)
            self.assertEqual(t-310800, min(ohne-310800, mit))

    def test_alleinerziehend(self):
        self.assertEqual(r.familie(1, 2, "", self.w, r.Lauf()), (51800, 1951200, 450000, 0))
        self.assertEqual(r.familie(1, 1, "linke", self.w, r.Lauf()), (35000, 975600, 0, 91260))
        for p, wert in [("spd", 0), ("gruene", -106500)]:
            self.assertEqual(r.steuern(0, 0, 1, 1, 0, p, self.w, r.Lauf(1), False)[3], wert)

    def test_progression(self):
        def steuer(x):
            return r.tarifteil(100*x, "fdp", self.w, r.Lauf())
        self.assertEqual(steuer(13348), 0)
        self.assertEqual(steuer(96600), (96600-13348)*28//100*100)
        self.assertEqual(steuer(96700)-steuer(96600), 4200)
        self.assertEqual(steuer(300100)-steuer(300000), 4500)
        for schwelle in (13348, 96600, 277825):
            self.assertLessEqual(steuer(schwelle-1), steuer(schwelle))
            self.assertLessEqual(steuer(schwelle), steuer(schwelle+1))

    def test_transfer_und_entzug(self):
        h = self.hh["Alleinerziehend-1500-1-0-1"]
        z = r.rechnen(h, "linke", self.m, r.Lauf(1, "Bezug"))
        self.assertEqual(z["Kindergeld"], 12*9100)
        self.assertEqual(z["Grundzahlung"], 12*25900)
        self.assertEqual(z["Mehrnetto_alt"], 3600)
        self.assertEqual(r.rechnen(h, "fdp", self.m, r.Lauf(1, "Bezug"))["Mehrnetto_neu"], 4800)
        self.assertIsNone(r.rechnen(h, "linke", self.m, r.Lauf())["Bezug_neu"])

    def test_auswahl_ist_paarweise(self):
        self.assertEqual(len(self.profile), 267*7)
        for p in r.PARTEIEN:
            rows = [self.profile[i, p] for i in self.hh]
            for z in rows:
                self.assertEqual(z["Vermögen"], self.hh[z["ID"]].bestand)
                self.assertEqual(z["A"] is None, bool(z["Lücke"]))
                self.assertEqual(z["Transfer A"] is None, bool(z["Transferlücke"]))
                self.assertEqual(z["Transfer B"] is None, z["Vollbezug A"] is None)
            for name, n, mass in [("A", 172, 35302000), ("Transfer A", 96, 16411000)]:
                ok = [z for z in rows if z[name] is not None]
                self.assertEqual((len(ok), sum(z["Gewicht"] for z in ok)), (n, mass))

    def test_altbestand_reproduziert(self):
        for alt in lesen(ORT.parent/"haushalte/ergebnisse/profile.csv"):
            z = self.profile[alt["ID"], alt["Partei"]]
            if z["Bisher"] is not None:
                self.assertEqual(z["Bisher"], int(alt["Vorteil"]))
                if z["Kinder"] == "0":
                    self.assertEqual(z["Referenzumbau"], z["Bisher"])

    def test_einzelproben(self):
        z = self.profile["PaarMitKind-5000-2-0-x", "afd"]
        self.assertEqual(z["A"]-z["Kein Kindergeld"], 2*25900*12)
        for z in self.profile.values():
            if z["Partei"] != "linke":
                self.assertEqual(z["A"], z["Kein Klima"])
            if z["Partei"] != "gruene":
                self.assertEqual(z["Neuehe"], z["A"])

    def test_klima_budget(self):
        tab = {z["Partei"]: z for z in self.tab["klima"]}
        for p, wert in [("gruene", 150), ("fdp", 200), ("union", 50), ("linke", 320)]:
            self.assertAlmostEqual(tab[p]["Direkt_je_Kopf_EUR"], wert, delta=.005)
            self.assertAlmostEqual(tab[p]["Rest_je_Kopf_EUR"], 200-wert, delta=.005)
        for z in self.profile.values():
            if z["Partei"] == "linke":
                self.assertEqual(z["CO₂-Rückgabe"], z["A"])

    def test_zerlegung(self):
        for z in self.tab["zerlegung"]:
            self.assertEqual(z["Vorteil"]+z["Handel"]+z["Staat"], 0)
            self.assertEqual(z["Nettoänderung"]+z["Preis"], z["Vorteil"])
            self.assertEqual(z["Vorteil"], self.profile[z["ID"], z["Partei"]][z["Variante"]])
            self.assertEqual(z["Rest"], 1200*self.hh[z["ID"]].rest+z["Vorteil"])

    def test_anzeige_je_lauf(self):
        for i, parteien in self.details.items():
            for p, laeufe in parteien.items():
                for lauf, posten in laeufe.items():
                    self.assertEqual(sum(posten.values()), self.profile[i, p][lauf])

    def test_gruppen(self):
        self.assertEqual(Counter(z["Partei"] for z in self.tab["varianten"]),
                         {p: len(pr.LAEUFE) for p in r.PARTEIEN})
        for z in self.tab["gruppen"]:
            if z["Auswertbar"]:
                self.assertAlmostEqual(z["Gewinn_pct"]+z["Gleich_pct"]+z["Verlust_pct"], 100, places=3)
            else:
                self.assertIsNone(z["Saldo_EUR"])
