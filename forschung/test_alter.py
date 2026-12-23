"""Prüfung des Übergangs von den Wanderungsszenarien in die Altersrechnung."""
import unittest

from forschung.simulation.alter.basis import ALTER, ORT, REGELN, JAHRE, PFADE, Probe, referenz
from forschung.simulation.alter.modell import lauf
from forschung.simulation.alter.pflege import bedarf, summen
from forschung.simulation.alter.rente import muster, zusatz
from forschung.simulation.alter.pruefen import schwellen
from forschung.simulation.migration.pruefen import differenzen


def ende(name, **kwargs):
    return list(lauf(name, Probe(**kwargs)))[-1]


class Alter(unittest.TestCase):
    def test_jahrgaenge(self):
        self.assertEqual(len(ALTER), 63+25)
        for pop in ALTER.values():
            self.assertEqual(len(pop), 101)
            self.assertGreater(min(pop), 0)
        for j, soll in [(2025, 83.4312), (2035, 81.9857), (2045, 80.3342)]:
            self.assertAlmostEqual(sum(ALTER[2, j]), soll)

    def test_anschluss(self):
        for name, p in PFADE.items():
            ds = list(differenzen(p))
            self.assertEqual(len(ds), 4)
            for d, z in zip(ds, lauf(name)):
                self.assertEqual(z['jahr'], d['jahr'])
                self.assertAlmostEqual(z['einwohner']-sum(ALTER[2, d['jahr']]), d['ende']/1e6)
                self.assertAlmostEqual(z['migration_jobs'], d['erwerb_ende']/1e6)
            self.assertAlmostEqual(ende(name, migration=False)['einwohner'], 80.3342)

    def test_pflegebasis(self):
        a, h, e = summen(bedarf(ALTER[2, 2025]))
        self.assertAlmostEqual(a+h+e, 6.011267)
        self.assertAlmostEqual(h+.060120, .770794)
        self.assertAlmostEqual(a+h+e+.415291, 6.426558)
        z = ende('referenz')
        self.assertGreater(z['fehlend'], 0)
        self.assertEqual(ende('referenz', platzwachstum=.02)['fehlend'], 0)
        self.assertGreater(ende('referenz', risiko=1.15)['bedarf'], z['bedarf'])

    def test_kassen(self):
        self.assertEqual(len(REGELN), 8)
        for name in REGELN:
            kapital = monate = 0
            for z in lauf(name):
                kapital += z['fonds_ein']+z['ertrag']
                monate += 12*z['zahlende']
                self.assertAlmostEqual(kapital, z['kapital'])
                self.assertAlmostEqual(monate, z['beitragsmonate_kumuliert'])
                self.assertAlmostEqual(z['rv_bund']+z['rv_beitraege']+z['rv_rest'],
                                       z['rv_ausgaben']+z['fonds_ein']+z['rv_ruecklage'])
                self.assertAlmostEqual(z['pv_bund']+z['pv_beitraege'],
                                       z['pv_ausgaben']+z['pv_reserve'])
                self.assertAlmostEqual(z['rv_bund']+z['pv_bund'], z['bund'])
                self.assertAlmostEqual(z['beitragsbasis']*(z['rv_alternativ']-z['rv_satz'])/100,
                                       z['rv_mehr'])
                self.assertAlmostEqual(sum(z[f'grad{i}'] for i in range(1, 6))+z['privat'],
                                       z['bedarf'])
                self.assertAlmostEqual(z['zeit']+z['ersatzstunden'], z['zeit']+1550*z['pflege_fachkraefte'])
            self.assertEqual(z['jahr'], JAHRE[-1])

    def test_bericht(self):
        for z in lauf('referenz'):
            self.assertAlmostEqual(z['rv_mehr'], 0)
            if z['jahr'] == 2035:
                self.assertAlmostEqual(z['rv_zuschuss']*1.02**10, 141.1)
                self.assertAlmostEqual(z['rv_bund']*1.02**10, 161.8)
                self.assertAlmostEqual(z['aequivalent'], 30.114)
                self.assertEqual(z['niveau'], 46.9)
        self.assertEqual(referenz(2045)['niveau'], 46.4)

    def test_rentenfaelle(self):
        for jahre, kinder, soll in [(14, 0, 0), (14, 1, 1200), (30, 0, 1300), (40, 0, 1500)]:
            brutto, plus, diff, q = zusatz('bsw', 2000, jahre, kinder, .5, Probe())
            self.assertEqual(plus, 120)
            self.assertAlmostEqual(diff*q, max(0, soll-brutto-plus))
        ohne, mit = list(muster('bsw', 2035, 2000, Probe()))[:2]
        self.assertEqual(ohne['ersatz_leben'], mit['ersatz_leben'])
        self.assertNotEqual(mit['ersatz_leben'], mit['ersatz_letztes'])
        self.assertGreater(mit['vor_steuer_mit_lohn'], ohne['vor_steuer_mit_lohn'])
        self.assertGreater(ende('bsw')['vergleichsniveau'], ende('bsw')['niveau'])

    def test_uebergang(self):
        pfad = list(lauf('spd'))
        self.assertEqual(pfad[0]['neue_renten'], 0)
        self.assertEqual(pfad[9]['beamte'], 0)
        self.assertGreater(pfad[10]['beamte'], 0)
        self.assertEqual(ende('spd', beamte=False)['dienstherr'], 0)
        self.assertEqual(ende('spd', pflegebasis=0)['zahlende'], pfad[-1]['zahlende'])
        self.assertGreater(pfad[-1]['neue_renten'], pfad[9]['neue_renten'])
        self.assertEqual(ende('spd', kreis=0)['neue_renten'], 0)
        self.assertLess(ende('linke')['frueh_jobs'], 0)
        self.assertEqual(ende('linke', ueberleitung=False)['frueh_jobs'], 0)
        self.assertGreater(ende('fdp')['frueh_jobs'], 0)
        self.assertGreater(ende('fdp')['kapital'], ende('fdp', rendite=-.01)['kapital'])

    def test_schwelle(self):
        for name in ('spd', 'gruene'):
            q = list(schwellen(name))[-1]['anteil']
            for f in (q-.01, q+.01):
                delta = ende(name, kreis=f)['bund']-ende('referenz')['bund']
                self.assertLess(delta*(f-q), 0)

    def test_tabellen(self):
        bericht = (ORT/'README.md').read_text(encoding='utf-8')
        for name in REGELN:
            titel = dict(union='CDU/CSU', gruene='Grüne', afd='AfD', spd='SPD',
                         fdp='FDP', bsw='BSW').get(name, name.capitalize())
            for z in lauf(name):
                jahr = z['jahr']
                if jahr in (2035, 2045):
                    block = bericht.split(f'### {jahr}')[1].split('##')[0]
                    werte = [f"{z[k]:.{d}f}".replace('.', ',') for k, d in (
                        ('zahlende', 2), ('niveau', 1), ('bedarf', 3), ('rv_bund', 1),
                        ('pv_bund', 1), ('bund', 1))]
                    werte[1] += ' %'
                    self.assertIn('| '+' | '.join([titel]+werte)+' |', block)
