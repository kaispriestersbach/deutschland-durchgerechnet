"""Verbleibende Lebenszeit. Identitäten und unabhängige Gegenrechnungen."""
import unittest

from forschung.simulation.alter.basis import ALTER, REGELN, lesen
from forschung.simulation.alter.finanzlast import pfad
from forschung.simulation.alter.haushaltslast import verteilung, schluessel, faelle
from forschung.simulation.alter.lebensbilanz import bilanz, PROBEN
from forschung.simulation.alter.lebenslauf import (
    Person, NETTO, kalender, stroeme, risiko, aufschlag, pflegeanteil)
from forschung.simulation.alter.pflege import bedarf, summen


class Lebensbilanz(unittest.TestCase):
    def test_anschluss_2026_2045_2070(self):
        for j in (2026, 2045, 2070):
            w = verteilung(j)[0]
            s = [schluessel(x) for x in faelle()]
            basis = {k: sum(q*h[k] for q, h in zip(w, s))/1000 for k in s[0]}
            for name in REGELN:
                z = kalender(name)[j-2026]
                m = list(pfad(name, 'mix'))[j-2026]
                pv = dict(bsw='pflege', linke='mehr', gruene='kapital').get(name, 'netto')
                for k, betrag, feld in [('selbst', z.selbst, 'selbst'), ('grenze', z.grenze, 'an_rv'),
                                        ('weiter', z.weiter, 'auszahlung'), (pv, z.pv, 'privat_pv'),
                                        ('netto', z.umlage, 'umlage'), ('lohn', z.lohn, 'an')]:
                    self.assertAlmostEqual(betrag*basis[k], m[feld])

    def test_pflegeexposition(self):
        pop = ALTER[2, 2025]
        for i, gesamt in enumerate(summen(bedarf(pop))[:2]):
            self.assertAlmostEqual(sum(x*risiko(a)[i] for a, x in enumerate(pop)), gesamt)
        self.assertGreater(risiko(89)[1], risiko(45)[1])
        self.assertEqual(pflegeanteil('bsw', 17, True)['geld'], 0)
        self.assertGreater(pflegeanteil('bsw', 16, True)['geld'], 0)
        self.assertEqual(pflegeanteil('afd', 40)['geld'], 0)
        self.assertGreater(pflegeanteil('afd', 40)['stunden'], 0)

    def test_rentenpunkte_erst_nach_beitrag(self):
        for name, p, faktor in [('union', Person(65, 30000, gewinn=40000), 1),
                                 ('linke', Person(65, 70000, lohn=125000), 2)]:
            erst, dann = list(stroeme(name, p))[:2]
            z, r = kalender(name)[:2]
            self.assertEqual(erst[2], 0)
            self.assertGreater(erst[6], 0)
            self.assertEqual(dann[6], 0)
            ep = erst[6]*faktor/(50500*z.index*z.satz)
            self.assertAlmostEqual(dann[2], ep*r.punkt*NETTO)

    def test_aufstockung_und_zugang(self):
        z = kalender('bsw')[0]
        self.assertEqual(aufschlag('bsw', z, 10, 14)[1], 0)
        self.assertAlmostEqual(aufschlag('bsw', z, 10, 30)[1]-
                               aufschlag('bsw', z, 11, 30)[1], z.punkt*NETTO)
        frueh = Person(62, 33000, 50500, vor=65, nach=63)
        r = list(stroeme('afd', frueh))
        self.assertGreater(r[0][1], 0)
        self.assertLess(r[0][5], 0)
        self.assertLess(r[2][1], 0)
        self.assertEqual(r[2][5], 0)
        spaet = Person(66, 33000, 50500, nach=68)
        self.assertGreater(next(stroeme('fdp', spaet))[5], 0)

    def test_barwert_und_stichtag(self):
        p = Person(75, 23500, rente=27600)
        for name in REGELN:
            d = bilanz(name, (p,))
            self.assertAlmostEqual(d['saldo'], d['bis2070'])
            self.assertAlmostEqual(d['saldo']-d['ohne_pflege'], d['pflege'])
            self.assertAlmostEqual(d['saldo']*2, bilanz(name, (p, p))['saldo'])
        b = bilanz('bsw', (p,))
        self.assertGreater(b['zins0'], b['saldo'])
        self.assertGreater(b['saldo'], b['zins4'])
        self.assertGreater(b['heim'], 0)

    def test_alle_parteien_und_gruppen(self):
        daten = lesen('ergebnisse/lebensbilanz')
        self.assertEqual(len(daten), len(REGELN)*21)
        self.assertEqual({d['partei'] for d in daten}, set(REGELN))
        for d in daten:
            z = {k: float(v) for k, v in d.items() if k not in ('partei', 'gruppe')}
            self.assertAlmostEqual(z['gewinn']+z['verlust']+z['gleich'], 100, places=5)
            self.assertLessEqual(z['immer_plus'], z['gewinn'])
            self.assertLessEqual(z['immer_minus'], z['verlust'])
            self.assertAlmostEqual(z['saldo'], z['rente']+z['pflege']-z['kosten'], places=5)
            self.assertAlmostEqual(z['kosten'], z['rv']+z['pv']+z['rest']-z['rueck'], places=5)
            if d['partei'] == 'referenz':
                self.assertTrue(all(z[k] == 0 for k in PROBEN))
            if d['gruppe'] == 'Gesamt':
                self.assertEqual(z['faelle'], len(faelle()))

    def test_gegenszenarien(self):
        z = lesen('ergebnisse/lebensfaelle')
        self.assertEqual(len(z), 6*len(REGELN)+6)
        for d in z:
            if d['fall'] == 'wechsel':
                self.assertAlmostEqual(float(d['saldo'])-float(d['ohne_wechsel']),
                                       float(d['differenz']), places=5)
            if d['fall'] == 'durchschnitt' and d['partei'] in ('bsw', 'linke'):
                self.assertGreater(float(d['saldo']), 0)
                self.assertLess(float(d['umlage']), 0)

    def test_heimkosten_monatswerte(self):
        from forschung.simulation.alter.ansprueche import ueberleben
        monate = (1583, 1303, 931)
        for name in ('spd', 'linke', 'bsw'):
            erwartet = 0.
            for n, monat in enumerate(monate, 1):
                eigen = monat*kalender(name)[n-1].index
                grenze = 1000 if name == 'spd' else 0
                erwartet += 12*max(0., eigen-grenze)*ueberleben(84, 84+n)/1.02**n
            self.assertAlmostEqual(pflegeanteil(name, 84)['heimdrei'], erwartet)

    def test_bericht(self):
        from forschung.simulation.alter.basis import ORT
        from forschung.simulation.steuer.vergleich import PARTEIEN
        bericht = (ORT/'Lebensbilanz.md').read_text(encoding='utf-8')
        muster = {(z['partei'], z['fall']): z for z in lesen('ergebnisse/lebensfaelle')}
        gruppen = {(z['partei'], z['gruppe']): z for z in lesen('ergebnisse/lebensbilanz')}
        for name, titel in PARTEIEN.items():
            fall = muster[name, 'durchschnitt']
            for zahlen in (
                [muster[name, k]['saldo'] for k in ('durchschnitt', 'paar', 'hoch', 'selbst',
                                                     'kleine_rente', 'hohe_rente')],
                [gruppen[name, k]['saldo'] for k in ('D1', 'D5', 'D10', 'Familie12',
                                                       'Selbststaendig', 'Rentenbezug')],
                [fall[k] for k in ('rente', 'pflege', 'kosten', 'saldo', 'umlage', 'zins4')],
            ):
                werte = [format(round(float(v)), ',d').replace(',', '.') for v in zahlen]
                self.assertIn('| '+' | '.join([titel]+werte)+' |', bericht)
