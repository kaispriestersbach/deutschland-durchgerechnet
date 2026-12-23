"""Verteilung von #82 auf die Vermögensränge aus #81."""
import csv
from collections import defaultdict
import unittest

from forschung.simulation.alter.basis import ORT, REGELN
from forschung.simulation.alter.jahrgaenge import GEBURTEN, privat, querschnitte
from forschung.simulation.alter.vermoegen import KONTEN, PROBEN, VARIANTEN, stroeme
from forschung.simulation.alter.vermoegensrang import BAENDER, P, aufteilen
from forschung.simulation.steuer.vergleich import PARTEIEN


def lesen(name):
    with (ORT/'ergebnisse'/(name+'.csv')).open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter=';'):
            yield {k: v if k in ('partei', 'band', 'variante', 'rentenbezug', 'stabil')
                   else float(v) for k, v in r.items()}


class Vermoegensbilanz(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = defaultdict(list)
        for z in lesen('vermoegensbilanz'):
            cls.daten[z['partei'], int(z['geburt'])].append(z)

    def test_bindungen_und_negative_bestaende(self):
        zellen = aufteilen({0: dict(mio=3., wert=-6.), 1: dict(mio=7., wert=70.)})
        for z, p, x in zip(zellen, P, (-2, 4, 10, 10, 10, 10)):
            self.assertAlmostEqual(z['mio'], 10*p)
            self.assertAlmostEqual(z['wert']/z['mio'], x)

    def test_rangprofile(self):
        profile = list(lesen('rangprofile'))
        self.assertEqual(len(profile), 2*len(P)*len(VARIANTEN))
        for v in VARIANTEN:
            for phase in ('ohne', 'mit'):
                r = [z for z in profile if z['variante'] == v and z['rentenbezug'] == phase]
                self.assertEqual(tuple(z['band'] for z in r), BAENDER)
                gesamt = sum(z['mio'] for z in r)
                for z, p in zip(r, P):
                    self.assertEqual(z['anteil'], p)
                    self.assertAlmostEqual(z['mio']/gesamt, p, places=6)
                    self.assertEqual(z['rente'] > 0, phase == 'mit')
                self.assertLess(r[0]['vermoegen'], 0)
                self.assertGreater(r[5]['netto'], r[0]['netto'])

    def test_stroeme_je_alter(self):
        for name in REGELN:
            for d in querschnitte(name):
                if d['jahr'] not in (2026, 2045, 2070, 2071, 2100, 2220):
                    continue
                for a in range(len(d['neu'])):
                    teile = defaultdict(float)
                    for k, _, x in stroeme(name, d, a, 11.):
                        teile[k] += x
                    for k, wert in zip(KONTEN[:5], privat(d, a)):
                        self.assertAlmostEqual(teile[k], wert)
                    self.assertAlmostEqual(teile['schuldendienst'], 11*d['anteil']['netto'][a])

    def test_alle_jahrgaenge_und_gegenproben(self):
        self.assertEqual(set(self.daten), {(p, g) for p in REGELN for g in GEBURTEN})
        for z in lesen('jahrgaenge'):
            gruppe = self.daten[z['partei'], z['geburt']]
            self.assertEqual(tuple(r['band'] for r in gruppe), BAENDER)
            for k in (*KONTEN, 'saldo', *PROBEN):
                ist = sum(r[k]*(1 if k == 'dienst_mrd' else p) for r, p in zip(gruppe, P))
                self.assertAlmostEqual(ist, z['saldo'] if k in PROBEN else z[k], places=5)
            for r in gruppe:
                self.assertEqual(r['mittel'], z['saldo'])
                self.assertAlmostEqual(r['saldo'], r['rente']+r['pflege']+r['verdienst']-
                                       r['direkt']-r['laufend']-r['schuldendienst'], places=5)
                self.assertGreater(r['bezugsnetto'], 0.)
                self.assertAlmostEqual(r['prozent'], 100*r['saldo']/r['bezugsnetto'], places=5)
                self.assertAlmostEqual(r['dienst_kopf']-r['saldo'],
                                       r['schuldendienst']-z['schuldendienst'], places=5)
                if z['partei'] == 'referenz':
                    self.assertTrue(all(r[k] == 0 for k in ('saldo', *PROBEN)))

    def test_bericht(self):
        text = (ORT/'Vermoegen.md').read_text(encoding='utf-8')
        for p, titel in PARTEIEN.items():
            def zeile(werte):
                zahlen = [v if isinstance(v, str) else format(round(v), ',d').replace(',', '.')
                          for v in werte]
                self.assertIn('| '+' | '.join([titel]+zahlen)+' |', text)
            def positiv(i, proben=False):
                keys = ('saldo', *PROBEN) if proben else ('saldo',)
                jahre = [g for g in GEBURTEN if min(self.daten[p, g][i][k] for k in keys) > .005]
                if not jahre:
                    return 'keine'
                self.assertEqual(jahre, list(range(min(jahre), max(jahre)+1)))
                return f'{min(jahre)}–{max(jahre)}'
            r = self.daten[p, 1990]
            zeile([z['saldo'] for z in r]+[r[0]['mittel']])
            zeile([positiv(i) for i in (0, 2, 5)]+[positiv(i, True) for i in (0, 5)])
            zeile([self.daten[p, g][i]['saldo'] for g in (1960, 1980, 2000, 2025) for i in (0, 5)])
            zeile([f"{self.daten[p, g][i]['prozent']:.2f}".replace('.', ',')
                   for g in (1990, 2025) for i in (0, 5)])
            zeile([r[i][k] for k in ('beweglich', 'selbst_gleich', 'umlage_kopf') for i in (0, 5)])
            zeile([sum(self.daten[p, g][i]['dienst_mrd'] for g in GEBURTEN) for i in range(len(P))])
