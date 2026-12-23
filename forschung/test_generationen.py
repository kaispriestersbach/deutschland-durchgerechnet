"""Verknüpfung von Jahrgangsrechnung, Staatskonto und Schuldentilgung zu #82."""
import unittest

from forschung.simulation.alter.basis import ALTER, REGELN
from forschung.simulation.alter.finanzlast import pfad
from forschung.simulation.alter.generationen import PLAENE, PROBEN, bilanz, schuldendienst
from forschung.simulation.alter.jahrgaenge import (
    ALTERSJAHRE, GEBURTEN, JAHRE, personen, privat, querschnitte)
from forschung.simulation.alter.konsolidierung import vergleich
from forschung.simulation.alter.lebenslauf import pflegeanteil


class Generationen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = {p: bilanz(p) for p in REGELN}

    def test_jahresanschluss(self):
        for name in REGELN:
            for z, k in zip(querschnitte(name), vergleich(name)):
                self.assertAlmostEqual(z['brutto'], k['renten_neu'])
                self.assertAlmostEqual(z['ersatz'], k['anrechnung'])
                self.assertAlmostEqual(z['primaer'], -k['entlastung'])
                privatkosten = sum(privat(z, a)[-1] for a in ALTERSJAHRE)
                self.assertAlmostEqual(privatkosten, z['m']['firma'])
                self.assertAlmostEqual(sum(personen(z['jahr'])), sum(ALTER[2, z['jahr']]))

    def test_rollend_und_stichtag(self):
        for name, (_, dienst, _) in self.daten.items():
            for plan in (*PLAENE, 'rollend'):
                z = [d for d in dienst if d['plan'] == plan]
                self.assertAlmostEqual(z[-1]['ende'], 0.)
                if plan != 'rollend':
                    n, _, i = PLAENE[plan]
                    betrag = list(pfad(name, 'zins_drei' if plan == 'teuer' else 'mix'))[-1]['schuld']
                    self.assertEqual(len(z), n)
                    self.assertAlmostEqual(sum(d['tilgung'] for d in z), betrag)
                    self.assertAlmostEqual(sum(d['zins'] for d in z), betrag*i*(n+1)/2)
                else:
                    kredit = sum(min(m['primaer'], m['primaer']/2) for m in pfad(name, 'mix'))
                    self.assertAlmostEqual(sum(d['tilgung'] for d in z), kredit)
                    self.assertAlmostEqual(sum(d['zins'] for d in z), .155*kredit)
                    self.assertEqual(z[0]['dienst'], 0.)
                    self.assertAlmostEqual(z[1]['tilgung'], z[0]['neu']/30)
                for d in z:
                    self.assertAlmostEqual(d['anfang']+d['neu']-d['tilgung'], d['ende'])
                    self.assertAlmostEqual(d['dienst'], d['erwachsene']+d['kinder']+d['spaeter'])

    def test_altersgrenzen(self):
        for g, dienst, jahre in self.daten.values():
            self.assertEqual([x['geburt'] for x in g], list(GEBURTEN))
            self.assertEqual([x['jahr'] for x in jahre], list(JAHRE))
            for jahr in jahre:
                if jahr['jahr'] > 2070:
                    self.assertAlmostEqual(jahr['primaer'], jahr['laufend'])
            basis = [z for z in dienst if z['plan'] == 'basis']
            for start, ende, feld in ((1925, 2007, 'erwachsene'), (2008, 2025, 'kinder'),
                                      (2026, 2110, 'spaeter')):
                self.assertAlmostEqual(sum(x['dienst_mrd'] for x in g if start <= x['geburt'] <= ende),
                                       sum(z[feld] for z in basis))
            for x in g:
                if x['geburt'] > 2080 or x['geburt'] < 1961:
                    self.assertEqual(x['schuldendienst'], 0.)
                if x['geburt'] > 2080:
                    self.assertAlmostEqual(x['saldo'], x['sofort'])

    def test_lebenssaldo(self):
        for name, (g, _, _) in self.daten.items():
            for z in g:
                self.assertAlmostEqual(z['saldo'], z['rente']+z['pflege']+z['verdienst']-
                                       z['direkt']-z['laufend']-z['schuldendienst'])
                self.assertAlmostEqual(z['barwert2025']*1.02**(z['start']-2025), z['saldo'])
                if name == 'referenz':
                    self.assertTrue(all(abs(z[k]) < 1e-9 for k in PROBEN))
                if name == 'fdp':
                    self.assertAlmostEqual(z['fonds'], z['vor_tilgung'])
                if z['geburt'] <= 2025:
                    zeit = pflegeanteil(name, 2025-z['geburt'])['zeitwert']
                    self.assertAlmostEqual(z['zeit']-z['saldo'], zeit)

    def test_positive_und_negative_schuld(self):
        for plan in PLAENE:
            plus = list(schuldendienst('probe', plan, 100.))
            minus = list(schuldendienst('probe', plan, -100.))
            for a, b in zip(plus, minus):
                self.assertAlmostEqual(a['dienst'], -b['dienst'])
        self.assertTrue(all(z['schuldendienst'] <= 0 for z in self.daten['union'][0]))

    def test_tilgung_veraendert_verteilung(self):
        for name in ('bsw', 'linke'):
            z = self.daten[name][0]
            vor = [x['geburt'] for x in z if x['saldo'] > 0]
            frueh = [x['geburt'] for x in z if x['rollend'] > 0]
            self.assertLess(max(frueh), max(vor))
            self.assertTrue(all(x['saldo'] < 0 for x in z if x['geburt'] >= 2025))

    def test_tabellen(self):
        from forschung.simulation.alter.basis import ORT
        from forschung.simulation.steuer.vergleich import PARTEIEN
        bericht = (ORT/'Generationen.md').read_text(encoding='utf-8')
        for p, titel in PARTEIEN.items():
            gruppen, dienste, _ = self.daten[p]
            daten = {x['geburt']: x for x in gruppen}
            def summe(plan, felder):
                return [sum(z[k] for z in dienste if z['plan'] == plan) for k in felder]
            def intervall(k):
                pos = [g for g, x in daten.items()
                       if (x[k] == 'plus' if k == 'stabil' else x[k] > .005)]
                if not pos:
                    return 'keine'
                self.assertEqual(pos, list(range(min(pos), max(pos)+1)))
                return f'{min(pos)}–{max(pos)}'
            for werte in (
                [intervall(k) for k in ('saldo', 'rollend', 'sofort', 'stabil')],
                [daten[g]['saldo'] for g in (1960, 1975, 1990, 2000, 2010, 2025, 2050)],
                summe('basis', ('tilgung', 'zins', 'dienst', 'erwachsene', 'kinder', 'spaeter')),
                summe('rollend', ('dienst', 'erwachsene', 'kinder', 'spaeter')),
                [daten[2025][k] for k in ('vor_tilgung', 'schuldendienst', 'saldo', 'rollend',
                                          'sofort', 'zins4')],
            ):
                z = [v if isinstance(v, str) else format(round(v), ',d').replace(',', '.')
                     for v in werte]
                self.assertIn('| '+' | '.join([titel]+z)+' |', bericht)
