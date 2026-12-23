"""Mehrbedarf, Auszahlung und privater Budgetvorteil müssen getrennt bleiben."""
import json
from pathlib import Path
import tempfile
import unittest

from forschung.simulation.alter.ausgabenpfad import KANAELE, PARTEIEN, plan, quellen, verteilen
from forschung.simulation.alter.basis import lesen
from forschung.simulation.alter.budgetvergleich import ergebnis
from forschung.simulation.alter.finanzansicht import schreiben
from forschung.simulation.alter.gegenfinanzierung import (
    BAENDER, FELDER, GEBURTEN, P, SPALTEN, STICHTAGE, stabil)
from forschung.simulation.alter.jahrgaenge import JAHRE, personen
from forschung.simulation.alter.lebensbudget import GELD, GRUPPEN, PRIVAT, PROBEN
from forschung.simulation.alter.restfinanzierung import FTT, schluesseljahr
from forschung.simulation.alter.restvergleich import wechsel


def index(name):
    z = lesen('ergebnisse/'+name)
    daten = {(r['partei'], int(r['geburt']), r['band'], r['dauer']): r for r in z}
    if len(daten) != len(z):
        raise AssertionError('Doppelte Zeilen '+name)
    return daten


class Ausgaben(unittest.TestCase):
    def test_anschluss_und_pflegedeckel(self):
        for fall in ('eng', 'ansatz', 'weit'):
            daten, _ = quellen(fall)
            self.assertEqual(sum(map(len, daten.values())), 4*37)
            for r in lesen('../ausgaben/ergebnisse/proben'):
                if r['fall'] == fall and r['weg'] == 'netto':
                    p, j = r['partei'], int(r['jahr'])
                    z = plan(p, j, fall)
                    self.assertAlmostEqual(z['mehr']+(2 if p == 'spd' else 0),
                                           float(r['mehr']), places=5)
        for r in lesen('../nutzen/ergebnisse/jahre'):
            z = plan(r['partei'], int(r['jahr']))
            for k in (*PRIVAT, 'erspart'):
                self.assertAlmostEqual(z[k], float(r[k]), places=5)
        self.assertEqual(plan('spd', 2026)['schon_pflege'], 2.)
        self.assertEqual(plan('spd', 2026)['netz'], 0.)
        self.assertGreater(plan('spd', 2027)['netz'], 0.)

    def test_hochlauf_und_fristen(self):
        self.assertAlmostEqual(plan('afd', 2026)['gestundet'], 6.54241)
        self.assertAlmostEqual(plan('afd', 2026)['direkt'], 6.54241)
        self.assertGreater(plan('afd', 2044)['depot'], plan('afd', 2043)['depot'])
        self.assertEqual(plan('afd', 2044)['depot'], plan('afd', 2220)['depot'])
        self.assertEqual(plan('union', 2026)['direkt'], plan('union', 2026)['lohn'])
        self.assertAlmostEqual(plan('fdp', 2030)['mehr']-plan('fdp', 2031)['mehr'], .5)
        self.assertEqual(plan('fdp', 2026, 'eng')['mehr'], 0.)
        self.assertAlmostEqual(plan('linke', 2033)['mehr']-plan('linke', 2034)['mehr'], 12.5)
        self.assertAlmostEqual(plan('linke', 2040)['mehr']-plan('linke', 2041)['mehr'], .956)
        self.assertGreater(plan('bsw', 2030)['mehr'], plan('bsw', 2029)['mehr'])
        self.assertEqual(plan('bsw', 2030)['mehr'], plan('bsw', 2031)['mehr'])
        self.assertEqual(plan('linke', 2030)['lohn'], plan('linke', 2031)['lohn'])

    def test_zuordnung_je_milliarde(self):
        for j in (2026, 2045, 2070):
            pop = personen(j)
            for k in KANAELE:
                for alter in ((27, 31, 35) if k in ('kita', 'schule') else (31,)):
                    w = verteilen(k, j, alter)
                    self.assertTrue(all(a >= 20 and x > 0 for (a, i), x in w.items()))
                    self.assertAlmostEqual(sum(pop[a]*P[i]*x for (a, i), x in w.items()), 1000.)

    def test_jahresbilanz(self):
        jahre = lesen('ergebnisse/ausgabenjahre')
        self.assertEqual(len(jahre), len(JAHRE)*len(PARTEIEN))
        for r in jahre:
            z = plan(r['partei'], int(r['jahr']))
            for k, x in z.items():
                self.assertAlmostEqual(float(r[k]), x, places=5)
            self.assertAlmostEqual(z['mehr'], z['direkt']+z['extern'])
            self.assertAlmostEqual(z['mehr'], z['brutto']-z['rueckfluss'], places=5)
            self.assertLessEqual(z['erspart'], z['leistung'])
            self.assertGreaterEqual(z['erspart'], 0.)

    def test_staat_und_nachlauf(self):
        for name, alt, parteien in [('ausgaben', 'rest', PARTEIEN), ('anleger', 'weitergabe', FTT)]:
            vorher = {schluesseljahr(r): r for r in lesen('ergebnisse/'+alt+'konten')}
            jetzt = lesen('ergebnisse/'+name+'konten')
            self.assertEqual(len(jetzt), len(parteien)*len(STICHTAGE)*4*16)
            for r in jetzt:
                p, j = r['partei'], int(r['jahr'])
                a = vorher.pop(schluesseljahr(r))
                for k in ('primaer82', 'privat82', 'firma82', 'schuld82'):
                    self.assertEqual(r[k], a[k])
                bis = dict(zip(SPALTEN, (2029, 2033, 2045, 2220)))[r['dauer']]
                soll = plan(p, j)['mehr'] if j <= bis else 0.
                self.assertAlmostEqual(float(r['mehr']), soll, places=5)
                self.assertAlmostEqual(float(r['luecke81'])-float(a['luecke81']),
                                       soll+float(r['rueckwirkung']), places=5)
                if j == 2026:
                    self.assertAlmostEqual(float(r['rueckwirkung']), 0., places=5)
                if r['steuer'] != 'halb':
                    self.assertAlmostEqual(float(r['umlage81']), float(r['luecke81']))
                if j >= 2100:
                    self.assertEqual(float(r['schuld81']), 0.)
            self.assertFalse(vorher)

    def test_isolierter_wechsel(self):
        proben = dict(erspart=10., eng=1.)
        _, r = ergebnis([4., 1.], [-3., -2.], (), proben, [7., 8.])
        self.assertEqual([r[k] for k in ('vorher', 'geld', 'budget', 'zusammen')],
                         ['plus', 'minus', 'plus', 'wechsel'])
        self.assertEqual([r[k] for k in ('wechsel_ausgaben', 'wechsel_ersparnis', 'wechsel_gesamt')],
                         [2, 2, 0])


class Lebensbudget(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.privat = index('lebensbudget')
        cls.geld = index('ausgabengeld')
        cls.vergleich = index('budgetvergleich')

    def test_budget(self):
        self.assertEqual(len(self.privat), len(PARTEIEN)*len(GEBURTEN)*len(GRUPPEN)*4)
        self.assertEqual(self.privat.keys(), self.geld.keys())
        for (p, g, b, d), z in self.privat.items():
            self.assertAlmostEqual(sum(float(z[k]) for k in PRIVAT), float(z['erspart']), places=5)
            if b in BAENDER:
                self.assertLessEqual(float(z['eng']), float(z['erspart']))
                self.assertLessEqual(float(z['erspart']), float(z['weit']))
            if p in ('afd', 'union', 'fdp'):
                self.assertEqual(sum(abs(float(z[k])) for k in PROBEN), 0.)
            if d == 'vier' and g > 2009:
                self.assertTrue(all(float(z[k]) == 0. for k in GELD+PROBEN))
            if b == 'Mittel':
                for k in GELD+PRIVAT+PROBEN:
                    v = [float(self.privat[p, g, band, d][k]) for band in BAENDER]
                    self.assertAlmostEqual(sum(x*w for x, w in zip(v, P)), float(z[k]), places=5)
                    self.assertAlmostEqual(v[-1]-v[0], float(self.privat[p, g, GRUPPEN[-1], d][k]), places=5)
        self.assertEqual(float(self.privat['afd', 1959, BAENDER[0], 'vier']['geburtspraemie']), 0.)
        self.assertGreater(float(self.privat['afd', 1995, 'Mittel', 'vier']['geburtspraemie']), 0.)

    def test_alle_wege(self):
        alt, probe, band = index('restfinanzierung'), index('anlegergeld'), index('ausgabenband')
        self.assertEqual(alt.keys(), self.geld.keys())
        self.assertEqual(band.keys(), self.geld.keys())
        self.assertEqual(len(self.vergleich), len(alt)*5//4)
        for key in alt:
            if key[-1] != 'vier':
                continue
            alle, breit = [], []
            for d in SPALTEN:
                k = (*key[:3], d)
                r = self.vergleich[k]
                a = [float(alt[k][f]) for f in FELDER]
                x = [float(self.geld[k][f]) for f in FELDER]
                y = [v+float(self.privat[k]['erspart']) for v in x]
                self.assertEqual(r['budget'], stabil(y))
                self.assertAlmostEqual(float(r['netto_mix']), y[0], places=5)
                self.assertEqual(int(r['wechsel_ausgaben']), wechsel(a, x))
                self.assertEqual(int(r['wechsel_ersparnis']), wechsel(x, y))
                self.assertEqual(int(r['wechsel_gesamt']), wechsel(a, y))
                extra = [float(probe[k][f]) for f in FELDER] if key[0] in FTT else []
                wege = [v+float(self.privat[k][f]) for v in x+extra for f in PROBEN]
                self.assertEqual(stabil(wege), r['nutzung'])
                self.assertAlmostEqual(y[0], float(band[k]['ansatz']), places=5)
                wege.extend([float(band[k][f]) for f in ('eng', 'weit')])
                self.assertEqual(stabil(wege), r['zusammen'])
                alle.extend(y)
                breit.extend(wege)
            r = self.vergleich[(*key[:3], 'alle')]
            self.assertEqual(r['budget'], stabil(alle))
            self.assertEqual(r['zusammen'], stabil(breit))
            self.assertAlmostEqual(float(r['tief']), min(breit), places=5)
            self.assertAlmostEqual(float(r['hoch']), max(breit), places=5)

    def test_bericht(self):
        for i, b in enumerate((BAENDER, [GRUPPEN[-1]])):
            fall = [z for (p, g, band, d), z in self.vergleich.items()
                    if 1959 <= g <= 2005 and band in b and d in SPALTEN]
            self.assertEqual(len(fall), (7896, 1316)[i])
            for k, zahlen in [('wechsel_ausgaben', (17786, 118)), ('wechsel_ersparnis', (4845, 32)),
                              ('wechsel_gesamt', (12952, 138))]:
                self.assertEqual(sum(int(z[k]) for z in fall), zahlen[i])
            for k, zahlen in [('vorher', (4353, 724)), ('geld', (4720, 726)), ('budget', (4710, 733))]:
                self.assertEqual(sum(z[k] == 'wechsel' for z in fall), zahlen[i])
        for p, anzahl in zip(('afd', 'bsw', 'union', 'fdp', 'gruene', 'linke', 'spd'),
                            (0, 0, 0, 0, 47, 47, 44)):
            jahr = [self.vergleich[p, g, GRUPPEN[-1], 'alle'] for g in range(1959, 2006)]
            self.assertEqual(sum(z['zusammen'] == 'minus' for z in jahr), anzahl)
            self.assertFalse(any(z['zusammen'] == 'plus' for z in jahr))
        k = 'gruene', 1990, BAENDER[0], 'vier'
        geld = float(self.geld[k]['netto_mix'])
        self.assertEqual(round(geld), -109)
        self.assertEqual([round(geld+float(self.privat[k][f])) for f in ('eng', 'erspart', 'weit')],
                         [-55, 178, 341])

    def test_ansicht(self):
        with tempfile.TemporaryDirectory() as tmp:
            schreiben(Path(tmp), mit_ausgaben=True)
            html = (Path(tmp)/'index.html').read_text(encoding='utf-8')
        daten = json.loads(html.split('const daten=')[1].split(';\n')[0])
        self.assertEqual(set(daten['geld']), set(daten['salden']))
        self.assertEqual(set(daten['geld']), set(daten['ersparnis']))
        for p in PARTEIEN:
            k = '/'.join((p, '1990', 'vier', BAENDER[0]))
            saldo = daten['geld'][k][0]+daten['ersparnis'][k][0]
            self.assertAlmostEqual(saldo, daten['bandbreite'][k][1], places=5)
