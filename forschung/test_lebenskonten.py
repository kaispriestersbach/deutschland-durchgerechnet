"""Verknüpfung aller #81-Konten, isolierter Erbtests und #82 einschließlich Finanzierung."""
import unittest
from collections import defaultdict

from forschung.simulation.alter.basis import REGELN, lesen
from forschung.simulation.alter.jahrgaenge import GEBURTEN, JAHRE
from forschung.simulation.alter.kapitalpfad import (
    ERBALTER, FAELLE, FELDER_BW, PROBEN, START, erbe, interpolieren, raten, zweige)
from forschung.simulation.alter.lebenskonten import erbvergleich
from forschung.simulation.alter.steuerbruecke import (
    BAENDER, FELDER, MASSE, P, PUNKTE, RENTEN, doppelt, quelle)
from forschung.simulation.steuer.regeln import Person
from forschung.simulation.steuer.vergleich import PARTEIEN


class LebensKonten(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = {(z['partei'], int(z['geburt']), z['band']): z for z in lesen('ergebnisse/lebenskonten')}

    def test_steueranschluss(self):
        zellen = lesen('ergebnisse/steueranschluss')
        self.assertEqual(len(zellen), 84)
        for z in quelle('vergleich'):
            if z['gruppe'] != 'Gesamt':
                continue
            teil = [r for r in zellen if r['partei'] == z['partei']]
            for k in (*FELDER, 'ag'):
                ist = sum(float(r['mio'])*float(r[k]) for r in teil)
                self.assertAlmostEqual(ist/MASSE, float(z[k]), places=5)
        for z in quelle('abgabe'):
            if z['variante'] == 'mittel':
                ist = sum(float(r['mio'])*float(r['abgabe']) for r in zellen if r['partei'] == z['partei'])
                self.assertAlmostEqual(ist/1000, float(z['mrd']), places=5)

    def test_beitragsgrenze(self):
        self.assertEqual(doppelt(Person(lohn=6615000), 0), (0., 0.))
        an, ag = doppelt(Person(lohn=10000000), 1)
        self.assertAlmostEqual(an, .093*3400+.018*33850)
        self.assertAlmostEqual(ag, an)
        self.assertAlmostEqual(doppelt(Person(kapital=100000), 1)[0], 18.)

    def test_kurven(self):
        kurven = defaultdict(list)
        for z in lesen('ergebnisse/zusatzkurven'):
            key = z['partei'], z['band'], z['rentenbezug'], z['art']
            kurven[key].append((int(z['basis']), float(z['euro'])))
        for key, werte in kurven.items():
            punkte = RENTEN if key[-1] == 'rente' else PUNKTE
            self.assertEqual(tuple(x for x, _ in werte), punkte)
            if key[-1] != 'bestand':
                self.assertEqual(dict(werte)[0], 0.)
        self.assertEqual(interpolieren(50, (20, 40), (0, 100)), 30.)
        with self.assertRaises(ValueError):
            interpolieren(-1, (20, 40), (0, 100))

    def test_einmaliges_erbe_und_offene_raten(self):
        self.assertEqual(erbe('referenz', 600000)['Steuerschuld'], 2200000)
        self.assertEqual(erbe('afd', 600000)['Steuerschuld'], 0)
        self.assertEqual(erbe('linke', 600000)['Jahre'], 20)
        for z in erbvergleich():
            self.assertAlmostEqual(z['steuer']+z['netto'], z['euro'])
        for p in REGELN:
            for betrag in FAELLE:
                rest = erbe(p, betrag)['Steuerschuld']/100
                self.assertEqual(raten(p, betrag, ERBALTER-1), (0., 0., 0.))
                for a in range(ERBALTER, 100):
                    rate, offen, bei_tod = raten(p, betrag, a)
                    self.assertAlmostEqual(rest, rate+offen)
                    self.assertTrue(0 <= bei_tod <= offen)
                    rest = offen
                self.assertEqual(rest, 0.)

    def test_fiskalischer_abschluss(self):
        jahre = lesen('ergebnisse/steuerfinanzierung')
        self.assertEqual(len(jahre), len(JAHRE)*len(REGELN)*len(PROBEN))
        for z in jahre:
            self.assertAlmostEqual(float(z['haushalte_mrd'])-float(z['beitrag_ag_mrd']),
                                   float(z['umlage_mrd']), places=5)

    def test_lebenssaldo_und_erbszenarien(self):
        self.assertEqual(len(self.s), len(GEBURTEN)*len(REGELN)*len(P))
        for z in lesen('ergebnisse/vermoegensbilanz'):
            p, g, band = z['partei'], int(z['geburt']), z['band']
            r = self.s[p, g, band]
            def x(k):
                return float(r[k])
            self.assertEqual(x('rente_pflege'), float(z['saldo']))
            self.assertAlmostEqual(x('saldo'), x('rente_pflege')+sum(map(x, FELDER_BW)), places=5)
            self.assertAlmostEqual(x('saldo'), x('vor_finanzierung')+x('finanzierung'), places=5)
            for a in (67, 80):
                self.assertEqual(bool(r['reform'+str(a)]), g+a > START)
            if g+ERBALTER > START:
                gewichte = zweige(g, ERBALTER, BAENDER.index(band), 'basis')
                self.assertAlmostEqual(sum(q*x('erbe_'+str(b)) for b, q in gewichte), x('saldo'), places=5)
            else:
                self.assertFalse(r['erbe_0'])
                self.assertEqual(x('erbschaft'), 0)
            if p == 'referenz':
                self.assertTrue(all(x(k) == 0 for k in (*FELDER_BW, 'saldo', *PROBEN[1:])))
            if p not in ('bsw', 'linke'):
                self.assertEqual(x('abgabe'), 0)

    def test_feinere_stichprobe(self):
        zellen = lesen('ergebnisse/stuetzprobe')
        self.assertEqual(len(zellen), len(PARTEIEN)*len(GEBURTEN)*len(P))
        for z in zellen:
            r = self.s[z['partei'], int(z['geburt']), z['band']]
            self.assertEqual(float(z['haupt']), float(r['saldo']))
            self.assertAlmostEqual(float(z['haupt'])+float(z['abstand']), float(z['fein']), places=5)
            self.assertEqual(int(z['wechsel']), int(float(z['haupt'])*float(z['fein']) < 0))

    def test_tabellen_im_bericht(self):
        from forschung.simulation.alter.basis import ORT
        text = (ORT/'Lebenskonten.md').read_text(encoding='utf-8')
        for p, name in PARTEIEN.items():
            def pruefe(werte):
                zeile = ' | '.join(format(round(x), ',d').replace(',', '.') for x in werte)
                self.assertIn('| '+name+' | '+zeile+' |', text)
            def wert(i, k='saldo', g=1990):
                return float(self.s[p, g, BAENDER[i]][k])
            pruefe([wert(i) for i in range(6)]+[sum(q*wert(i) for i, q in enumerate(P))])
            pruefe([wert(i, g=g) for g in (1960, 1980, 2000, 2025) for i in (0, 5)])
            pruefe([wert(i, k) for k in ('vor_finanzierung', 'kopf', 'zins0', 'zins4') for i in (0, 5)])
            pruefe([wert(i, 'erbe_'+str(b)) for i in (0, 5) for b in FAELLE])
            pruefe([erbe(p, 600000)['Steuerschuld']/100, erbe(p, 5000000, True)['Steuerschuld']/100])
            pruefe([wert(i, 'reform67')-wert(i, 'referenz67') for i in (0, 2, 5)]+
                   [wert(5, k) for k in ('ertrag', 'kapitalfolge', 'abgabe')])
            pruefe([wert(i)-wert(i, k) for i in (0, 5) for k in ('ohne_erbe', 'ohne_sparen')])
