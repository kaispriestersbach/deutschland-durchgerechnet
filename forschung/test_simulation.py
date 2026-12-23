"""Gegenproben für die interne Simulation aus einem frischen Checkout."""
from dataclasses import replace
import unittest

from forschung.simulation.abgleich import auszug, gegenprobe
from forschung.simulation.basis import (DEZILE, PAKETE, RENTEN, TYPEN, QUELLE, gewichte,
                                        mittel, population, steuerimpuls)
from forschung.simulation.bestand import abgabe
from forschung.simulation.modell import (JAHRE, KANAELE, STANDARD, VARIANTEN, WEGE, betrieb, eingriff,
                                         finanzieren, jahrgang, konsumquoten, lauf, lohnkurve,
                                         summe, verteilung)
from forschung.simulation.pruefen import abdeckung, kalibrierung


class InterneSimulation(unittest.TestCase):
    def test_population(self):
        for breite, kind in ((1., .3), (.5, .5), (0., .3)):
            hh = population(15, breite, kind)
            self.assertAlmostEqual(mittel(hh, "essen")/12, 333.77)
            self.assertAlmostEqual(sum(h["renten"]*h["w"] for h in hh), RENTEN)
            selbst = lambda d: sum(h["personen"]*h["w"] for h in hh if h["d"] == d)
            for d in DEZILE:
                self.assertAlmostEqual(selbst(d), selbst("D1"))
            for t, w in gewichte().items():
                g = [h for h in hh if h["typ"] == t]
                self.assertAlmostEqual(sum(h["w"] for h in g), w)
                self.assertAlmostEqual(mittel(g, "netto"), QUELLE["afd", t][0])

    def test_ifo_ohne_ergaenzungen(self):
        for z in kalibrierung():
            if z["gruppe"] == "Gesamt":
                self.assertLess(abs(z["statisch_abstand"]), .4)
                self.assertLess(abs(z["reaktion_abstand"]), .9)
            if z["gruppe"] in TYPEN:
                self.assertLess(abs(z["reaktion_abstand"]), 1e-6)
        for p in PAKETE:
            r = next(lauf(p, VARIANTEN["eng"], "kredit"))
            self.assertEqual(r["staat"], float(PAKETE[p]["Staat_reaktion"]))
            self.assertEqual(r["angebot"], float(PAKETE[p]["Angebot_tsd"]))
            self.assertAlmostEqual(r["steuer"], r["vor"])
            self.assertAlmostEqual(r["steuer"], r["netto"])

    def test_einheitlicher_prozentualer_abgleich(self):
        for p in PAKETE:
            z = [r for r in kalibrierung() if r["gruppe"] in DEZILE and r["partei"] == p]
            q = [r["reaktion_abstand"]/r["netto_modell"] for r in z]
            self.assertLess(max(q)-min(q), 1e-7)
            for typ in ("gradient", "beide", "typ"):
                change = steuerimpuls(p, 2, strukturmodell=typ)
                self.assertTrue(all(h["netto"]+v >= 0 for h, v in zip(population(), change)))

    def test_nullfall(self):
        for p in PAKETE:
            z = next(lauf(p, replace(STANDARD, kanaele=())))
            for k, v in z.items():
                if k not in ("partei", "jahr", "weg", "gruppen"):
                    self.assertAlmostEqual(v, 0., msg=k)

    def test_lohnkurve(self):
        self.assertAlmostEqual(lohnkurve(12.82), 0)
        self.assertAlmostEqual(lohnkurve(13.90), 275)
        self.assertAlmostEqual(lohnkurve(14.60), 590)
        self.assertAlmostEqual(lohnkurve(14.61)-590, lohnkurve(15.01)-lohnkurve(15.))
        for p in ("gruene", "spd", "bsw"):
            self.assertEqual(list(lauf(p))[-1]["brutto"], 0)

    def test_preisweitergabe(self):
        for k, s in (("spd", 5), ("bsw", 0), ("afd", 7)):
            for q in (0., .7, 1.):
                r = next(lauf(k, replace(STANDARD, preis=q, kanaele=("essen",))))
                self.assertAlmostEqual(r["vor"], 333.77*6*(7-s)*q/107)
                self.assertAlmostEqual(r["staat"]+r["handel"]+r["vor"]*sum(gewichte().values())/1000, 0)
                if q == 1:
                    self.assertAlmostEqual(r["handel"], 0)

    def test_klima(self):
        for p in ("afd", "fdp", "bsw"):
            r = next(lauf(p, replace(STANDARD, kanaele=("klima",)), "kredit"))
            self.assertAlmostEqual(r["staat"], -16.17)
            self.assertAlmostEqual(r["netto"], r["vor"] if p == "fdp" else 0)
            if p != "fdp":
                self.assertAlmostEqual(r["arm_fix"], 0)

    def test_konsumkalibrierung(self):
        hh = population()
        q = konsumquoten(hh, STANDARD)
        self.assertAlmostEqual(max(q)-min(q), .06)
        self.assertAlmostEqual(summe(hh, q)*1000/sum(gewichte().values()), .51)
        self.assertEqual(set(konsumquoten(hh, VARIANTEN["statisch"])), {0.})

    def test_rente_und_vermoegen(self):
        z = next(lauf("bsw"))
        self.assertAlmostEqual(z["staat_rente"], -120*12*.8*RENTEN/1000)
        self.assertAlmostEqual(z["staat_vermoegen"], 40.683*25/1000, places=5)
        self.assertAlmostEqual(summe(population(), abgabe("bsw", "flach", 1., .3)), 0)
        x = next(lauf("linke", replace(STANDARD, kanaele=("vermoegen",))))
        self.assertLess(x["vor"], 0)
        self.assertAlmostEqual(x["netto"], 0)
        self.assertAlmostEqual(x["arm_fix"], 0)
        self.assertAlmostEqual(x["konsum"], 0)

    def test_firmen(self):
        self.assertAlmostEqual(betrieb("praemie", 2026, STANDARD), .08*270.716)
        self.assertAlmostEqual(betrieb("erhoehen", 2026, STANDARD), -39.164161*2/3)
        self.assertLess(betrieb("senken", 2029, STANDARD), betrieb("senken", 2026, STANDARD))

    def test_budget_und_bestaende(self):
        for p in PAKETE:
            for weg in WEGE:
                alt = kapital = ew = 0.
                for r in lauf(p, weg=weg):
                    self.assertAlmostEqual(r["staat"]-r["zins"]+r["rueck"]+r["umlage"], r["saldo"])
                    self.assertAlmostEqual(alt*.01, r["zins"])
                    self.assertAlmostEqual(alt-r["saldo"], r["schuld"])
                    self.assertAlmostEqual(kapital*.9+r["invest"], r["kapital"])
                    self.assertAlmostEqual(r["nach"]+r["beitrag"], r["vor"])
                    self.assertAlmostEqual(r["kumuliert"], ew+r["nach"])
                    self.assertAlmostEqual(r["staat"], sum(r["staat_"+k] for k in KANAELE))
                    if weg == "kredit":
                        self.assertEqual(r["umlage"], 0.)
                    if weg == "mix" and r["saldo"] < 0:
                        self.assertAlmostEqual(r["umlage"]+r["ausfall"], -r["saldo"]-r["ausfall"])
                    alt, kapital, ew = r["schuld"], r["kapital"], r["kumuliert"]

    def test_kopfpauschale_begrenzt_auf_geld(self):
        hh = [dict(netto=25., erw=1, w=1., rang=1)]
        e = dict(staat={"test": -1.}, vermoegen=[0.], budget=[10.], geld=[0.])
        f = finanzieren(hh, e, VARIANTEN["statisch"], "kopf", 0)
        self.assertEqual(f["last"], [25.])
        self.assertAlmostEqual(f["ausfall"], .975)
        self.assertAlmostEqual(f["saldo"], -.975)

    def test_gini_und_gewichtung(self):
        hh = [dict(netto=v, personen=2, kinder=1, skala=1, w=1.) for v in (1, 4, 7)]
        r = verteilung(hh, [0., 0., 0.])
        self.assertAlmostEqual(r["gini"], 1/3)
        self.assertAlmostEqual(r["arm"], 100/3)
        self.assertAlmostEqual(r["kinder"], 100/3)
        self.assertAlmostEqual(r["luecke"], 1.4/3)

    def test_zeitpunkt(self):
        for p in PAKETE:
            z = list(lauf(p, VARIANTEN["spaeter"]))
            self.assertEqual([r["jahr"] for r in z], list(JAHRE))
            self.assertEqual(z[0]["nach"], 0.)
            self.assertEqual(z[1]["zins"], 0.)
            self.assertAlmostEqual(z[1]["vor"], jahrgang(p, 2027, STANDARD, "mix")["vor"])

    def test_zweite_rechnung(self):
        t = list(gegenprobe())
        self.assertEqual(len(t), 105)
        werte = {(r["partei"], r["lauf"]): round(r["nach"]) for r in t if not r["anteil"]}
        self.assertEqual(werte["fdp", "Vollbezug"], 619)
        self.assertEqual(werte["fdp", "Vorrang"], -42)
        self.assertEqual(werte["union", "Vorrang"], 201)
        self.assertEqual(werte["linke", "ifo fest"], 1007)
        self.assertTrue(all(z["staat"] >= -1e-6 for z in t if z["anteil"] == 1))
        with self.assertRaises(ValueError):
            auszug(b"fremde Tabelle")

    def test_felder(self):
        t = list(abdeckung())
        self.assertEqual(len(t), 7*35)
        self.assertEqual(sum(r["positionen"] for r in t), 10309)
        self.assertTrue(all(r["stand"] == "offen" for r in t if r["feld"] == "MI"))
        self.assertTrue(all(r["belege"] for r in t if r["stand"] == "Teilregel"))

    def test_ungueltige_parameter(self):
        for kw in (dict(tempo=(1., .75, .5, 0)), dict(reaktion=-.1), dict(kanaele=("lohn",)*2),
                   dict(zins=float("nan")), dict(preis=1.1), dict(spitze="falsch")):
            with self.assertRaises(ValueError):
                replace(STANDARD, **kw)
        with self.assertRaises(ValueError):
            eingriff("afd", 2025, STANDARD)
        with self.assertRaises(ValueError):
            next(lauf("spd", weg="offen"))
        with self.assertRaises(ValueError):
            summe(population(), [1.])
