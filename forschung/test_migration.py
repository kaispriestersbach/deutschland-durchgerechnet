"""Bilanz- und Grenzproben für die isolierten Migrationspfade."""
import csv
import unittest
from dataclasses import replace

from forschung.simulation.migration.modell import (
    AB, GEBOREN, JAHRE, PFADE, REF, SONST_ZU, START, STATUS, TOT, Gruppe, Test,
    lauf, nachzug, schritt, start,
)
from forschung.simulation.migration.pruefen import ERG


def lesen(name):
    with (ERG/(name+'.csv')).open(encoding='utf-8') as datei:
        for z in csv.DictReader(datei, delimiter=';'):
            yield {k: v if k in ('partei', 'variante', 'kanal', 'ziel') else float(v)
                   for k, v in z.items()}


class Migration(unittest.TestCase):
    def test_jahresbilanzen(self):
        for p in PFADE.values():
            for t in (Test(), Test(wieder=.1), Test(familie=1)):
                alt, hinzu, rest = START, 0, START
                for z in lauf(p, t):
                    rest += z['wieder_start']-z['ab_start']-TOT-z['sonst_ab_start']
                    hinzu += (SONST_ZU+z['zu_antrag']+z['zu_arbeit']+z['zu_familie']+
                              z['wieder_neu']-z['ab_neu']-z['sonst_ab_neu'])
                    self.assertAlmostEqual(rest, z['verbleib'])
                    self.assertAlmostEqual(hinzu, z['hinzu'])
                    self.assertAlmostEqual(z['ende'], alt+z['zu']-z['ab']+GEBOREN-TOT)
                    self.assertAlmostEqual(z['erwerb_neu']+z['erwerb_start'], z['erwerb_ende'])
                    self.assertLessEqual(z['vollzug'], min(p.plaetze, z['nach_hindernissen'])+1e-8)
                    if p == REF and t == Test():
                        self.assertAlmostEqual(z['ab'], AB)
                    alt = z['ende']

    def test_einmal_ausreisen(self):
        g = Gruppe(0, 'pflicht', False, False)
        # 270 freiwillig, danach 80 Prozent ohne Hindernisse und 75 Prozent Vollzug
        b, f, _ = schritt({(g, 'pflicht'): 1000}, REF, 2026, Test(), {})
        self.assertAlmostEqual(f['freiwillig'], 270)
        self.assertAlmostEqual(f['vollzug'], 438)
        self.assertAlmostEqual(b[g, 'pflicht'], 292)
        _, f, _ = schritt({(g, 'pflicht'): 1000}, replace(REF, plaetze=100), 2026, Test(), {})
        self.assertEqual(f['vollzug'], 100)
        _, f, _ = schritt(start(), PFADE['linke'], 2026, Test(), {})
        self.assertEqual(f['vollzug'], 0)
        self.assertGreater(f['freiwillig'], 0)

    def test_schutz_und_hindernisse(self):
        g = Gruppe(0, 'schutz', True, True)
        b, f, _ = schritt({(g, 'schutz'): 1000}, PFADE['afd'], 2026, Test(widerruf=1), {})
        self.assertAlmostEqual(b[g, 'rechtsmittel'], 1000)
        self.assertEqual(f['ab_start'], 0)
        _, f, _ = schritt({(g, 'geduldet'): 1000}, REF, 2026, Test(hindernis_weg=0), {})
        self.assertEqual(f['vollzug'], 0)
        _, f, _ = schritt({(g, 'pflicht'): 1000}, REF, 2026, Test(familie=1), {})
        self.assertEqual(f['vollzug'], 0)
        self.assertGreater(f['familienvorbehalt'], 0)

    def test_einbuergerung_und_nachzug(self):
        self.assertEqual([nachzug(REF, j) for j in JAHRE], [0, 4000, 9600, 9600])
        self.assertEqual(nachzug(PFADE['union'], 2026), nachzug(REF, 2026))
        for a, b in zip(lauf(), lauf(t=Test(passquote=1))):
            self.assertAlmostEqual(a['ende'], b['ende'])
            self.assertAlmostEqual(a['gesamt'], b['gesamt'])
        self.assertGreater(b['pass'], a['pass'])

    def test_ausgabetabellen(self):
        pfade = {(z['partei'], z['jahr']): z for z in lesen('pfade')}
        self.assertEqual(len(pfade), 32)
        d = list(lesen('differenzen'))
        self.assertEqual(len(d), 28)
        for z in d:
            ref, p = pfade['referenz', z['jahr']], pfade[z['partei'], z['jahr']]
            for k in z.keys()-{'partei', 'jahr'}:
                self.assertAlmostEqual(z[k], p[k]-ref[k], delta=2e-6)
            self.assertAlmostEqual(z['gesamt'], z['bund']+z['laender']+z['gemeinden']
                                   +z['an']+z['ag']-z['kassenleistung'], delta=4e-6)
            self.assertAlmostEqual(z['ende'], sum(z[k] for k in STATUS), delta=6e-6)
            self.assertAlmostEqual(z['zu_summe']-z['ab_summe'], z['ende'], delta=2e-6)

    def test_zusammensetzung_und_auslegung(self):
        for z in lesen('mischung'):
            self.assertEqual(z['ende'], 0)
            self.assertGreater(z['erwerb_ende']*z['tausch'], 0)
        v = {(z['partei'], z['variante']): z for z in lesen('annahmen')}
        self.assertGreater(v['afd', 'verbot_nur_neue']['gesamt'], 0)
        self.assertLess(v['afd', 'pfad']['gesamt'], 0)
        for name in ('afd', 'union', 'fdp'):
            a, b = v[name, 'pfad'], v[name, 'unterhalt_minus_10']
            self.assertGreater(b['haushalte'], a['haushalte'])
            self.assertEqual(b['ende'], a['ende'])
        for z in lesen('schwellen'):
            self.assertLess(z['bei_null']*z['bei_eins'], 0)
            self.assertTrue(0 < z['anteil'] < 1)

    def test_tabellen_im_bericht(self):
        gruppen = [
            ('ende erwerb_ende beitraege kassen haushalte gesamt gesamt_summe', 2),
            ('zu_antrag_summe zu_arbeit_summe zu_familie_summe freiwillig_summe '
             'vollzug_summe weiter_summe verbleib hinzu', 8),
            ('bund laender gemeinden bezug', 0),
        ]
        parteien = dict(zip(('AfD', 'BSW', 'CDU/CSU', 'FDP', 'Grüne', 'Die Linke', 'SPD'),
                            ('afd', 'bsw', 'union', 'fdp', 'gruene', 'linke', 'spd')))
        daten = {z['partei']: z for z in lesen('differenzen') if z['jahr'] == 2029}
        zeilen = [z for z in (ERG.parent/'README.md').read_text(encoding='utf-8').splitlines()
                  if z.startswith('| ') and z.split('|')[1].strip() in parteien]
        self.assertEqual(len(zeilen), 21)
        for i, zeile in enumerate(zeilen):
            name, *werte = (v.strip() for v in zeile.split('|')[1:-1])
            felder, tausend = gruppen[i//7]
            self.assertEqual(len(werte), len(felder.split()))
            for j, (feld, wert) in enumerate(zip(felder.split(), werte)):
                zahl = float(wert.replace('−', '-').replace('.', '').replace(',', '.'))
                ziel = daten[parteien[name]][feld]
                if j < tausend or feld == 'bezug':
                    self.assertAlmostEqual(zahl, ziel/1000, delta=.05, msg=(name, feld))
                else:
                    self.assertEqual(zahl, round(ziel), (name, feld))
