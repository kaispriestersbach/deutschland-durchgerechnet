"""Fünfter Steuerlauf. Beiträge, Programmvarianten und Endpunkte der Bandbreiten."""
from collections import defaultdict
from dataclasses import replace
from math import fsum
from types import SimpleNamespace
import unittest

from forschung.simulation.steuer.bandbreiten.linke import (EINELTERN, PAAR, Linke, aufteilung,
                                                            entlastung, zwischenpunkt)
from forschung.simulation.steuer.bandbreiten.modell import Kinderbetrag, hauptlauf, szenarien
from forschung.simulation.steuer.bandbreiten.pruefen import spanne
from forschung.simulation.steuer.bestand import lesen
from forschung.simulation.steuer.lesarten.modell import paket
from forschung.simulation.steuer.regeln import FELDER, PROGRAMM, Fall, Paket, Person, rechnen
from forschung.simulation.steuer.vergleich import ALLE, DEZILE, PARTEIEN, TYPEN


def tabelle(name, ordner="bandbreiten"):
    return lesen("simulation/steuer/"+ordner+"/ergebnisse/"+name+".csv")


class Steuerband(unittest.TestCase):
    def test_hauptlauf(self):
        m = hauptlauf()
        self.assertEqual(set(m), set(PARTEIEN))
        for p in ("union", "fdp", "gruene", "spd"):
            self.assertEqual(m[p], Paket(p, PROGRAMM))
        self.assertEqual(m["afd"].kinderwerte(2, 2), (51000, 2400000, 612000))
        self.assertEqual(m["bsw"].kinderwerte(2, 2), (72000, 0, 864000))
        self.assertEqual(m["linke"].steuer(8500000), Paket("linke", PROGRAMM).steuer(8500000))
        for v in (Linke(knick=0), Linke(knick=1947), Linke()):
            self.assertEqual(v.steuer(1680000), 0)
            self.assertEqual(v.steuer(9500000)-v.steuer(8500000), 530000)
            self.assertEqual(v.steuer(30000000)-v.steuer(25000000), 3000000)
            self.assertEqual(v.steuer(110000000)-v.steuer(100000000), 7500000)
            f = Fall((Person(),), (5,))
            self.assertEqual(rechnen(f, v), rechnen(f, Paket("linke", PROGRAMM)))

    def test_volle_kv_nur_einmal(self):
        alt, neu = Paket("linke", PROGRAMM), Linke()
        for a in (Person(lohn=6100000, kapital=1000000), Person(rente=2200000),
                  Person(kapital=1800000)):
            self.assertEqual(alt.beitraege(a, 1), neu.beitraege(a, 1))
        a = Person(gewinn=10000000, kapital=2000000)
        vorher = alt.beitraege(a, 1)
        for kv in (635, 650, 665):
            an, abz, ag, mini = Linke(kv=kv).beitraege(a, 1)
            self.assertEqual(an, 2028000)  # 13,3 % KV + 3,6 % PV
            self.assertEqual((an-vorher[0], abz-vorher[1], ag, mini), (72000, 72000, 0, 0))
        rv = Linke(kontrolle="rv_gewinn")
        self.assertEqual(rv.beitraege(a, 1)[0]-neu.beitraege(a, 1)[0], 1860000)
        self.assertEqual(rv.beitraege(Person(gewinn=25000000), 1)[0]-
                         neu.beitraege(Person(gewinn=25000000), 1)[0], 3593520)

    def test_aufteilung(self):
        daten = [SimpleNamespace(fall=Fall((Person(lohn=5000000, kapital=1000000),
                                           Person(gewinn=2000000, kapital=500000))), w=1.)]
        r = list(aufteilung(daten))[-1]
        self.assertEqual((r["lohn_rente_mrd"], r["kapital_mrd"], r["selbst_mrd"]), (50, 10, 25))
        self.assertEqual(r["kv_bp"], round(1330*50/110))
        for zeile in tabelle("kv"):
            self.assertEqual(int(zeile["kv_bp"])+int(zeile["gegenpart_bp"]), 1330)
            if zeile["aufteilung"] == "ausgleich":
                self.assertLessEqual(abs(float(zeile["differenz_mrd"])),
                                     (2*float(zeile["lohn_rente_mrd"])+float(zeile["kapital_mrd"]))/20000)

    def test_beispiele(self):
        k = zwischenpunkt()
        self.assertEqual(k, 1947)
        m = Linke(knick=k, kv=665)
        self.assertEqual(entlastung(PAAR, m)[0], 3438)
        self.assertAlmostEqual(entlastung(PAAR, m)[1], 1730.74)
        self.assertEqual(entlastung(EINELTERN, m)[0], 2404)
        self.assertEqual(len(tabelle("beispiele")), 27)
        for args in (dict(knick=1250), dict(kv=0), dict(kontrolle="fremd")):
            with self.assertRaises(ValueError):
                Linke(**args)

    def test_szenarien(self):
        daten = [SimpleNamespace(fall=PAAR, w=1.)]
        varianten, _ = szenarien(daten)
        for p, count in zip(PARTEIEN, (8, 5, 2, 2, 3, 11, 2)):
            self.assertEqual(len(varianten[p]), count)
        afd = {v.code: v.paket for v in varianten["afd"]}
        for k in ("pruefung", "bestand", "koepfe", "zusatz"):
            self.assertEqual(afd[k].kinderwerte(1, 2), afd[k+"_satz"].kinderwerte(1, 2))
            self.assertEqual(afd[k].steuer(11500000)-afd[k+"_satz"].steuer(11500000), 100000)
        self.assertEqual(afd["zusatz"].kinderwerte(2, 1)[2], 0)
        self.assertEqual(afd["pruefung"].kinderwerte(2, 1)[2], 306000)
        f = Fall((Person(lohn=2100000),), (4,), vorschuss=True)
        for kg, m in ((255, paket("bsw")), (360, paket("bsw", probe="ohne_soli")),
                      (379, paket("bsw", ("kindergeld",)))):
            self.assertEqual(rechnen(f, Kinderbetrag(monat=kg)), rechnen(f, m))
        self.assertEqual(rechnen(f, replace(Kinderbetrag(), fest=True))[0][-1], (48200-36000)*12)
        with self.assertRaises(ValueError):
            Kinderbetrag(monat=500)

    def test_keine_mischung_und_keine_probe_als_endpunkt(self):
        r = dict(partei="afd", gruppe="D10", saldo=-10., ifo=5)
        zeilen = [dict(art=art, szenario=code, bisher=-15., saldo=x)
                  for art, code, x in (("haupt", "a", -10.), ("band", "b", 20.), ("probe", "c", 30.))]
        wert = spanne(r, zeilen)
        self.assertEqual((wert["minimum"], wert["maximum"], wert["mit_proben_max"]), (-10., 20., 30.))
        self.assertEqual((wert["ifo_im_band"], wert["kleinster_betrag"]), (1, 15.))
        self.assertEqual((wert["abstand_min"], wert["abstand_max"], wert["naeher"]), (-15., 15., 5.))

    def test_alle_119_gruppen_und_referenzen(self):
        alt = {(r["partei"], r["gruppe"]): r for r in tabelle("vergleich", "ueberleitung")}
        neu = {(r["partei"], r["gruppe"]): r for r in tabelle("vergleich")}
        ifo = {(r["Partei"], r["Gruppe"]): r["statisch"] for r in lesen("simulation/gruppen.csv")}
        szen = defaultdict(list)
        for r in tabelle("szenarien"):
            key = r["partei"], r["gruppe"]
            self.assertEqual(r["gewicht"], alt[key]["gewicht"])
            self.assertEqual(r["netto"], alt[key]["netto"])
            self.assertEqual(r["ifo"], ifo[key])
            self.assertAlmostEqual(fsum(float(r["delta_"+k]) for k in FELDER), float(r["delta"]), places=5)
            self.assertAlmostEqual(float(r["saldo"])+float(r["staat"]), float(r["ag"]), places=5)
            if r["art"] != "probe":
                szen[key].append(r)
        self.assertEqual(len(tabelle("bandbreiten")), 119)
        self.assertEqual(len(tabelle("szenarien")), 561)
        self.assertEqual(len(alt), 119)
        for z in tabelle("bandbreiten"):
            key = z["partei"], z["gruppe"]
            self.assertEqual(z["bisher"], alt[key]["saldo"])
            self.assertEqual(z["haupt"], neu[key]["saldo"])
            self.assertEqual(z["ifo"], ifo[key])
            self.assertEqual(alt[key]["nachbau"], neu[key]["nachbau"])
            if z["partei"] not in ("linke", "afd", "bsw"):
                self.assertEqual(alt[key], neu[key])
            w = {r["szenario"]: float(r["saldo"]) for r in szen[key]}
            self.assertEqual(int(z["szenarien"]), len(w))
            self.assertEqual((min(w.values()), max(w.values())), (w[z["von"]], w[z["bis"]]))
            for k, ab in (("minimum", "abstand_min"), ("maximum", "abstand_max"),
                          ("haupt", "abstand"), ("bisher", "abstand_alt")):
                self.assertAlmostEqual(float(z[k])-int(z["ifo"]), float(z[ab]), places=5)

    def test_beide_gruppierungen_reproduzieren_gesamt(self):
        gruppen = defaultdict(dict)
        for r in tabelle("szenarien"):
            gruppen[r["partei"], r["szenario"]][r["gruppe"]] = r
        for g in gruppen.values():
            self.assertEqual(set(g), set(ALLE))
            for auswahl in (DEZILE, TYPEN):
                for k in ("saldo", "bisher"):
                    x = fsum(float(g[i][k])*float(g[i]["gewicht"]) for i in auswahl)
                    self.assertAlmostEqual(x/float(g["Gesamt"]["gewicht"]), float(g["Gesamt"][k]), delta=.003)

    def test_neue_hauptwerte_und_folgerechnung(self):
        alt = {(r["partei"], r["gruppe"], r["variante"]): r for r in tabelle("varianten", "lesarten")}
        haupt = {}
        for r in tabelle("bandbreiten"):
            p, g = r["partei"], r["gruppe"]
            if p in ("afd", "bsw"):
                self.assertEqual(r["haupt"], alt[p, g, "kinderfrei" if p == "afd" else "ohne_soli"]["saldo"])
            if g == "Gesamt":
                haupt[p] = float(r["haupt"])
        for r in tabelle("folge"):
            self.assertAlmostEqual(float(r["steuer"]), haupt[r["partei"]], places=5)
        for r in tabelle("bilanz")[:2]:
            b = [v for v in tabelle("bandbreiten") if v["gruppe"] == r["gruppe"]]
            self.assertAlmostEqual(fsum(abs(float(v["abstand"])) for v in b)/7, float(r["mae_neu"]), places=5)
