"""Private Last, öffentliche Gegenkonten und Kreditpfad zu #82."""
import unittest

from forschung.simulation.alter.basis import ALTER, REGELN, erwerb, lesen
from forschung.simulation.alter.finanzlast import WEGE, ZIELE, grundlage, pfad
from forschung.simulation.alter.haushaltslast import faelle, merkmale, verteilen, verteilung


class FinanzierungAlter(unittest.TestCase):
    def test_anschluss_oeffentliche_konten(self):
        salden = {(z['partei'], int(z['jahr'])): float(z['entlastung'])
                  for z in lesen('ergebnisse/oeffentlich')}
        for name in REGELN:
            for z in grundlage(name):
                self.assertAlmostEqual(z['primaer'], -salden[name, z['jahr']], places=5)
                if name == 'referenz':
                    for k in ('primaer', 'privat_direkt', 'firma_direkt'):
                        self.assertAlmostEqual(z[k], 0.)

    def test_jahresbilanz(self):
        for name in REGELN:
            for weg, w in WEGE.items():
                schuld = 0.
                for z in pfad(name, weg):
                    self.assertAlmostEqual(z['zins'], schuld*w.zins)
                    self.assertAlmostEqual(z['an'], z['ag']+z['intern'])
                    self.assertAlmostEqual(z['an']+z['ag'], max(z['bedarf'], 0)*w.lohn)
                    self.assertAlmostEqual(z['umlage'], max(0, z['bedarf'])*w.umlage)
                    self.assertAlmostEqual(z['netto']+z['privat_direkt']+z['umlage']+
                                           z['an']+z['weiter'], z['abzug_priv'])
                    offen = z['primaer']+z['zins']+z['abzug_priv']+z['abzug_firma']
                    schuld += offen-z['an']-z['ag']-z['umlage']
                    self.assertAlmostEqual(schuld, z['schuld'])
                    self.assertAlmostEqual(schuld-z['fonds'], z['abzueglich_fonds'])

    def test_keine_doppelte_finanzierung(self):
        for name in REGELN:
            kredit = list(pfad(name, 'kredit'))
            for z in kredit:
                self.assertAlmostEqual(z['netto'], -z['privat_direkt'])
                self.assertAlmostEqual(z['firma'], z['firma_direkt'])
            self.assertAlmostEqual(kredit[-1]['schuld'],
                                   sum(z['primaer']*1.01**(2070-z['jahr']) for z in kredit))
        for weg in ('umlage', 'lohn'):
            self.assertAlmostEqual(list(pfad('afd', weg))[-1]['schuld'], 0.)
        u = list(pfad('union', 'mix'))[-1]
        self.assertLess(u['schuld'], 0.)
        self.assertAlmostEqual(u['umlage']+u['an'], 0.)
        self.assertLess(u['netto'], 0.)

    def test_ueberwaelzung(self):
        for name in REGELN:
            for z, h in zip(pfad(name, 'mix'), pfad(name, 'halb_weiter')):
                self.assertAlmostEqual(h['firma'], z['firma']/2)
                self.assertAlmostEqual(h['netto'], z['netto']-z['firma']/2)
                self.assertAlmostEqual(z['schuld'], h['schuld'])
        b = list(pfad('bsw', 'umlage'))[19]
        self.assertLess(b['firma'], 0)
        self.assertGreater(list(pfad('linke', 'umlage'))[19]['firma'], 0)

    def test_gewichte(self):
        self.assertEqual(len({z.h.id for z in faelle()}), 5243)
        basis = ALTER[2, 2025]
        for j in ZIELE:
            w = verteilung(j)[0]
            self.assertGreater(min(w), 0)
            for i, ziel in enumerate((sum(ALTER[2, j]), erwerb(ALTER[2, j])/erwerb(basis),
                                      sum(ALTER[2, j][65:])/sum(basis[65:]))):
                alt = sum(merkmale(z)[i]*z.w for z in faelle())
                neu = sum(merkmale(z)[i]*v for z, v in zip(faelle(), w))
                self.assertAlmostEqual(neu, ziel if not i else alt*ziel)

    def test_dezile(self):
        for name in REGELN:
            z = list(pfad(name, 'mix'))[19]
            gruppen = {g['gruppe']: g for g in verteilen(z)}
            dezile = [gruppen[f'D{i}'] for i in range(1, 11)]
            self.assertAlmostEqual(sum(g['netto']*g['mio'] for g in dezile)/1000, z['netto'])
            for g in gruppen.values():
                self.assertAlmostEqual(g['netto'], g['direkt']+g['zusatz'])
                self.assertLessEqual(g['entlastet']+g['belastet'], 100.000001)

    def test_tabellen(self):
        from forschung.simulation.alter.basis import ORT
        bericht = (ORT/'Finanzierung.md').read_text(encoding='utf-8')
        z = {(r['partei'], int(r['jahr'])): r for r in lesen('ergebnisse/finanzvergleich')
             if r['weg'] == 'mix'}
        gruppen = {(r['partei'], r['gruppe']): float(r['netto'])
                   for r in lesen('ergebnisse/finanzgruppen') if r['jahr'] == '2045'}
        wege = {(r['partei'], r['weg']): r for r in lesen('ergebnisse/finanzvergleich')
                if r['jahr'] == '2045'}
        for name, titel in dict(afd='AfD', bsw='BSW', union='CDU/CSU', fdp='FDP',
                                gruene='Grüne', linke='Linke', spd='SPD').items():
            def wert(j, k, stellen):
                return format(float(z[name, j][k]), f'.{stellen}f').replace('.', ',')
            a = [wert(2045, k, d) for k, d in (('mittel', 0), ('median', 0), ('firma', 1),
                                             ('je_1000', 2), ('schuld', 0))]
            b = [wert(j, k, d) for k, d in (('mittel', 0), ('firma', 1), ('schuld', 0))
                 for j in (2035, 2070)]
            c = [format(round(gruppen[name, k]), '+d' if gruppen[name, k] >= .5 else 'd')
                 for k in ('D1', 'D5', 'D10', 'Familie12', 'Transferbezug', 'Rentenbezug',
                           'Selbststaendig')]
            d = [format(float(wege[name, weg][k]), f'.{stellen}f').replace('.', ',')
                 for weg, k, stellen in (('umlage', 'mittel', 0), ('kredit', 'mittel', 0),
                                         ('lohn', 'firma', 1), ('kredit', 'schuld', 0),
                                         ('zins_drei', 'schuld', 0))]
            for werte in (a, b, c, d):
                self.assertIn('| '+' | '.join([titel]+werte)+' |', bericht)
