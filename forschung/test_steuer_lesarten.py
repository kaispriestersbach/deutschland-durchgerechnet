"""Regelwechsel, Vorzeichen und vollständige Zerlegung auf festen Gruppen."""
from math import fsum
import unittest

from forschung.simulation.steuer.bestand import lesen
from forschung.simulation.steuer.lesarten.modell import REGELN, mehrbetrag, paket, szenarien
from forschung.simulation.steuer.lesarten.pruefen import zuordnung
from forschung.simulation.steuer.regeln import (FELDER, IFO, PROGRAMM, Fall, Paket, Person, rechnen,
                                                veranlagen)
from forschung.simulation.steuer.vergleich import ALLE


def tabelle(name):
    return lesen("simulation/steuer/lesarten/ergebnisse/"+name+".csv")


class Lesarten(unittest.TestCase):
    def test_schalter_und_endpunkte(self):
        for p, regeln in REGELN.items():
            kern = [name for art, name, _ in szenarien(p) if art != "zusatz"]
            self.assertEqual(len(set(kern)), 2**len(regeln))
            for f in (Fall((Person(),), (4, 8), vorschuss=True),
                      Fall((Person(rente=800000),)),
                      Fall((Person(lohn=2300000),), (1, 3, 10, 15), volljaehrig=1),
                      Fall((Person(gewinn=21000000), Person(kapital=1400000)), (12,), True)):
                self.assertEqual(rechnen(f, paket(p)), rechnen(f, Paket(p, PROGRAMM)))
                self.assertEqual(rechnen(f, paket(p, tuple(regeln))), rechnen(f, Paket(p, IFO)))
        for args in (("afd", ("schwelle",)), ("bsw", ("pruefung", "pruefung")),
                     ("linke", ("schwelle",), "gerade"), ("bsw", (), "bestand")):
            with self.assertRaises(ValueError):
                paket(*args)

    def test_linke_regeln_einzeln(self):
        f = Fall((Person(),), (3,))
        m = paket("linke")
        t = paket("linke", ("schwelle",))
        a = paket("linke", ("anrechnung",))
        self.assertEqual(rechnen(f, m), rechnen(f, t))
        self.assertEqual(rechnen(f, m)[1][0]-rechnen(f, a)[1][0], 35000*12)
        self.assertEqual(a.steuer(7500000), m.steuer(7500000))
        self.assertGreater(t.steuer(7500000), m.steuer(7500000))
        self.assertEqual(t.steuer(2214700), m.steuer(2214700))
        self.assertLess(paket("linke", probe="gerade").steuer(5000000), m.steuer(5000000))

    def test_linke_familien(self):
        f = Fall((Person(),), (4,), vorschuss=True)
        self.assertEqual(veranlagen(f, paket("linke", probe="erstattung"))[0]["gutschrift"], 202800)
        self.assertEqual(veranlagen(f, paket("linke"))[0]["gutschrift"], 0)
        self.assertEqual(paket("linke", probe="staffel").hoechstbetraege((5, 6, 13, 14)),
                         (29700, 31382, 31382, 37900))
        self.assertEqual(rechnen(f, paket("linke", probe="uv_frei"))[0][-1]-
                         rechnen(f, paket("linke"))[0][-1], 12*17500)
        m = paket("linke", probe="vorschuss")
        self.assertEqual(mehrbetrag(f, m), 0)
        self.assertEqual(mehrbetrag(Fall((Person(), Person()), volljaehrig=1), m), 0)
        self.assertAlmostEqual(mehrbetrag(Fall((Person(),), volljaehrig=1), m),
                               .38*12*(round(64900*350/255)-17500)/100)

    def test_afd_tarif_und_familie(self):
        m = paket("afd")
        s = paket("afd", ("satz",))
        self.assertEqual(s.steuer(1500000), 0)
        self.assertEqual(m.steuer(11500000)-s.steuer(11500000), 100000)
        self.assertEqual(s.kinderwerte(2, 1), m.kinderwerte(2, 1))
        f = Fall((Person(lohn=19000000), Person()), (7,), True)
        def est(m):
            return -veranlagen(f, m)[0]["est"]
        frei = paket("afd", ("kinderfrei",))
        self.assertGreater(est(m), est(frei))
        self.assertEqual(est(frei)-est(paket("afd", probe="zusatz")), 25500*12)
        self.assertEqual(paket("afd", probe="bestand").kinderwerte(1, 1), (25500, 960000, 153000))

    def test_afd_parallel_und_zuverdienst(self):
        f = Fall((Person(rente=1200000),))
        self.assertEqual(rechnen(f, paket("afd"))[1][1], 0)
        for m in (paket("afd", ("parallel",)), paket("afd", probe="vorher")):
            self.assertTrue(all(rechnen(f, m)[1][1:3]))
        self.assertFalse(paket("afd", probe="vorher").parallel(Fall((Person(rente=4500000),))))
        rent = paket("afd", probe="zuverdienst")
        self.assertEqual(rent.rentenabzug(f.erw[0], 900000, 0), 0)
        self.assertEqual(rent.rentenabzug(f.erw[0], 900000, 400000), 400000)

    def test_bsw_kinder(self):
        for w, kg, frei in (((), 25500, 0), (("pruefung",), 25500, 960000),
                            (("kindergeld",), 37900, 0), (tuple(REGELN["bsw"]), 37900, 960000)):
            self.assertEqual(paket("bsw", w).kinderwerte(2, 2), (2*kg, 2*frei, 24*kg))
        self.assertEqual(paket("bsw", probe="ohne_soli").kinderwerte(2, 1), (36000, 0, 432000))
        f = Fall((Person(),), (5,), vorschuss=True)
        for k in ("unterhalt", "fest_pruefung"):
            self.assertEqual(rechnen(f, paket("bsw", probe=k))[0][-1], 12*(48200-37900))

    def test_bsw_rente_freibetrag_nur_einmal(self):
        m, beitrag = paket("bsw"), paket("bsw", probe="beitrag")
        for lohn in (0, 180000, 667200, 980000):
            a = Person(rente=2400000, lohn=lohn)
            alt, neu = m.beitraege(a, 0), beitrag.beitraege(a, 0)
            self.assertAlmostEqual(alt[0]-neu[0], max(0, 667200-lohn)*.109, delta=1)
            self.assertEqual(alt[2:], neu[2:])
        grenze = paket("bsw", probe="grenze")
        self.assertEqual(grenze.rentenabzug(Person(rente=2400000), 1789800, 0), 1789800)
        self.assertEqual(grenze.rentenabzug(Person(rente=2400001), 1789800, 0), 0)
        self.assertEqual(grenze.rentenabzug(Person(rente=2400000, kapital=1), 1789800, 0), 0)
        self.assertGreater(paket("bsw", probe="grund").steuer(1820400), m.steuer(1820400))
        self.assertLess(paket("bsw", probe="spitze").steuer(9500000), m.steuer(9500000))

    def test_alle_ausgangswerte_und_abstaende(self):
        alt = {(r["partei"], r["gruppe"]): r
               for r in lesen("simulation/steuer/ueberleitung/ergebnisse/vergleich.csv")}
        neu = tabelle("varianten")
        self.assertEqual(len(neu), 32*len(ALLE))
        self.assertEqual(len({(r["partei"], r["gruppe"], r["variante"]) for r in neu}), len(neu))
        for r in neu:
            a = alt[r["partei"], r["gruppe"]]
            self.assertEqual(r["basis"], a["saldo"])
            self.assertEqual((r["gewicht"], r["netto_vor"], r["ifo"]),
                             (a["gewicht"], a["netto"], a["ifo"]))
            if r["art"] == "nachbau":
                self.assertEqual(r["saldo"], a["nachbau"])
            v, n = float(r["abstand_vor"]), float(r["abstand"])
            self.assertAlmostEqual(n, float(r["saldo"])-float(r["ifo"]), places=5)
            self.assertAlmostEqual(float(r["verschiebung"]), n-v, places=5)
            self.assertAlmostEqual(float(r["naeher"]), abs(v)-abs(n), places=5)
            self.assertAlmostEqual(fsum(float(r["delta_"+k]) for k in FELDER), n-v, places=5)

    def test_interaktionen(self):
        self.assertEqual(zuordnung(("a", "b"), {"basis": 20, "a": 25, "b": 29, "a+b": 30}.get),
                         {"a": 3, "b": 7})
        regeln = tabelle("beitraege")
        self.assertEqual(len(regeln), 7*len(ALLE))
        for r in tabelle("bilanz"):
            b = [v for v in regeln if (v["partei"], v["gruppe"]) == (r["partei"], r["gruppe"])]
            self.assertEqual({v["regel"] for v in b}, set(REGELN[r["partei"]]))
            self.assertAlmostEqual(fsum(float(v["mittel"]) for v in b), float(r["gemeinsam"]), places=5)
            self.assertAlmostEqual(fsum(float(v["allein"]) for v in b)+float(r["wechselwirkung"]),
                                   float(r["gemeinsam"]), places=5)
            if r["partei"] == "bsw" and r["gruppe"] == "D10":
                self.assertLess(float(r["wechselwirkung"]), -300)
