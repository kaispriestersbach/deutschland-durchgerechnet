"""Sechster Lauf. Jahresbeträge in Cent, Ergebnistabellen in Euro."""
from collections import defaultdict
from dataclasses import replace
from math import fsum
from types import SimpleNamespace
import unittest

from forschung.simulation.steuer.bandbreiten.linke import Linke
from forschung.simulation.steuer.bestand import lesen
from forschung.simulation.steuer.regeln import FELDER, PROGRAMM, Fall, Paket, anteil, veranlagen
from forschung.simulation.steuer.vergleich import ALLE, DEZILE, PARTEIEN, Zeile
from forschung.simulation.steuer.versicherung.beitraege import (
    PFLEGE, PRIVAT, REGEL, RV_ABZUG, PaketSV, Regel, rente)
from forschung.simulation.steuer.versicherung.bestand import GRENZE, MINDEST, Mitglied
from forschung.simulation.steuer.versicherung.pruefen import alte_raenge, volle_raenge


def tabelle(name, ordner="versicherung"):
    return lesen("simulation/steuer/"+ordner+"/ergebnisse/"+name+".csv")


def konto(a, p="", regel=Regel(), k=1):
    m = Linke() if p == "linke" else Paket(p, PROGRAMM, kapital_sv_frei=100000 if p == "gruene" else -1)
    return PaketSV(m, regel).konto(a, k)


class Beitraege(unittest.TestCase):
    def test_lohn_ohne_neue_beitragsbasis(self):
        for a in (Mitglied(lohn=4800000, kapital=350000), Mitglied(lohn=690000),
                  Mitglied(rente=2200000, lohn=480000), Mitglied()):
            self.assertEqual(konto(a).werte(), Paket().beitraege(a, 1))
            self.assertEqual(konto(a).auf_kapital, 0)

    def test_mindestbasis_nur_einmal(self):
        a = Mitglied(gewinn=1000000, kapital=250000, kv="frei", rv="ohne")
        self.assertEqual(konto(a).eigen, anteil(MINDEST, 2010))
        self.assertEqual(konto(a).auf_kapital, 0)
        self.assertEqual(konto(replace(a, kapital=MINDEST-a.gewinn+5101)).kapitalbasis, 1)
        self.assertLess(konto(a, "fdp").eigen, konto(a).eigen)
        self.assertEqual(konto(a, "fdp").kapitalbasis, 244900)
        self.assertEqual(konto(Mitglied(kapital=750000, kv="frei")).eigen, anteil(MINDEST, 2010))

    def test_freiwillige_rente_und_gewinn(self):
        for a in (Mitglied(gewinn=3000000, rv="grv", kv="frei"),
                  Mitglied(rente=3000000, kv="frei")):
            for kapital, basis in ((5100, 0), (60000, 54900), (6000000, GRENZE-3000000)):
                b = replace(a, kapital=kapital)
                self.assertEqual(konto(b).kapitalbasis, basis)
                self.assertEqual(konto(b).eigen-konto(a).eigen, anteil(basis, 2010))
                self.assertEqual(konto(b, "gruene").auf_kapital, konto(b).auf_kapital)
        a = Mitglied(lohn=8800000, kapital=2000000, kv="frei")
        self.assertEqual(konto(a).kapitalbasis, 0)
        self.assertEqual(konto(a, "linke").kapitalbasis, a.kapital)

    def test_gruen_kapital(self):
        a = Mitglied(lohn=6000000, kapital=900000)
        self.assertEqual(konto(a, "gruene").kapitalbasis, 615000)
        self.assertEqual(konto(a, "gruene").auf_kapital, anteil(615000, 1035))
        self.assertEqual(konto(a, "gruene", Regel(kapital="voll")).auf_kapital, anteil(615000, 2070))
        self.assertEqual(konto(a, "gruene", Regel(kapital="ohne_neu")).kapitalbasis, 0)
        self.assertEqual(konto(replace(a, kapital=100000), "gruene").kapitalbasis, 0)

    def test_versicherung_ersetzt_bisherigen_beitrag(self):
        a = Mitglied(gewinn=6000000, kv="frei", rv="ohne", kapital=17000000)
        for rv, wert in (("regel", REGEL), ("werk", 1116000), ("grv", 1116000),
                         ("land", 374400), ("kunst", 558000), ("ohne", 0)):
            b = replace(a, rv=rv)
            self.assertEqual(rente(b, "", Regel()), wert)
            self.assertEqual(rente(b, "linke", Regel("bestand")), wert)
            self.assertEqual(rente(b, "linke", Regel()), 558000 if rv == "kunst" else 1116000)
            self.assertEqual(rente(b, "spd", Regel()), wert or 1116000)
        self.assertEqual(konto(a, "union").rv_selbst, 0)
        self.assertEqual(konto(a, "union", Regel("regel")).rv_selbst, REGEL)
        self.assertEqual(konto(a, "union", Regel("pflicht")).rv_selbst, 1116000)
        self.assertEqual(konto(a, "linke").auf_kapital, anteil(a.kapital, 1690))
        self.assertEqual(konto(a, "linke").rv_selbst, konto(replace(a, kapital=0), "linke").rv_selbst)

    def test_obergrenze_und_steuer(self):
        a = Mitglied(gewinn=25000000, kv="frei", rv="ohne")
        for p, deckel in (("linke", 19320000), ("bsw", 12558000), ("spd", 9660000)):
            self.assertEqual(konto(a, p).rv_selbst, anteil(deckel, 1860))
        x = konto(a, "linke")
        self.assertEqual(x.eigen-x.vorsorge, x.rv_selbst-RV_ABZUG)
        f = Fall((a,))
        steuer = [veranlagen(f, PaketSV(Linke(), r))[0]["est"] for r in (Regel(), Regel("bestand"))]
        self.assertGreater(steuer[0], steuer[1])

    def test_privater_wechsel(self):
        a = Mitglied(lohn=10000000, kapital=900000, kv="privat")
        x = konto(a)
        self.assertEqual(x.privat_eigen, (PRIVAT+PFLEGE)//2)
        self.assertEqual(x.privat_ag, x.privat_eigen)
        self.assertEqual(konto(a, "bsw", Regel(wechsel=False)).arbeit, x.privat_ag+1060000)
        self.assertEqual(konto(a, "bsw", Regel(wechsel=False)).eigen,
                         x.privat_eigen+anteil(10000000-667200, 1060))
        self.assertEqual(konto(a, "linke").privat_eigen, 0)
        self.assertEqual(konto(a, "linke").privat_ag, 0)
        self.assertEqual(konto(a, "linke").auf_kapital, anteil(a.kapital, 815))
        b = Mitglied(gewinn=8000000, kapital=900000, rv="ohne", kv="privat")
        self.assertEqual(konto(b).eigen, PRIVAT+PFLEGE)
        self.assertEqual(konto(b, "linke").eigen, anteil(b.brutto, 1690)+anteil(b.gewinn, 1860))

    def test_volles_gewicht_am_oberen_rand(self):
        roh = [Zeile(SimpleNamespace(id=str(i), fall=Fall((Mitglied(),))), w, 0., 1., (), 0,
                     10000+i) for i, w in enumerate([.03973]*98+[2.3517726334622995e-7])]
        teile = list(volle_raenge(roh))
        for z in roh:
            self.assertAlmostEqual(fsum(t.w for t in teile if t.h.id == z.h.id), z.w, places=14)
        self.assertEqual(teile[-1].dezil, "D10")

    def test_geteilte_raenge(self):
        a = Zeile(SimpleNamespace(id="h", w=2.), 1., 0., .5, (), 0, 10)
        alt = [replace(a, w=.4, dezil="D8"), replace(a, w=.6, dezil="D9"),
               replace(a, unten=.5, oben=1., dezil="D10")]
        z = replace(a, h=SimpleNamespace(id="h:2", w=.8), unten=.25, oben=1., w=.6)
        neu = list(alte_raenge([z], alt))
        self.assertEqual([x.dezil for x in neu], ["D8", "D9", "D10"])
        self.assertEqual([round(x.w, 6) for x in neu], [.08, .12, .4])


class Ergebnisse(unittest.TestCase):
    def test_ziele_vor_und_nach_beitraegen(self):
        kontrollen = tabelle("kalibrierung")
        self.assertEqual(len(kontrollen), 52)
        self.assertEqual(len(tabelle("versicherung")), 28)
        for r in kontrollen+tabelle("versicherung"):
            self.assertAlmostEqual(float(r["ziel"]), float(r["wert"]), places=5)
        for r in kontrollen:
            self.assertAlmostEqual(float(r["mit_versicherung"])-float(r["ziel"]),
                                   float(r["differenz"]), places=5)
        self.assertGreater(max(abs(float(r["differenz"])) for r in kontrollen), 0)

    def test_alle_auslegungen(self):
        alt = {(r["partei"], r["gruppe"]): r for r in tabelle("bandbreiten", "bandbreiten")}
        referenz = {(r["Partei"], r["Gruppe"]): int(r["statisch"])
                    for r in lesen("simulation/gruppen.csv")}
        gruppen = defaultdict(list)
        for r in tabelle("szenarien"):
            gruppen[r["partei"], r["gruppe"]].append(r)
        self.assertEqual(len(gruppen), len(PARTEIEN)*len(ALLE))
        self.assertEqual(len(tabelle("bandbreiten")), 119)
        self.assertEqual(len(tabelle("szenarien")), 98*17)
        self.assertEqual(sum(r["art"] != "probe" for r in tabelle("szenarien")), 71*17)
        for d in tabelle("bandbreiten"):
            key = d["partei"], d["gruppe"]
            self.assertEqual(int(d["ifo"]), referenz[key])
            self.assertEqual(d["bisher"], alt[key]["haupt"])
            s = [r for r in gruppen[key] if r["art"] != "probe"]
            self.assertEqual(len(s), len({r["szenario"] for r in s}))
            self.assertEqual([r["saldo"] for r in s if r["art"] == "haupt"], [d["haupt"]])
            self.assertEqual(sum(int(r["umfang"]) for r in s), int(alt[key]["szenarien"]))
            self.assertEqual({(r["gewicht"], r["netto"]) for r in s}, {(s[0]["gewicht"], s[0]["netto"])})
            for k, op in (("minimum", min), ("maximum", max)):
                self.assertEqual(float(d[k]), op(float(r["saldo"]) for r in s))
            for k, f in (("haupt", ""), ("minimum", "_min"), ("maximum", "_max"),
                         ("umfang", "_umfang"), ("bisher", "_alt")):
                self.assertAlmostEqual(float(d[k])-referenz[key], float(d["abstand"+f]), places=5)

    def test_zerlegung(self):
        for r in tabelle("wege"):
            self.assertAlmostEqual(float(r["haupt"])-float(r["bisher"]),
                                   sum(float(r[k]) for k in ("bestand", "rang", "pkv_wechsel",
                                                             "neue_kapitalregel", "rente_selbst")), places=5)
            if r["gruppe"] not in DEZILE:
                self.assertEqual(float(r["rang"]), 0)
        for r in tabelle("vergleich"):
            self.assertAlmostEqual(float(r["saldo"]), sum(float(r[k]) for k in FELDER), places=5)
            self.assertAlmostEqual(float(r["sv"]), sum(float(r[k]) for k in (
                "rv_selbst", "auf_kapital", "privat_eigen", "sv_rest")), places=5)
            self.assertAlmostEqual(float(r["rv_vor"])-float(r["rv_nach"]), float(r["rv_selbst"]), places=5)
            self.assertAlmostEqual(float(r["kapital_vor"])-float(r["kapital_nach"]),
                                   float(r["auf_kapital"]), places=5)

    def test_disjunkte_familien(self):
        alle = tabelle("familien")
        self.assertEqual(len(alle), 56)
        for r in tabelle("vergleich"):
            if r["gruppe"] in ("Gesamt", "D10"):
                sub = [v for v in alle if (v["partei"], v["gruppe"]) == (r["partei"], r["gruppe"])]
                self.assertEqual(len({(v["gewinn"], v["kapital"]) for v in sub}), 4)
                masse = fsum(float(v["gewicht_mio"]) for v in sub)
                self.assertAlmostEqual(masse, float(r["gewicht"]), places=5)
                for k in ("saldo", "sv", "auf_kapital", "rv_selbst", "steuer", "transfer"):
                    self.assertAlmostEqual(fsum(float(v["gewicht_mio"])*float(v[k]) for v in sub)/masse,
                                           float(r[k]), places=5)
