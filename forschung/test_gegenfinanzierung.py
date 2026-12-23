"""Vergleich beider Finanzierungsblöcke bei vier Laufzeiten."""
import json
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

from forschung.simulation.alter.basis import ORT, REGELN, lesen
from forschung.simulation.alter.finanzansicht import GRUPPEN, schreiben
from forschung.simulation.alter.finanzstabilitaet import vergleich
from forschung.simulation.alter.gegenfinanzierung import (
    BAENDER, FELDER, GEBURTEN, P, SOZIAL, SPALTEN, STEUER, STICHTAGE, Teilkredit,
    sozialpfad, stabil)
from forschung.simulation.alter.jahrgaenge import JAHRE, personen, querschnitte
from forschung.simulation.alter.kapitalpfad import PUNKTE, jahr
from forschung.simulation.alter.vermoegen import stroeme
from forschung.simulation.steuer.vergleich import PARTEIEN


class Finanzwege(unittest.TestCase):
    def test_kredit_und_guthaben(self):
        for luecke in (10., -10., 0.):
            konto = Teilkredit()
            for j in JAHRE:
                anfang = konto.rest
                neu = luecke if j == 2026 else 0.
                zahlung = konto(j, neu)
                self.assertAlmostEqual(anfang*1.01+neu-zahlung, konto.rest)
                if j == 2026:
                    self.assertAlmostEqual(zahlung, luecke/2)
                if j == 2070:
                    schuld = .5*luecke*1.005**44
                    self.assertAlmostEqual(konto.rest, schuld)
                if j == 2071:
                    self.assertAlmostEqual(zahlung, schuld*(1/30+.01))
                if j >= 2100:
                    self.assertEqual(konto.rest, 0.)

    def test_freibetrag_und_kopf(self):
        # Zwei gleich große Zellen, jede erhält 1.000 Euro. Nur die obere liegt über
        # dem mit den Löhnen verdoppelten Freibetrag von dann 30.000 Euro.
        null = (0.,)*len(PUNKTE)
        masse = personen(2026)[40]*P[0]
        zellen = [(40, i, 1986, masse, 1., netto, 0., (1000., 0., 0., 0., 0.), 0.,
                   null, {2: (null, null)}) for i, netto in enumerate((25000., 75000.))]
        for weg, unten in (('kopf', 0.), ('netto', 500.), ('frei', 1000.)):
            konto = defaultdict(lambda: defaultdict(float))
            jahr('referenz', weg, 2026, 2., zellen, {}, konto, None)
            self.assertAlmostEqual(konto[1986, 0]['zusatz'], unten)
            self.assertAlmostEqual(konto[1986, 1]['zusatz'], -unten)

    def test_sozialkonto_mit_arbeitgebern(self):
        schnitte = list(querschnitte('bsw'))
        for weg in SOZIAL:
            rest = 0.
            for d in sozialpfad('bsw', schnitte, weg):
                soll = rest*1.01+d['primaer']-d['privat82']-d['firma82']
                self.assertAlmostEqual(d['rest82'], soll)
                rest = d['rest82']
                if d['jahr'] <= 2070:
                    if weg == 'kredit':
                        self.assertEqual(d['privat82'], 0.)
                    if weg == 'lohn':
                        self.assertAlmostEqual(d['privat82']*.9, d['firma82'])
                    if weg in ('umlage', 'kredit'):
                        self.assertEqual(d['firma82'], 0.)
                if d['jahr'] >= 2100:
                    self.assertEqual(rest, 0.)

    def test_soziallast_nach_alter(self):
        # Die aggregierte private Deckung einschließlich Tilgung muss im Haushalt ankommen.
        from forschung.simulation.alter.auslauf import befristet
        from forschung.simulation.alter.generationen import schuldendienst
        schnitte = list(befristet('linke', 2033))
        for weg in SOZIAL:
            plan = {}
            for d in sozialpfad('linke', schnitte, weg):
                j = d['jahr']
                if j == 2070:
                    plan = {r['jahr']: r['dienst'] for r in schuldendienst('linke', 'basis', d['rest82'])}
                if j in STICHTAGE:
                    last = sum(x for a in range(len(personen(j)))
                               for k, _, x in stroeme('linke', d, a, plan.get(j, 0.))
                               if k in ('laufend', 'schuldendienst'))
                    self.assertAlmostEqual(last, d['privat82'])

    def test_wechselseitige_abhaengigkeit(self):
        # Nur die Kombination beider Änderungen kippt. Einzelfaktoren im
        # bisherigen Hauptlauf allein reichen dann für die Diagnose nicht aus.
        data = {d: dict.fromkeys(FELDER, 3000.) for d in SPALTEN}
        data['vier']['kopf_lohn'] = -2000.
        z = vergleich(data)
        self.assertEqual((z['haupt'], z['gemeinsam'], z['ohne_kopf']), ('plus', 'wechsel', 'plus'))
        self.assertEqual((z['wechsel81'], z['wechsel82']), (1, 1))
        self.assertEqual((z['spanne81'], z['spanne82']), (5000., 5000.))
        self.assertEqual(z['geringster'], 'vier_kopf_lohn')


class FinanzErgebnisse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = {(z['partei'], int(z['geburt']), z['band'], z['dauer']): z
                 for z in lesen('ergebnisse/gegenfinanzierung')}
        cls.g = {(z['partei'], int(z['geburt']), z['band']): z
                 for z in lesen('ergebnisse/finanzstabilitaet')}

    def test_anschluss(self):
        self.assertEqual(len(self.s), len(REGELN)*len(GEBURTEN)*len(GRUPPEN)*4)
        self.assertEqual(len(self.g), len(self.s)//4)
        for z in lesen('ergebnisse/laufzeiten'):
            key = z['partei'], int(z['geburt']), z['band']
            self.assertEqual(self.g[key]['haupt'], z['richtung'])
            for d in SPALTEN:
                self.assertAlmostEqual(float(self.s[key+(d,)]['netto_mix']), float(z[d]), places=5)
        for z in lesen('ergebnisse/lebenskonten'):
            r = self.s[z['partei'], int(z['geburt']), z['band'], 'dauerhaft']
            self.assertAlmostEqual(float(r['kopf_mix']), float(z['kopf']), places=5)

    def test_mittel_abstand_und_richtung(self):
        for (p, g, b, d), z in self.s.items():
            alle = [float(z[f]) for f in FELDER]
            if p == 'referenz':
                self.assertEqual(alle, [0.]*16)
            self.assertEqual(stabil(alle), z['alle'])
            self.assertEqual(stabil(alle, 1000), z['ab_1000'])
            self.assertEqual(stabil(alle[::4]), z['nur_steuer'])
            self.assertEqual(stabil(alle[:4]), z['nur_sozial'])
            self.assertAlmostEqual(max(alle)-min(alle), float(z['spannweite']), places=5)
            if b == 'Mittel':
                for f in FELDER:
                    x = [float(self.s[p, g, band, d][f]) for band in BAENDER]
                    self.assertAlmostEqual(sum(q*y for q, y in zip(P, x)), float(z[f]), places=5)
                    self.assertAlmostEqual(x[-1]-x[0], float(self.s[p, g, GRUPPEN[-1], d][f]), places=5)
        for (p, g, b), z in self.g.items():
            alle = [float(self.s[p, g, b, d][f]) for d in SPALTEN for f in FELDER]
            self.assertEqual(stabil(alle), z['gemeinsam'])
            self.assertEqual(stabil(alle, 1000), z['ab_1000'])
            self.assertEqual((min(alle), max(alle)), (float(z['minimum']), float(z['maximum'])))

    def test_haushaltsabschluss(self):
        daten = lesen('ergebnisse/gegenkonten')
        index = {(z['partei'], z['dauer'], z['steuer'], z['sozial'], int(z['jahr'])): z for z in daten}
        self.assertEqual(len(index), len(STICHTAGE)*len(REGELN)*len(SPALTEN)*len(FELDER))
        self.assertEqual(len(index), len(daten))
        for (p, d, a, b, j), z in index.items():
            for k in ('primaer82', 'privat82', 'firma82', 'schuld82'):
                self.assertEqual(z[k], index[p, d, 'netto', b, j][k])
            if a != 'halb':
                self.assertEqual(float(z['schuld81']), 0.)
                self.assertEqual(z['luecke81'], z['umlage81'])
            if j >= 2100:
                self.assertEqual(float(z['schuld81']), 0.)
                self.assertEqual(float(z['schuld82']), 0.)
            if j in (2026, 2071, 2101):
                vor = index.get((p, d, a, b, j-1), {})
                for nr, post, last in [('81', 'luecke81', ['umlage81']),
                                       ('82', 'primaer82', ['privat82', 'firma82'])]:
                    anfang = float(vor.get('schuld'+nr, 0.))
                    soll = anfang*1.01+float(z[post])-sum(float(z[k]) for k in last)
                    self.assertAlmostEqual(soll, float(z['schuld'+nr]), places=5)

    def test_ansicht(self):
        with tempfile.TemporaryDirectory() as tmp:
            schreiben(Path(tmp))
            html = (Path(tmp)/'index.html').read_text(encoding='utf-8')
        self.assertNotIn('__DATEN__', html)
        self.assertNotIn('https://', html)
        daten = json.loads(html.split('const daten=')[1].split(';\n')[0])
        self.assertEqual(len(daten['salden']), len(PARTEIEN)*len(GEBURTEN)*4*len(GRUPPEN))
        for p in PARTEIEN:
            for d in SPALTEN:
                for b in GRUPPEN:
                    self.assertEqual(daten['salden']['/'.join((p, '1990', d, b))],
                                     [float(self.s[p, 1990, b, d][f]) for f in FELDER])

    def test_tabellen_und_kernbefund(self):
        text = (ORT/'Gegenfinanzierung.md').read_text(encoding='utf-8')
        for p, name in PARTEIEN.items():
            def pruefe(werte):
                zeile = ' | '.join(format(round(x), ',d').replace(',', '.') for x in werte)
                self.assertIn('| '+name+' | '+zeile+' |', text)
            def anzahl(b, feld, art='wechsel'):
                return sum(self.s[p, g, band, d][feld] == art
                           for g in range(1959, 2006) for d in SPALTEN for band in b)
            def werte(band, felder, g=1990):
                return [float(self.s[p, g, band, 'vier'][k]) for k in felder]
            abstand = ('Oben minus unten',)
            pruefe([anzahl(abstand, 'alle', art) for art in ('minus', 'plus', 'wechsel')]+
                   [anzahl(abstand, k) for k in ('nur_steuer', 'nur_sozial')])
            pruefe(werte(abstand[0], FELDER[::4]+FELDER[1:4]))
            pruefe([f(werte(b, FELDER)) for b in (BAENDER[0], BAENDER[-1]) for f in (min, max)])
            pruefe([anzahl(BAENDER, 'alle', art) for art in ('plus', 'minus', 'wechsel')]+
                   [anzahl(BAENDER, 'ab_1000')])
            kredit = ('netto_mix', 'halb_mix', 'halb_kredit')
            pruefe(werte('Mittel', kredit)+werte('Mittel', kredit, 2060))
        zeilen = [z for (p, g, b, d), z in self.s.items()
                  if p in PARTEIEN and b == 'Oben minus unten' and 1959 <= g <= 2005]
        self.assertEqual(len(zeilen), 1316)
        self.assertEqual(sum(r['alle'] == 'wechsel' for r in zeilen), 721)
        self.assertEqual(sum(r['alle'] == 'wechsel' and 'wechsel' not in
                             (r['nur_steuer'], r['nur_sozial']) for r in zeilen), 98)
        gruppen = [z for (p, g, b), z in self.g.items()
                   if p in PARTEIEN and b == 'Oben minus unten' and 1959 <= g <= 2005]
        self.assertEqual(sum(r['gemeinsam'] == 'minus' for r in gruppen), 138)
