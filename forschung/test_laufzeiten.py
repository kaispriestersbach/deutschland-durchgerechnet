"""Zeitgrenzen, Bestandsfortführung und Verteilungsvergleich in #82."""
import unittest
from collections import defaultdict

from forschung.simulation.alter.ansprueche import (
    ENDE, MAXALTER, nachlauf_zugang, rechte, wert, zahlungen)
from forschung.simulation.alter.auslauf import befristet, zugang
from forschung.simulation.alter.basis import ORT, REGELN, Probe, lesen, wanderung
from forschung.simulation.alter.jahrgaenge import GEBURTEN, JAHRE, personen
from forschung.simulation.alter.kapitalpfad import jahr, raten, ERBALTER, PUNKTE
from forschung.simulation.alter.laufzeiten import DAUER, SPALTEN, START, stabil
from forschung.simulation.alter.steuerbruecke import BAENDER, P, PARTEIEN


class Laufzeiten(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.zeilen = {(z['partei'], int(z['geburt']), z['band']): z
                      for z in lesen('ergebnisse/laufzeiten')}
        cls.jahre = {(z['partei'], z['dauer'], int(z['jahr'])): z
                     for z in lesen('ergebnisse/laufzeitkonten')}

    def test_bis_zum_stichtag_und_kassen(self):
        self.assertEqual(len(self.jahre), len(REGELN)*len(JAHRE)*4)
        for (p, dauer, j), z in self.jahre.items():
            if dauer != 'dauerhaft' and j <= START+int(dauer):
                alt = self.jahre[p, 'dauerhaft', j]
                self.assertEqual({**z, 'dauer': 'dauerhaft'}, alt)
            self.assertAlmostEqual(float(z['haushalte'])-float(z['ag']), float(z['umlage']), places=5)
            if j >= 2100:
                self.assertEqual(float(z['schuld']), 0.)
            if j <= ENDE or j > 2100:
                self.assertEqual(float(z['dienst']), 0.)
            else:
                vorher = self.jahre[p, dauer, j-1]
                rest = float(vorher['schuld'])*1.01-float(z['dienst'])
                self.assertAlmostEqual(rest, float(z['schuld']), places=5)
            if dauer != 'dauerhaft' and j > START+int(dauer):
                self.assertEqual(float(z['ag']), 0.)
                if j > ENDE+MAXALTER:
                    self.assertEqual(float(z['primaer']), 0.)

    def test_erbfall_am_stichtag_und_danach(self):
        # Identisches laufendes Einkommen. Eine frühere Schuld muss weiter bedient werden.
        null = (0.,)*len(PUNKTE)
        for g in (2029-ERBALTER, 2030-ERBALTER):
            a = ERBALTER+1
            j = g+a
            masse = personen(j)[a]*P[0]
            zellen = [(a, 0, g, masse, 1., 50000., 0., (0.,)*5, 0., null, {2: (null, null)})]
            bestand = {(g, 0, betrag): (betrag, betrag) for betrag in (0, 50000, 600000)}
            neu, _ = jahr('linke', 'basis', j, 1., zellen, bestand,
                          defaultdict(lambda: defaultdict(float)), defaultdict(float), bis=2029)
            # Die gemeinsame Umlage durch Vergleich mit dem Zweig ohne Erbe herauskürzen.
            def abstand(b):
                v0, v1 = neu[g, 0, b]
                return v0-v1
            rate = raten('linke', 600000, a)[0] if j == 2030 else 0.
            self.assertAlmostEqual(abstand(600000)-abstand(0), rate)

    def test_rentenzugaenge(self):
        for p in PARTEIEN:
            for n in DAUER:
                bis = START+n
                soll = nachlauf_zugang(p, bis, Probe(), 1.)
                for j in range(bis+1, bis+55):
                    rv, lohn, basis = zugang(p, bis, j)
                    skala = (1.03/1.02)**max(0, j-ENDE)
                    self.assertAlmostEqual(sum(rv)*skala, soll[j]*wert(j, 'referenz', Probe()))
                    self.assertAlmostEqual(sum(lohn), .70*basis)

    def test_erworbene_rechte(self):
        for p in ('linke', 'spd'):
            bis = 2033
            _, _, bestand = rechte(p, Probe(), 1., bis)
            for d in befristet(p, bis):
                j = d['jahr']
                if j <= bis:
                    continue
                soll, minder = zahlungen(bestand, j, 'referenz', Probe())
                self.assertAlmostEqual(d['ersatz'], minder)
                for k in ('selbst', 'grenze', 'beamte'):
                    self.assertAlmostEqual(sum(d['rechte'][k]), soll['rente_'+k]-
                                           (minder if k == 'beamte' else 0.))
                self.assertEqual(d['m']['privat_direkt'], 0.)
                self.assertEqual(d['niveau']+d['heim']+d['ambulant'], 0.)

    def test_wanderung(self):
        durch = wanderung('afd')
        for n in DAUER:
            bis = START+n
            pfad = wanderung('afd', bis=bis)
            if bis == 2029:
                self.assertEqual(pfad, wanderung('afd', auslauf=True))
            self.assertEqual(pfad[bis], durch[bis])
            if bis < 2045:
                self.assertNotEqual(pfad[bis+1], durch[bis+1])
                self.assertNotEqual(pfad[bis+1], wanderung('referenz')[bis+1])

    def test_salden_und_stabilitaet(self):
        self.assertEqual(len(self.zeilen), len(REGELN)*len(GEBURTEN)*8)
        for z in lesen('ergebnisse/lebenskonten'):
            r = self.zeilen[z['partei'], int(z['geburt']), z['band']]
            self.assertAlmostEqual(float(r['dauerhaft']), float(z['saldo']), places=5)
        for (p, g, band), z in self.zeilen.items():
            salden = [float(z[k]) for k in SPALTEN]
            self.assertEqual(stabil(salden), z['richtung'])
            fein = [float(z['fein_'+k]) for k in SPALTEN]
            self.assertEqual(stabil(salden+fein), z['beide'])
            self.assertEqual(stabil(salden+fein, 1000), z['ab_1000'])
            if p == 'referenz':
                self.assertEqual(salden, [0.]*4)
            for n, k in zip(DAUER, SPALTEN):
                if g > START+n:
                    self.assertEqual(z[k], z['nach_'+k])
                if g+MAXALTER <= START+n:
                    self.assertEqual(float(z['nach_'+k]), 0.)
                    self.assertEqual(z[k], z['dauerhaft'])
            if band in BAENDER:
                continue
            for k in (*SPALTEN, *('fein_'+s for s in SPALTEN), *('nach_'+s for s in SPALTEN[:3])):
                x = [float(self.zeilen[p, g, b][k]) for b in BAENDER]
                ziel = sum(q*w for q, w in zip(P, x)) if band == 'Mittel' else x[-1]-x[0]
                self.assertAlmostEqual(float(z[k]), ziel, places=5)

    def test_tabellen_im_bericht(self):
        text = (ORT/'Laufzeiten.md').read_text(encoding='utf-8')
        for p, name in PARTEIEN.items():
            def pruefe(werte):
                zeile = ' | '.join(x if isinstance(x, str) else format(round(x), ',d').replace(',', '.')
                                   for x in werte)
                self.assertIn('| '+name+' | '+zeile+' |', text)
            def werte(band):
                return [float(self.zeilen[p, 1990, band][k]) for k in SPALTEN]
            def anzahl(von, bis, feld='richtung', gruppen=BAENDER, art=('plus', 'minus')):
                return sum(self.zeilen[p, g, b][feld] in art for g in range(von, bis+1) for b in gruppen)
            zeichen = {'plus': '+', 'minus': '−', 'wechsel': '±'}
            pruefe(werte(BAENDER[0])+werte(BAENDER[-1]))
            pruefe(werte('Mittel')+[zeichen[self.zeilen[p, 1990, b]['richtung']] for b in BAENDER])
            pruefe([anzahl(a, b) for a, b in ((1925, 1958), (1959, 2005), (2006, 2025),
                                              (2026, 2110), (1925, 2110))])
            pruefe([anzahl(1959, 2005, art=(k,)) for k in ('plus', 'minus', 'wechsel')]+
                   [anzahl(1959, 2005, k) for k in ('beide', 'ab_1000')]+
                   [anzahl(1959, 2005, 'beide', ('Oben minus unten',), (k,))
                    for k in ('plus', 'minus', 'wechsel')])

    def test_kernbefund(self):
        for feld in ('richtung', 'beide'):
            for band, wechsel in (('Mittel', 169), ('Oben minus unten', 20)):
                werte = [self.zeilen[p, g, band][feld] for p in PARTEIEN for g in range(1959, 2006)]
                self.assertEqual(werte.count('wechsel'), wechsel)
                self.assertNotIn('nullnah', werte)
        abstand = [self.zeilen[p, g, 'Oben minus unten'] for p in PARTEIEN for g in range(1959, 2006)]
        self.assertEqual(sum(r['ab_1000'] in ('plus', 'minus') for r in abstand), 300)
        gruppen = [r for (p, g, b), r in self.zeilen.items() if p in PARTEIEN and b in BAENDER]
        for k, n in [('richtung', 5406), ('beide', 5357), ('ab_1000', 2668)]:
            self.assertEqual(sum(r[k] in ('plus', 'minus') for r in gruppen), n)
