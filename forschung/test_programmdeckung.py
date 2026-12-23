"""Direkte Prüfungen von Deckung, Doppelzählung, Ausgangslauf und Verteilungswirkung."""
import unittest
from collections import defaultdict

from forschung.simulation.deckung.modell import ORT, mittel, register
from forschung.simulation.finanzierung.pruefen import lesen
from forschung.simulation.steuer.regeln import Fall, Paket, Person, PROGRAMM, veranlagen


def daten(name):
    return lesen(ORT/"ergebnisse"/(name+".csv"))


class Programmdeckung(unittest.TestCase):
    def test_titel_und_belege(self):
        basis = mittel()
        self.assertAlmostEqual(basis["ressort"]+basis["bundestag"], 1.975028)
        self.assertAlmostEqual(basis["zivil"], 1.478763)
        self.assertAlmostEqual(basis["zuschuss"], 1.683)
        self.assertEqual(register(), daten("register"))
        moeglich = {r["regel"] for r in register() if r["status"] == "variante"}
        self.assertEqual(len(moeglich), 8)
        self.assertEqual(moeglich, {r["regel"] for r in daten("konten")})

    def test_kapital_nur_im_zusatzlauf(self):
        alt, neu = Paket("gruene", PROGRAMM), Paket("gruene", PROGRAMM, kapital_tarif=True)
        for kapital in (0, 100000, 3000000):
            f = Fall((Person(lohn=11000000, kapital=kapital),))
            a, b = [veranlagen(f, m)[0] for m in (alt, neu)]
            if kapital <= 100000:
                self.assertEqual(a, b)
            else:
                self.assertLess(a["abgeltung"], 0)
                self.assertEqual(b["abgeltung"], 0)
                self.assertLess(sum(b.values()), sum(a.values()))
        with self.assertRaises(ValueError):
            Paket("union", PROGRAMM, kapital_tarif=True)

    def test_gegenkonten(self):
        deckung = defaultdict(float)
        for r in daten("konten"):
            def total(keys):
                return sum(float(r[k]) for k in keys.split())
            staat = float(r["oeffentlich"])
            self.assertAlmostEqual(total("haushalte betriebe ausland"), -staat, delta=2e-6)
            self.assertAlmostEqual(total("bund laender kommunen kassen rundfunk"), staat, delta=3e-6)
            self.assertAlmostEqual(float(r["brutto"])-float(r["ausfall"]), staat, delta=2e-6)
            deckung[r["partei"], r["jahr"]] += staat
        self.assertAlmostEqual(deckung["union", "2029"], 1.975028*.1*.6, delta=1e-6)
        self.assertAlmostEqual(deckung["afd", "2026"], .05996/2+1.683/16, delta=1e-6)
        schuld = defaultdict(float)
        alt = {(z["partei"], z["jahr"], z["weg"]): z
               for z in lesen(ORT.parent/"finanzierung/ergebnisse/jahre.csv")}
        for r in daten("jahre"):
            key = p, jahr, weg = r["partei"], r["jahr"], r["weg"]
            a = alt.pop(key)
            self.assertEqual(a["direkt"], r["direkt_alt"])
            self.assertEqual(a["nach"], r["alt"])
            self.assertAlmostEqual(float(r["direkt"])-float(a["direkt"]), deckung[p, jahr], delta=4e-6)
            self.assertAlmostEqual(sum(float(r[k]) for k in ("haushalte", "betriebe", "ausland",
                                                              "zins", "saldo")), 0., delta=3e-6)
            self.assertAlmostEqual(float(r["zins"]), .01*schuld[p, weg], delta=1e-6)
            schuld[p, weg] -= float(r["saldo"])
            self.assertAlmostEqual(float(r["schuld"]), schuld[p, weg], delta=3e-6)
            self.assertAlmostEqual(float(r["luecke"]), max(0., float(r["zins"])-float(r["direkt"])),
                                   delta=2e-6)
        self.assertFalse(alt)

    def test_teilbasis_und_parteiwert_alternativ(self):
        proben = {(r["partei"], r["fall"]): r for r in daten("proben")}
        for p in ("spd", "bsw", "linke"):
            self.assertEqual(float(proben[p, "teil"]["deckung"]), 1.75567)
            self.assertEqual(float(proben[p, "weitergabe"]["deckung"]), 1.75567)
            self.assertLess(float(proben[p, "weitergabe"]["nach"]), float(proben[p, "teil"]["nach"]))
            if p != "linke":
                self.assertNotIn((p, "parteiwert"), proben)
        self.assertEqual(float(proben["linke", "parteiwert"]["deckung"]), 36.)
        self.assertEqual(float(proben["linke", "teil"]["umlage"]), 0.)
        self.assertGreater(float(proben["linke", "viertel_umsatz"]["luecke"]), 0.)

    def test_ausgangsgruppen_und_vorzeichen(self):
        tab = {(r["partei"], r["jahr"], r["weg"], r["gruppe"]): r for r in daten("gruppen")}
        self.assertEqual(len(tab), 2912)
        for r in daten("robustheit"):
            if r["fall"] in ("null", "teil"):
                for w in ("mix", "netto", "kopf", "kredit"):
                    z = tab[r["partei"], "2026", w, r["gruppe"]]
                    self.assertAlmostEqual(float(r[w]), float(z["alt" if r["fall"] == "null" else "nach"]),
                                           delta=1e-6)
        zehntel = [r for r in daten("wechsel") if r["gruppe"].startswith("D")]
        self.assertEqual(len(zehntel), 70)
        self.assertEqual([sum(int(z[k]) for z in zehntel) for k in
                          ("bisher", "neu", "beide_alt", "beide_neu")], [44, 41, 46, 45])
