"""Überleitung der Steuerspitze, festgehaltene Teilgewichte und Messunterschiede."""
from collections import defaultdict
from math import fsum
import unittest

from forschung.simulation.steuer.bestand import FAMILIEN, MENSCHEN, lesen
from forschung.simulation.steuer.bezug.gewichte import kalibrieren
from forschung.simulation.steuer.bezug.kontrolle import vorgaben
from forschung.simulation.steuer.spitze.modell import MASSE, RASTER, antragsmodell, gemeinsam
from forschung.simulation.steuer.spitze.steuerfall import STEUER, basis, klasse
from forschung.simulation.steuer.ueberleitung.abgleich import (ANKER, SILC, modell, pruefe_haushalte,
                                                                verteilung)
from forschung.simulation.steuer.ueberleitung.haushalt import (EINMAL, GROESSEN, einmalig,
                                                               verbindungen)
from forschung.simulation.steuer.ueberleitung.sicht import beobachtet, gewichte, steuerkonto
from forschung.simulation.steuer.ueberleitung.steuer import (DATEN, GEWINN, INDEX, NETTO, bestand,
                                                            faktoren, kinderanteile, steuerklassen)
from forschung.simulation.steuer.ueberleitung.vergleich import PROBEN
from forschung.simulation.steuer.vergleich import ALLE, PARTEIEN, referenzzeilen


def tabelle(name, ordner="ueberleitung"):
    return lesen("simulation/steuer/"+ordner+"/ergebnisse/"+name+".csv")


class Ueberleitung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d, cls.hh, cls.teile, cls.abzug = modell()

    def test_quelle_und_fortschreibung(self):
        self.assertEqual(set(DATEN), set(map(klasse, STEUER)))
        self.assertEqual(sum(r["ZVE"] for r in STEUER), 308494126508)
        for r in STEUER:
            faktor, lohn = faktoren(r)
            self.assertTrue(GEWINN < faktor < INDEX)
            self.assertAlmostEqual(lohn*faktor*r["Summe"]/1e9, r["Lohn"]*INDEX/1e9)
            gewichte = kinderanteile(r)
            self.assertAlmostEqual(fsum(gewichte), 1)
            self.assertGreater(min(gewichte), 0)

    def test_frueherer_lauf_wiederherstellbar(self):
        self.assertEqual(bestand(True, True), gemeinsam())

    def test_feste_steuerfaelle(self):
        self.assertEqual([h for h in bestand() if h.spitze], [h for h in self.d if h.spitze])
        zahlen = list(steuerklassen(self.d))
        self.assertAlmostEqual(fsum(r["faelle"] for r in zahlen), 783865)
        self.assertAlmostEqual(fsum(r["kapitalfaelle"] for r in zahlen), 229506)
        for h in self.d:
            if h.spitze:
                self.assertEqual(basis(h.fall), h.einkommen)

    def test_verkaeufe_nur_im_erhebungsbegriff(self):
        def betrag(abzug):
            return fsum(h.w*abzug.get(h.id, 0) for h in self.d)
        self.assertEqual(betrag(einmalig(self.d, 0)), 0.)
        self.assertAlmostEqual(betrag(einmalig(self.d, 2)), 2*betrag(self.abzug))
        self.assertAlmostEqual(betrag(self.abzug), EINMAL*fsum(h.w*h.einkommen/100 for h in self.d if h.spitze))
        self.assertGreater(betrag(einmalig(self.d, verkauf=1.)), betrag(self.abzug))
        with self.assertRaises(ValueError):
            einmalig(self.d, verkauf=1.01)

    def test_steuerkonto_je_klasse(self):
        for r in steuerkonto(self.d, self.abzug):
            self.assertAlmostEqual(r["zve"]+r["hinzurechnung"]+r["kapital"], r["brutto"])
            self.assertAlmostEqual(r["netto"]-r["rundfunk"]-r["einmalig"], r["laufend"])
            self.assertGreater(r["laufend"], 0)

    def test_bestand_und_vermoegensraster(self):
        ziele = list(vorgaben(self.d, antragsmodell()))
        self.assertEqual(len(ziele), 52)
        for z in ziele:
            self.assertAlmostEqual(z["wert"], z["ziel"], places=6)
        for j, t in enumerate(RASTER):
            self.assertAlmostEqual(fsum(h.w for h in self.d if h.rang == j), t.masse*MASSE)

    def test_grenzen_der_reserve(self):
        h = self.d[0]
        for w in (-1., h.w):
            with self.assertRaisesRegex(ValueError, "Gewichtsreserve"):
                kalibrieren([h], [[1]], [1], reserve={h.id: w})

    def test_haushalte_verlieren_weder_menschen_noch_einkommen(self):
        self.assertAlmostEqual(fsum(verbindungen()), fsum(FAMILIEN.values())-fsum(GROESSEN))
        zeilen = list(pruefe_haushalte(self.hh, self.d, self.teile))
        self.assertAlmostEqual(fsum(r["personen_mio"] for r in zeilen), MENSCHEN)
        self.assertAlmostEqual(fsum(r["verbunden_mio"] for r in zeilen), fsum(verbindungen()))
        self.assertTrue(all(z.w > 0 for z in self.hh))

    def test_jeder_bezugszustand_bleibt_erhalten(self):
        vorher = {(z.h.id, z.unten): z.w for z in referenzzeilen(self.d, antragsmodell())}
        nachher = gewichte(self.hh)
        self.assertEqual(vorher.keys(), nachher.keys())
        self.assertLess(max(abs(v-nachher[i]) for i, v in vorher.items()), 1e-9)
        oben = gewichte(self.hh, True)
        self.assertAlmostEqual(fsum(oben[z.id, z.unten]*z.personen for z in self.teile), MENSCHEN/10)

    def test_vorgaben_und_freie_kontrollen(self):
        self.assertEqual(ANKER, (90, 95, 98))
        for p in ANKER:
            menge = fsum(z.w*z.personen for z in self.hh if z.wert > SILC[p][0]*NETTO)
            self.assertAlmostEqual(menge/MENSCHEN, 1-p/100)
        reihe = list(verteilung(self.hh, "neu", ANKER))
        self.assertGreater(reihe[-1]["anteil_modell"], SILC[99][1])
        self.assertEqual(reihe[-1]["gebunden"], 0)
        self.assertTrue(all(a["grenze_modell"] < b["grenze_modell"] for a, b in zip(reihe, reihe[1:])))

    def test_erhebung_als_gegenprobe(self):
        hh, parameter = beobachtet(self.hh)
        self.assertTrue(0 < parameter["faktor_million"] < parameter["faktor_250000"])
        self.assertTrue(all(a == b for a, b in zip(hh, self.hh) if b.wert <= NETTO*SILC[98][0]))
        r = list(verteilung(hh, "erhebung", (*ANKER, 99)))[-1]
        self.assertAlmostEqual(r["anteil_modell"], 5.1)
        self.assertAlmostEqual(r["ueber_prozent"], 1.)
        # Sichtgewichte verändern den steuerlichen Betrag, die Originalfälle bleiben erhalten.
        w = gewichte(hh)
        vorher = fsum(h.w*h.einkommen for h in self.d if h.spitze)
        neu = fsum(w[z.h.id, z.unten]*z.h.einkommen for z in referenzzeilen(self.d, antragsmodell())
                   if z.h.spitze)
        self.assertLess(neu, vorher)
        self.assertAlmostEqual(fsum(h.w for h in self.d), MASSE)

    def test_alle_abstaende_und_zerlegung(self):
        alt = {(z["partei"], z["gruppe"]): z for z in tabelle("vergleich", "spitze")}
        neu = tabelle("aenderung")
        self.assertEqual(len(neu), 119)
        self.assertEqual({(r["partei"], r["gruppe"]) for r in neu}, {(p, g) for p in PARTEIEN for g in ALLE})
        for r in neu:
            a = alt[r["partei"], r["gruppe"]]
            self.assertEqual(r["ifo"], a["ifo"])
            self.assertAlmostEqual(float(r["vorher"]), float(a["saldo"]), places=5)
            self.assertAlmostEqual(float(r["abstand_neu"]), float(r["neu"])-float(r["ifo"]), places=5)
            self.assertAlmostEqual(float(r["naeher"]), abs(float(r["abstand_alt"]))-abs(float(r["abstand_neu"])), places=5)
            self.assertAlmostEqual(fsum(float(r[k]) for k in ("fortschreibung", "kinder", "anker")),
                                   float(r["aenderung"]), places=5)
            self.assertEqual(bool(r["haushaltsrang"]), r["gruppe"] == "D10")

    def test_sieben_programme_in_jeder_variante(self):
        varianten = defaultdict(set)
        for r in tabelle("varianten"):
            varianten[r["variante"]].add((r["partei"], r["gruppe"]))
        self.assertEqual(set(varianten), set(PROBEN))
        for gruppen in varianten.values():
            self.assertEqual(gruppen, {(p, g) for p in PARTEIEN for g in ALLE})

    def test_mittel_nimmt_absolutbetraege(self):
        for b in tabelle("bilanz")[:2]:
            sub = [r for r in tabelle("aenderung") if r["gruppe"] == b["gruppe"]]
            self.assertEqual(len(sub), 7)
            for k in ("vorher", "neu", "erhebung"):
                self.assertAlmostEqual(float(b[k]), fsum(abs(float(r[k])-float(r["ifo"])) for r in sub)/7, places=5)
