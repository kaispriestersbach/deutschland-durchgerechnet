"""Brücke von Investitionsjahren zu Einkommen, Finanzierung und Lebensbudget."""
import json
from pathlib import Path
import tempfile
import unittest

from forschung.simulation.alter.ausgabenpfad import quellen
from forschung.simulation.alter.basis import lesen
from forschung.simulation.alter.gegenfinanzierung import (
    BAENDER, FELDER, GEBURTEN, P, SPALTEN, STICHTAGE, stabil)
from forschung.simulation.alter.investansicht import schreiben
from forschung.simulation.alter.investition import (
    FAELLE, IMPULSE, JAHRE, POSTEN, einsatz, pfad, wirkung)
from forschung.simulation.alter.investitionspfad import KANAELE, PARTEIEN
from forschung.simulation.alter.investvergleich import finanzierung, index, vergleich
from forschung.simulation.alter.jahrgaenge import ARBEIT, personen
from forschung.simulation.alter.lebensbudget import GRUPPEN
from forschung.simulation.alter.restfinanzierung import schluesseljahr


class Jahr(unittest.TestCase):
    def test_programmstellen(self):
        alle = {z['ID']: z['Programm'] for z in lesen('../../programmauftrag/r0/regeln')}
        reg = lesen('investregister')
        paare = {(r['partei'], r['bereich']) for r in reg}
        self.assertEqual(len(paare), len(reg))
        for p in PARTEIEN:
            for feld in ('Bildung', 'Wohnen', 'Infrastruktur'):
                self.assertIn((p, feld), paare)
        for z in reg:
            for k in z['regeln'].split():
                self.assertEqual(alle[k], z['partei'])
        quelle = quellen('ansatz')[0]
        for p in PARTEIEN:
            posten = [k for r in reg if r['partei'] == p for k in r['posten'].split()]
            self.assertCountEqual(posten, set(quelle[p, 2026]) & set(POSTEN))
            for j in range(2026, 2030):
                r = einsatz(p, j, 2029)
                for k in posten:
                    self.assertEqual(r[k], float(quelle[p, j][k]['brutto']))
            self.assertFalse(any(einsatz(p, 2030, 2029).values()))

    def test_zeitliche_zuordnung(self):
        for fall in IMPULSE:
            z = {r['jahr']: r for r in pfad('afd', 2029, fall)}
            self.assertEqual(sum(r['zusatz'] for r in z.values()), 1)
            self.assertEqual(wirkung(z[2026], fall)[1]['staat'], -1)
            if fall == 'wohnimpuls':
                self.assertEqual(z[2028]['wohnungen'], 0)
                self.assertEqual(z[2029]['wohnungen'], 7000)
                self.assertAlmostEqual(z[2058]['miete'], .00504)
                self.assertEqual(z[2059]['wohnungen'], 0)
            if fall == 'schulimpuls':
                self.assertEqual(z[2028]['schulbau'], 0)
                self.assertEqual(z[2029]['schulbau'], .7)
                self.assertEqual(z[2054]['schulbau'], 0)
                self.assertEqual(z[2031]['lohnquote'][0], 0)
                self.assertGreater(z[2032]['lohnquote'][0], 0)
                self.assertEqual(z[2032]['lohnquote'][1], 0)
                self.assertFalse(any(z[2114]['lohnquote']))
            if fall == 'bauimpuls':
                self.assertEqual(z[2029]['produkt'], 0)
                self.assertAlmostEqual(z[2030]['produkt'], .042)
                self.assertAlmostEqual(z[2031]['produkt'], .042*.97)

    def test_vorschule_und_forschung(self):
        for p, jahr in [('fdp', 2041), ('bsw', 2041)]:
            z = {r['jahr']: r for r in pfad(p, 2026, 'mittel')}
            self.assertGreater(z[jahr]['lohnquote'][0], 0)
            self.assertEqual(z[2042]['lohnquote'][0] > 0, p == 'fdp')
        self.assertFalse(z[2031]['wissenskapital'])
        self.assertAlmostEqual(z[2032]['wissenskapital'], .7*2.240757)
        self.assertEqual(wirkung(z[2050], 'mittel')[0][67, 0][1:], (0., 0., 0.))

    def test_gesamtwirkung(self):
        for fall in FAELLE:
            z = {r['jahr']: r for r in pfad('linke', 2220, fall)}
            for j in (2026, 2035, 2045, 2070, 2220):
                r = z[j]
                w, a = wirkung(r, fall)
                self.assertAlmostEqual(a['staat'], .4*a['brutto']+.2*r['miete']-r['betrieb'])
                self.assertAlmostEqual(a['privat'], .6*a['brutto']+.8*r['miete'])
                self.assertGreaterEqual(w[50, 0][0], w[50, 5][0])
                self.assertFalse(any(w[67, 5][1:]))
            if fall == 'mittel':
                self.assertAlmostEqual(z[2045]['wohnungen'], 1963500)
            if fall == 'schwach':
                self.assertEqual(a['brutto'], 0.)
                self.assertLess(a['staat'], 0.)


class Ergebnisse(unittest.TestCase):
    def test_konten(self):
        alt = {schluesseljahr(r): r for r in lesen('ergebnisse/ausgabenkonten')}
        neu = lesen('ergebnisse/investkonten')
        self.assertEqual(len(neu), (7*4*18+7*3)*len(STICHTAGE))
        self.assertEqual(len({(r['fall'], schluesseljahr(r)) for r in neu}), len(neu))
        for r in neu:
            a = alt[schluesseljahr(r)]
            for k in ('primaer82', 'privat82', 'firma82', 'schuld82'):
                self.assertEqual(r[k], a[k])
            if r['jahr'] == '2026':
                self.assertAlmostEqual(float(r['luecke81'])-float(a['luecke81']),
                                       float(r['fall'] in IMPULSE), places=5)
            if int(r['jahr']) >= 2100:
                self.assertEqual(float(r['schuld81']), 0.)
            if r['steuer'] != 'halb':
                self.assertEqual(r['umlage81'], r['luecke81'])

    def test_jahresanschluss(self):
        # Exakter Vergleich gegen die Jahresrechnung aus #80 und #84, auch
        # nach Ende des Programms. Der Zuschuss ist keine zweite Bauausgabe.
        vorher = {(r['partei'], int(r['jahr'])): float(r['mehr'])
                  for r in lesen('ergebnisse/ausgabenjahre')}
        daten = lesen('ergebnisse/investjahre')
        self.assertEqual(len({(r['partei'], r['dauer'], r['fall'], r['jahr']) for r in daten}),
                         len(daten))
        for r in daten:
            j, p, d, fall = int(r['jahr']), r['partei'], r['dauer'], r['fall']
            ende = dict(zip(SPALTEN, (2029, 2033, 2045, 2220)))[d]
            basis = sum(float(r[k]) for k in POSTEN) - .4*float(r['lehre'])
            self.assertLessEqual(basis, vorher[p, j]+float(r['zusatz'])+1e-5)
            if j > ende:
                self.assertEqual(basis, 0)
            if fall in IMPULSE:
                self.assertEqual(d, 'vier')
            self.assertEqual(float(r['zusatz']), float(fall in IMPULSE and j == 2026))
            self.assertAlmostEqual(float(r['brutto']), float(r['bildungslohn'])+
                                   .6*(float(r['produkt'])+float(r['forschungsertrag'])), places=5)
            self.assertAlmostEqual(float(r['staat']), .4*float(r['brutto'])+.2*float(r['miete'])
                                   -float(r['betrieb'])-float(r['zusatz']), places=5)
            self.assertGreaterEqual(float(r['maximum']), 0.)
            self.assertLessEqual(float(r['maximum']), .05)

    def test_lebenssaldo(self):
        daten = index('investsalden')
        geld = index('ausgabengeld')
        kosten = index('lebensbudget')
        for key, r in daten.items():
            p, g, b, d = key
            if g <= 2006:
                self.assertEqual(float(r['bildung']), 0.)
            if p != 'linke':
                self.assertEqual(float(r['miete']), 0.)
            if p == 'afd':
                for f in FELDER:
                    self.assertEqual(r[f], geld[key][f])
            for f in IMPULSE:
                self.assertEqual(bool(r[f]), d == 'vier')
            self.assertAlmostEqual(float(r['vorher']), float(geld[key]['netto_mix'])+
                                   float(kosten[key]['erspart']), places=5)
            self.assertAlmostEqual(float(r['netto_mix'])-float(r['vorher']),
                                   sum(float(r[k]) for k in (*KANAELE, 'folge')), places=5)
            if b == 'Mittel':
                for f in (*FELDER, *KANAELE, 'schwach', 'stark', 'folge'):
                    v = [float(daten[p, g, k, d][f]) for k in BAENDER]
                    self.assertAlmostEqual(sum(q*x for q, x in zip(P, v)), float(r[f]), places=5)
                    self.assertAlmostEqual(v[-1]-v[0], float(daten[p, g, GRUPPEN[-1], d][f]), places=5)

    def test_robustheit(self):
        z = lesen('ergebnisse/investvergleich')
        self.assertEqual(len(z), len(GEBURTEN)*7*5*len(GRUPPEN))
        alt = {(r['partei'], r['geburt'], r['dauer'], r['band']): r['budget']
               for r in lesen('ergebnisse/budgetvergleich')}
        for r, neu in zip(z, vergleich()):
            self.assertEqual(r['vorher'], alt[r['partei'], r['geburt'], r['dauer'], r['band']])
            for k, x in neu.items():
                if isinstance(x, float):
                    self.assertAlmostEqual(float(r[k]), x, places=5)
                else:
                    self.assertEqual(r[k], str(x))
            self.assertEqual(r['robust'], stabil([float(r['minimum']), float(r['maximum'])]))

    def test_bericht(self):
        alle = [r for r in lesen('ergebnisse/investvergleich') if r['dauer'] == 'alle']
        for alter, unten, wechsel, gross in [
                (range(1959, 2006), [0, 0, 0, 0, 47, 47, 44], 486, 3),
                (range(2007, 2027), [0, 10, 0, 0, 20, 3, 20], 4442, 328)]:
            z = [r for r in alle if int(r['geburt']) in alter]
            self.assertEqual([sum(r['partei'] == p and r['band'] == GRUPPEN[-1] and
                                  r['robust'] == 'minus' for r in z) for p in PARTEIEN], unten)
            for k, soll in [('wechsel', wechsel), ('gross', gross)]:
                self.assertEqual(sum(int(r[k]) for r in z if r['band'] in BAENDER), soll)
        salden = index('investsalden')
        r = salden['linke', 2021, 'Mittel', 'vier']
        self.assertEqual([round(float(r[k])) for k in ('vorher', 'netto_mix', 'schwach', 'stark')],
                         [-2044, -1094, -2164, 925])
        self.assertEqual(round(float(salden['linke', 2021, GRUPPEN[-1], 'vier']['netto_lohn'])), 446)

    def test_bilanz(self):
        z = lesen('ergebnisse/investbilanz')
        self.assertEqual(len(z), 7*4*3)
        self.assertEqual(len(lesen('ergebnisse/investjahre')), 7*15*len(JAHRE))
        for a, b in zip(z, finanzierung()):
            for k in ('kosten', 'staat', 'privat', 'rest'):
                self.assertAlmostEqual(float(a[k]), b[k], places=5)
            self.assertAlmostEqual(float(a['kosten'])-float(a['staat']), float(a['rest']), places=5)
            self.assertEqual(bool(a['anteil_prozent']), a['partei'] != 'afd')

    def test_unabhaengige_summen(self):
        # Ohne Verteilung auf Vermögensränge aus dem Altersprofil nachrechnen.
        for r in lesen('ergebnisse/investbilanz'):
            ende = dict(zip(SPALTEN, (2029, 2033, 2045, 2220)))[r['dauer']]
            kosten = privat = staat = 0.
            for z in pfad(r['partei'], ende, r['fall']):
                j = z['jahr']
                q = 1.02**(2025-j)
                pop = personen(j)
                lern = sum(pop[a]*ARBEIT[a]*50.5*x for a, x in enumerate(z['lohnquote'], 20))
                arbeit = lern+.6*(z['produkt']+z['forschungsertrag'])
                staat += q*(.4*arbeit+.2*z['miete']-z['betrieb'])
                privat += q*(.6*arbeit+.8*z['miete'])
                kosten += q*(sum(z[k] for k in ('wohnen', 'sprache', 'bildung', 'digital',
                                                 'bau', 'forschung'))+.6*z['lehre'])
            for k, x in [('kosten', kosten), ('staat', staat), ('privat', privat)]:
                self.assertAlmostEqual(float(r[k]), x, delta=.0001)
            if kosten:
                self.assertLess(staat, kosten)

    def test_ansicht(self):
        with tempfile.TemporaryDirectory() as tmp:
            schreiben(Path(tmp))
            html = (Path(tmp)/'index.html').read_text(encoding='utf-8')
        daten = json.loads(html.split('const daten=')[1].split(';\n')[0])
        self.assertEqual(len(daten['salden']), len(GEBURTEN)*7*4*len(GRUPPEN))
        for k, v in daten['salden'].items():
            self.assertEqual(len(v), 42 if k.endswith('/vier') else 39)
            self.assertAlmostEqual(v[16]-v[0], sum(v[34:39]), places=5)
