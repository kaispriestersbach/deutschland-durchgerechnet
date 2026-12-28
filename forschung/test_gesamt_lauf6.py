"""Abgrenzung und Summenkontrollen der Gesamtbilanz auf dem sechsten Steuerlauf."""
import json
import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import product
from math import fsum
from types import SimpleNamespace

from forschung.simulation.finanzierung.pruefen import lesen
from forschung.simulation.finanzierung.rechnung import GRUPPEN
from forschung.simulation.gesamt.lauf6.ansicht import NUR_DATEI, TABELLEN, export
from forschung.simulation.gesamt.lauf6.auswertung import gruppe, stabil
from forschung.simulation.gesamt.lauf6.faelle import GKV, SPV, ZUSATZ, eigentum, schnitt
from forschung.simulation.gesamt.lauf6.pruefen import ORT
from forschung.simulation.gesamt.lauf6.proben import (ACHSEN, BERICHT, KST_BASIS, RENTEN, ZAHLBETRAG,
                                                       Fraktionstarif, annahmen, kombinationen)
from forschung.simulation.gesamt.lauf6.rechnung import (VOLL, WEGE, finanzieren, kassen,
                                                        ohne_einkommen, umlage)
from forschung.simulation.ausgaben.modell import posten
from forschung.simulation.finanzierung.rechnung import STANDARD
from forschung.simulation.modell import JAHRE, betrieb
from forschung.simulation.steuer.bandbreiten.linke import Linke
from forschung.simulation.steuer.regeln import PROGRAMM, Paket, sozial
from forschung.simulation.steuer.versicherung.beitraege import PaketSV, Regel
from forschung.simulation.steuer.versicherung.bestand import Mitglied
from forschung.simulation.steuer.spitze.modell import RASTER
from forschung.simulation.steuer.vergleich import DEZILE, PARTEIEN, TYPEN

ALLE = (*GRUPPEN, *ZUSATZ)


def tabelle(name):
    return lesen(ORT/"ergebnisse"/(name+".csv"))


def zahlen(r):
    return {k: (v if k in ("partei", "weg", "gruppe", "merkmal") or
                (k == "probe" and "merkmal" not in r) else float(v))
            for k, v in r.items()}


def prozent(x):
    return format(x, ".1f").replace(".", ",")


def index(name, *felder):
    z = tabelle(name)
    werte = {tuple(r[k] for k in felder): r for r in map(zahlen, z)}
    if len(werte) != len(z):
        raise ValueError(name)
    return werte


class Mechanik(unittest.TestCase):
    def test_intervall_und_gewicht(self):
        z = SimpleNamespace(unten=.2, oben=.8, w=6., konto=(1000,))
        paare = dict(a=[(0., .4, (2000,), 0), (.4, 1., (500,), 0)],
                     b=[(0., .6, (1200,), 0), (.6, 1., (980,), 0)])
        r = list(schnitt(z, paare))
        self.assertEqual(len(r), 3)
        for w, _ in r:
            self.assertAlmostEqual(w, 2.)
        self.assertEqual([x["a"] for _, x in r], [10., -5., -5.])
        self.assertEqual([x["b"] for _, x in r], [2., 2., -.2])

    def test_aufteilung_vor_abgabe(self):
        anteile = [eigentum(i) for i in range(len(RASTER))]
        self.assertTrue(any(len(t) == 3 for t in anteile))
        for teil in anteile:
            self.assertAlmostEqual(fsum(w for w, _ in teil), 1.)
            self.assertEqual(teil[0][1], {})
            self.assertTrue(all(w > 0 and all(v <= 0 for v in x.values()) for w, x in teil))

    def test_kappung_schutz_und_ausfall(self):
        hh = [dict(w=1., netto=1000., frei=900.), dict(w=2., netto=2000., frei=1000.)]
        last, satz, ausfall = umlage(hh, [-90., 0.], [100., 1000.], 1.01, "schutz")
        self.assertAlmostEqual(satz, .5)
        self.assertAlmostEqual(last[0], 10.)
        self.assertAlmostEqual(last[1], 500.)
        self.assertAlmostEqual(ausfall, 0.)
        last, satz, ausfall = umlage(hh, [-990., 0.], [1., 1.], 1.5, "kopf")
        self.assertEqual(last, [10., 500.])
        self.assertAlmostEqual(ausfall, .49)
        with self.assertRaises(ValueError):
            umlage(hh, [0., 0.], [0., 0.], 1., "est")
        with self.assertRaises(ValueError):
            umlage(hh, [0., 0.], [1., 1.], 6., "netto")

    def test_ueberschuss_und_reserve(self):
        e = dict(staat={"steuer": 4.}, firma=-4., ausland=0., sonstige=0., geld=[0.], budget=[0.])
        k = dict(privat=0., kosten=0., rv_zugang=2.)
        frei = kassen(e, k, binden=True)
        self.assertEqual(frei["direkt"], 2.)
        hh = [dict(w=1., netto=100.)]
        _, betrag, r = finanzieren(hh, e, frei, "netto", 1., dict(netto=[100.]))
        self.assertEqual(betrag, [0.])
        self.assertAlmostEqual(r["schuld"], -.99)

    def test_vorzeichen_sind_keine_gruppenmittel(self):
        w = [1., 1., 3., 1.]
        vor = [1., 1., 1., 21.]
        ix = list(range(4))
        wege = dict(netto=[1., -1., -1., 21.], schutz=[-1., 1., -1., 21.], est=[0., 0., -1., 21.])
        feld = {(k, "Gesamt"): gruppe(w, ix, vor, x) for k, x in wege.items()}
        s, = stabil(w, {"Gesamt": ix}, wege, feld)
        self.assertAlmostEqual(s["immer_minus"], 50.)
        self.assertAlmostEqual(s["beide_zeichen"], 100/3)
        self.assertEqual(s["wechsel"], 0)
        self.assertEqual(feld["netto", "Gesamt"]["median"], -1.)
        self.assertAlmostEqual(feld["netto", "Gesamt"]["kippt"], 200/3)


class Annahmen(unittest.TestCase):
    """Schalter der zusätzlichen Gegenproben. Ohne Schalter gilt die Hauptrechnung."""
    def test_ausgangswerte(self):
        self.assertEqual(annahmen(()), (STANDARD, ""))
        self.assertEqual(STANDARD.kst_basis, 39.164161/.15)
        self.assertEqual((STANDARD.renten, STANDARD.zahlbetrag), (19.087911, 1195.))
        m, stellen = annahmen(("kst", "rente", "stellen_voll"))
        self.assertEqual((m.kst_basis, m.renten, m.zahlbetrag, stellen),
                         (KST_BASIS, RENTEN, ZAHLBETRAG, "stellen_voll"))
        # Ein Punkt Körperschaftsteuer entspricht dem Finanztableau.
        self.assertAlmostEqual(betrieb("einbehalten", 2029, m)-betrieb("einbehalten", 2029, STANDARD),
                               .03*.5*(KST_BASIS-STANDARD.kst_basis))
        self.assertAlmostEqual(.01*m.kst_basis, 4.295)
        self.assertEqual(betrieb("praemie", 2026, m), betrieb("praemie", 2026, STANDARD))

    def test_kombinationen(self):
        for p, n in dict(bsw=2, union=12, fdp=4, gruene=2, linke=24, spd=2).items():
            alle = list(kombinationen(p))
            self.assertEqual((len(alle), len(set(alle)), alle[0]), (n, n, ()))
        self.assertNotIn("afd", ACHSEN)

    def test_beitragssatz(self):
        a = Mitglied(lohn=4800000)
        basis = PaketSV(Paket()).konto(a, 1)
        for p in ("union", "fdp"):
            m = Paket(p, PROGRAMM)
            self.assertEqual(PaketSV(m, Regel(ziel=False)).konto(a, 1), basis)
            neu = PaketSV(m).konto(a, 1)
            self.assertAlmostEqual((neu.eigen+neu.arbeit)/(basis.eigen+basis.arbeit), 40/41.9, places=5)
            privat = Mitglied(lohn=9000000, kv="privat")
            self.assertEqual(PaketSV(m, Regel(ziel=False)).konto(privat, 1), PaketSV(Paket()).konto(privat, 1))
        # Die übrigen Regeln bleiben. Die FDP streicht weiter die Mindestbasis für Selbständige.
        klein = Mitglied(gewinn=600000, kv="frei", rv="ohne")
        self.assertLess(PaketSV(Paket("fdp", PROGRAMM), Regel(ziel=False)).konto(klein, 1).eigen,
                        PaketSV(Paket()).konto(klein, 1).eigen)
        self.assertEqual(sozial(a, 1, "bsw", "", ziel=False), sozial(a, 1, "bsw", ""))

    def test_fraktionstarif(self):
        f, h = Fraktionstarif().steuer, Linke().steuer
        self.assertEqual(f(1680000), 0)
        self.assertEqual(f(8500000), 100*int(68200*(.23+.53)/2))
        for x in (30000000, 200000000):
            self.assertEqual(f(x+100000)-f(x), h(x+100000)-h(x))

    def test_neue_stellen(self):
        for p, namen in (("linke", {"pflege", "lehre"}), ("union", {"sold"})):
            vor = posten(p, 2029)
            for voll in (False, True):
                nach = list(ohne_einkommen(vor, not voll))
                self.assertFalse([z for z in nach if z["art"] == "lohn"])
                for a, b in zip(vor, nach):
                    soll = a["brutto"] if voll and a["posten"] in namen else a["mehr"]
                    self.assertEqual(b["mehr"], soll)
                    self.assertEqual(a["art"] == "lohn", a["posten"] in namen)


class Ergebnisse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = index("bausteine", "partei", "jahr")
        cls.j = index("jahre", "partei", "jahr", "weg")
        cls.g = index("gruppen", "partei", "jahr", "weg", "gruppe")
        cls.v = index("vierjahre", "partei", "weg", "gruppe")

    def gleich(self, x, y, delta=.00001):
        self.assertAlmostEqual(x, y, delta=delta)

    def test_lokaler_export(self):
        with TemporaryDirectory() as name:
            ziel = Path(name)
            html = export(ziel).read_text(encoding="utf-8")
            self.assertNotIn("/*DATEN*/", html)
            self.assertNotIn(str(ORT), html)
            daten, _ = json.JSONDecoder().raw_decode(html.split("const roh=", 1)[1])
            self.assertEqual(daten["parteien"], PARTEIEN)
            for t in TABELLEN:
                datei = t+".csv"
                self.assertEqual((ziel/datei).read_bytes(), (ORT/"ergebnisse"/datei).read_bytes())
                if t in NUR_DATEI:
                    continue
                kopf, *werte = daten[t]
                original = tabelle(t)
                self.assertEqual(kopf, list(original[0]))
                self.assertEqual([dict(zip(kopf, zeile)) for zeile in werte],
                                 list(map(zahlen, original)))
            for link in re.findall(r'href="([^"]+)"', html):
                self.assertTrue(link.startswith("data:") or (ziel/link).is_file(), link)
            for f in ("Ergebnisse.md", "Methode.md"):
                for link in re.findall(r"\]\(([^)]+)\)", (ziel/f).read_text(encoding="utf-8")):
                    self.assertTrue(link.startswith("https://") or
                                    ("/" not in link and (ziel/link).is_file()), link)

    def test_besetzung(self):
        self.assertEqual(set(self.b), set(product(PARTEIEN, JAHRE)))
        self.assertEqual(set(self.j), set(product(PARTEIEN, JAHRE, WEGE)))
        self.assertEqual(set(self.g), set(product(PARTEIEN, JAHRE, WEGE, ALLE)))
        self.assertEqual(set(self.v), set(product(PARTEIEN, WEGE, ALLE)))
        self.assertEqual(len({r["teilfaelle"] for r in self.b.values()}), 1)

    def test_lauf6_und_private_traeger(self):
        direkt = {z["partei"]: z for z in lesen(ORT.parents[1]/"steuer/versicherung/ergebnisse/vergleich.csv")
                  if z["gruppe"] == "Gesamt"}
        for (p, j), r in self.b.items():
            for ziel, quelle in (("gegenkonto", "gegenkonto"), ("ag", "ag"),
                                 ("pkv_eigen", "privat_eigen"), ("pkv_ag", "privat_ag")):
                self.gleich(r[ziel], float(direkt[p][quelle])*49.108221/1000)
            self.gleich(r["privat"], r["pkv_eigen"]+r["pkv_ag"]+r["werk"])
            self.gleich(r["rv_zugang"], r["rv_eigen"]+r["werk"])
            self.gleich(r["steuer"], r["gegenkonto"]+r["privat"])
            self.gleich(r["kosten"], r["wechsel_mio"]*(GKV+SPV)/1000)
            if p in ("linke", "bsw"):
                self.gleich(r["wechsel_mio"], 3.664*.37+42.061*.08)
                self.gleich(r["pkv_eigen"]+r["pkv_ag"], r["wechsel_mio"]*(536+105.72)*12/1000)
                self.assertGreater(r["werk"], 0.)
            else:
                self.assertEqual(r["privat"], 0.)
                self.assertEqual(r["kosten"], 0.)

    def test_bausteine_ohne_doppelte_deckung(self):
        alt = {(z["partei"], int(z["jahr"])): zahlen(z) for z in
               lesen(ORT.parent/"ergebnisse/bausteine.csv")}
        for k, r in self.b.items():
            self.gleich(r["grund"], sum(r[f] for f in ("steuer", "lohn", "essen", "klima",
                                                         "betrieb", "rente", "vermoegen")))
            self.gleich(r["direkt"], r["grund"]+r["deckung"]-r["mehr"]-r["kosten"])
            self.gleich(r["erspart"], sum(r[f] for f in ("kita", "schule", "ticket", "netz")))
            for f in ("mehr", "lohn", "klima", "betrieb", "rente", "essen"):
                self.gleich(r[f], alt[k][f])
            if k[0] == "gruene":
                self.assertGreater(r["deckung"], 0.)
                self.assertNotEqual(r["deckung"], alt[k]["deckung"])
            else:
                self.gleich(r["deckung"], alt[k]["deckung"])

    def test_sektoren_zins_und_rest(self):
        for (p, j, weg), r in self.j.items():
            b = self.b[p, j]
            vor = self.j[p, j-1, weg]["schuld"] if j > 2026 else 0.
            self.gleich(r["direkt"], b["direkt"])
            self.gleich(r["versicherung"], b["kosten"]-b["privat"])
            self.gleich(r["zins"], .01*vor)
            self.gleich(r["schuld"], vor-r["saldo"])
            self.gleich(r["saldo"], r["direkt"]-r["zins"]+r["umlage"])
            self.gleich(0., sum(r[k] for k in ("haushalte", "betriebe", "ausland", "sonstige",
                                                "versicherung", "saldo", "zins", "reserve")))
            self.gleich(r["nach"]*49.108221/1000, r["haushalte"])
            faktor = {"kredit": 0., "mix": .5}.get(weg, 1.)
            self.gleich(r["umlage"]+r["ausfall"], faktor*r["luecke"])
            if weg in VOLL:
                self.gleich(r["ausfall"], 0.)
                self.gleich(r["saldo"], max(0., r["direkt"]-r["zins"]))
            if weg == "kredit":
                self.gleich(r["vor"], r["nach"])
            for f in ("vor", "nach", "median", "gewinn", "verlust", "gleich", "kippt"):
                self.gleich(r[f], self.g[p, j, weg, "Gesamt"][f])

    def test_familien_und_kumulierte_budgets(self):
        for t in (self.g, self.v):
            for r in t.values():
                self.gleich(r["vor"]-r["last"], r["nach"])
                self.gleich(r["gewinn"]+r["verlust"]+r["gleich"], 100.)
                self.gleich(r["gewinn_mrd"]+r["verlust_mrd"], r["nach"]*r["mio"]/1000)
                self.assertTrue(0 <= r["kippt"] <= r["verlust"])
                self.assertGreaterEqual(r["last"], 0.)
        for (p, weg, g), r in self.v.items():
            for f in ("vor", "last", "nach"):
                self.gleich(r[f], fsum(self.g[p, j, weg, g][f] for j in JAHRE))
        for k in self.j:
            for gruppen in (DEZILE, TYPEN, ("Transferbezug", "Ohne Transferbezug")):
                for f in ("vor", "nach", "gewinn", "verlust", "kippt"):
                    wert = fsum(self.g[k+(g,)]["mio"]*self.g[k+(g,)][f] for g in gruppen)/49.108221
                    self.gleich(wert, self.j[k][f])

    def test_schnittmengen(self):
        z = index("stabil", "partei", "jahr", "gruppe")
        self.assertEqual(set(z), set(product(PARTEIEN, JAHRE, ALLE)))
        for (p, j, g), r in z.items():
            sub = [self.g[p, j, w, g] for w in VOLL]
            self.gleich(r["minimum"], min(x["nach"] for x in sub))
            self.gleich(r["maximum"], max(x["nach"] for x in sub))
            self.gleich(100., sum(r[k] for k in ("immer_plus", "immer_minus", "beide_zeichen", "mit_null")))
            self.assertLessEqual(r["immer_plus"], min(x["gewinn"] for x in sub))
            self.assertLessEqual(r["immer_minus"], min(x["verlust"] for x in sub))
            if g == "Gesamt":
                self.gleich(r["minimum"], r["maximum"])

    def test_gewicht_und_versicherungsproben(self):
        gew = list(map(zahlen, tabelle("gewichte")))
        self.assertEqual(len(gew), 52)
        self.assertTrue(any(abs(z["haupt"]-z["ziel"]) > .01 for z in gew))
        for z in gew:
            self.gleich(z["probe"], z["ziel"])
        z = index("proben", "partei", "probe", "weg", "gruppe")
        self.assertEqual(len(z), (7+4+4)*3*len(ALLE))
        for (p, name, weg, g), r in z.items():
            self.assertIn(weg, VOLL)
            b = self.b[p, 2026]
            if name != "gewichte":
                delta = {"kosten70": -.3*b["kosten"], "kosten130": .3*b["kosten"],
                         "vorsorge": b["rv_zugang"]}[name]
                self.gleich(r["luecke"], max(0., -b["direkt"]+delta))
                if g == "Gesamt":
                    ursprung = self.j[p, 2026, weg]
                    self.gleich((ursprung["nach"]-r["nach"])*49.108221/1000,
                                r["luecke"]-ursprung["luecke"])

    def test_annahmen_und_kombinationen(self):
        z = index("annahmen", "partei", "jahr", "probe", "weg", "gruppe")
        paare = [(p, "+".join(k)) for p in ACHSEN for k in kombinationen(p) if k]
        self.assertEqual(set(z), {(p, float(j), k, w, g) for p, k in paare for j in BERICHT for w in VOLL
                                  for g in (ALLE if j == BERICHT[0] else ("Gesamt",))})
        def direkt(r):
            return r["saldo"]-r["luecke"]
        for p, name in paare:
            erstes = self.j[p, BERICHT[0], "netto"]
            for weg in VOLL:
                r = z[p, BERICHT[0], name, weg, "Gesamt"]
                # Alle Änderungen treffen getrennte Konten. Die Lücke ist vor Zinsen additiv.
                summe = fsum(direkt(z[p, BERICHT[0], k, weg, "Gesamt"])-erstes["direkt"]
                             for k in name.split("+"))
                self.gleich(direkt(r), erstes["direkt"]+summe)
                self.assertTrue(r["luecke"] == 0. or r["saldo"] == 0.)
        def delta(p, k, j=BERICHT[0]):
            r = z[p, j, k, "netto", "Gesamt"]
            return direkt(r)-self.j[p, j, "netto"]["direkt"], r["nach"]-self.j[p, j, "netto"]["nach"]
        mehr = KST_BASIS-STANDARD.kst_basis
        self.gleich(delta("linke", "kst")[0], .1*mehr)
        self.gleich(delta("fdp", "kst")[0], -.051*mehr)
        self.gleich(delta("union", "kst")[0], -.05*.5*.25*mehr)
        self.gleich(delta("bsw", "rente")[0], -120*12*.8*(RENTEN-STANDARD.renten)/1000)
        self.gleich(delta("linke", "rente")[0],
                    -(53/48-1)*12*.8*(RENTEN*ZAHLBETRAG-STANDARD.renten*1195)/1000)
        for j in BERICHT:
            for p in ("linke", "union"):
                lohn = [x for x in posten(p, j) if x["art"] == "lohn"]
                a, b = delta(p, "stellen", j)
                self.gleich(a, 0.)
                self.gleich(b*49.108221/1000, -fsum(x["mehr"] for x in lohn))
                self.gleich(delta(p, "stellen_voll", j)[0], -fsum(x["rueckfluss"] for x in lohn))
        # Steuern und Renten verschieben nur, wer zahlt. Das Mittel nach voller Umlage bleibt.
        for p, k in (("linke", "tarif"), ("linke", "rente"), ("bsw", "rente"),
                     ("spd", "ziel_tarif"), ("gruene", "ziel_kapital")):
            self.gleich(delta(p, k)[1], 0.)
        self.gleich(-delta("gruene", "ziel_kapital")[0], self.b["gruene", 2026]["deckung"])

    def test_text_folgt_tabelle(self):
        """Die Übersicht der Gegenproben im Bericht stammt aus der versionierten Tabelle."""
        z = index("annahmen", "partei", "jahr", "probe", "weg", "gruppe")
        text = (ORT/"README.md").read_text(encoding="utf-8")
        teil = text.split("<!-- annahmen -->")[1]
        zeilen = [[x.strip().replace("**", "") for x in r.strip("|").split("|")]
                  for r in teil.splitlines() if r.startswith("| `")]
        self.assertGreater(len(zeilen), 15)
        namen = {v: k for k, v in PARTEIEN.items()}
        for probe, partei, jahr, luecke, nach, *anteile in zeilen:
            r = [z[namen[partei], float(jahr), probe.strip("`"), w, "Gesamt"] for w in VOLL]
            bedarf = r[0]["luecke"]-r[0]["saldo"]
            self.assertEqual(luecke, prozent(bedarf).replace("-", "−"), probe)
            self.assertEqual(nach, format(r[0]["nach"], "+.0f").replace("-", "−"), probe)
            self.assertEqual(anteile, [prozent(x["gewinn"]) for x in r], probe)
