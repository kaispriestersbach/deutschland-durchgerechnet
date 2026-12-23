"""Verbindung zwischen den Zusatzbuchungen aus #80 und den Lebenssalden aus #82."""
import json
import tempfile
import unittest
from collections import defaultdict
from pathlib import Path

from forschung.simulation.alter.basis import ORT, lesen
from forschung.simulation.alter.finanzansicht import GRUPPEN, schreiben
from forschung.simulation.alter.finanzstabilitaet import vergleich
from forschung.simulation.alter.gegenfinanzierung import (
    BAENDER, FELDER, GEBURTEN, P, SPALTEN, STICHTAGE, Teilkredit, stabil)
from forschung.simulation.alter.jahrgaenge import personen
from forschung.simulation.alter.kapitalpfad import PUNKTE, jahr
from forschung.simulation.alter.restfinanzierung import (
    FTT, PARTEIEN, anschluss, deckungsweg, schluesseljahr)


class Anschluss(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = anschluss()

    def test_quelle_und_hochlauf(self):
        self.assertEqual(len(self.daten), 28)
        self.assertEqual(len({r['regel'] for rows in self.daten.values() for r in rows}), 8)
        for j in range(2026, 2030):
            q = (j-2025)/4
            for p, soll in [('afd', .02998+.42075*q), ('union', 1.975028*.06*q),
                            ('fdp', 1.478763*.06*q), *((p, 1.75567) for p in FTT)]:
                betrag = sum(float(r['oeffentlich']) for r in self.daten[p, j])
                self.assertAlmostEqual(betrag, soll, places=5)

    def test_haushaltslast_oder_extern(self):
        null = (0.,)*len(PUNKTE)
        zellen = [(40, i, 1986, personen(2026)[40]*P[i], 1., 40000., 0.,
                   (0.,)*5, 0., null, {2: (null, null)}) for i in (0, 5)]
        for p, weiter, betrag in [('union', False, .029625), ('afd', False, .135168),
                                  ('bsw', True, 1.75567), ('bsw', False, 1.75567),
                                  ('gruene', False, 0.)]:
            neu, extern = deckungsweg(p, self.daten, weiter)(2026, zellen)
            privat = -sum(z[3]*sum(z[7]) for z in neu)/1000
            self.assertAlmostEqual(privat+extern, betrag)
            self.assertAlmostEqual(privat, betrag if weiter or p == 'union' else 0.)
            if weiter:
                self.assertGreater(abs(neu[1][7][-1]), 100*abs(neu[0][7][-1]))
            kredit = Teilkredit()
            konto = defaultdict(lambda: defaultdict(float))
            _, z = jahr(p, 'halb', 2026, 1., neu, {}, konto, None, kredit=kredit, extern=extern)
            self.assertAlmostEqual(z['umlage_mrd'], -betrag/2)
            self.assertAlmostEqual(kredit.rest, -betrag/2)
            saldo = sum(z[3]*konto[z[2], z[1]]['zusatz'] for z in neu)/1000
            self.assertAlmostEqual(saldo, betrag/2-privat)

    def test_konten_und_auslauf(self):
        basis = {schluesseljahr(r): r for r in lesen('ergebnisse/gegenkonten')}
        for name, parteien in [('rest', PARTEIEN), ('weitergabe', FTT)]:
            zeilen = lesen('ergebnisse/'+name+'konten')
            self.assertEqual(len(zeilen), len(parteien)*4*16*len(STICHTAGE))
            self.assertEqual(len(zeilen), len({schluesseljahr(r) for r in zeilen}))
            for r in zeilen:
                alt = basis[schluesseljahr(r)]
                for k in ('primaer82', 'privat82', 'firma82', 'schuld82'):
                    self.assertEqual(r[k], alt[k])
                p, j = r['partei'], int(r['jahr'])
                self.assertIn(p, parteien)
                bis = dict(zip(SPALTEN, (2029, 2033, 2045, 2220)))[r['dauer']]
                regeln = self.daten[p, min(j, 2029)] if j <= bis else []
                self.assertEqual(set(r['regeln'].split('|'))-{''}, {z['regel'] for z in regeln})
                self.assertEqual(float(r['ohne80']), float(alt['luecke81']))
                delta = float(r['differenz'])
                self.assertAlmostEqual(delta, float(r['ohne80'])-float(r['luecke81']), places=5)
                self.assertAlmostEqual(delta+sum(float(r[k]) for k in
                                       ('betriebe', 'haushalte', 'ausland')), 0., places=5)
                for k in ('betriebe', 'ausland'):
                    soll = 0. if name == 'weitergabe' else sum(float(z[k]) for z in regeln)
                    self.assertAlmostEqual(float(r[k]), soll)
                if j == 2026 and p != 'gruene':
                    self.assertAlmostEqual(delta, sum(float(z['oeffentlich']) for z in regeln), places=5)
                if j == 2026 and r['steuer'] == 'halb':
                    self.assertAlmostEqual(float(r['schuld81']), float(r['luecke81'])/2, places=5)
                if r['steuer'] != 'halb':
                    self.assertEqual(r['luecke81'], r['umlage81'])
                if j >= 2100:
                    self.assertEqual(float(r['schuld81']), 0.)

    def test_salden_und_klassifikation(self):
        for name, parteien in [('rest', PARTEIEN), ('weitergabe', FTT)]:
            zeilen = lesen('ergebnisse/'+name+'finanzierung')
            gruppen = defaultdict(dict)
            for r in zeilen:
                p, g, d, b = r['partei'], int(r['geburt']), r['dauer'], r['band']
                self.assertNotIn(d, gruppen[p, g, b])
                gruppen[p, g, b][d] = r
                self.assertEqual(r['alle'], stabil([float(r[k]) for k in FELDER]))
            self.assertEqual(len(zeilen), len(parteien)*len(GEBURTEN)*4*len(GRUPPEN))
            gesamt = lesen('ergebnisse/'+name+'stabilitaet')
            self.assertEqual(len(gesamt), len(gruppen))
            for z in gesamt:
                lauf = gruppen[z['partei'], int(z['geburt']), z['band']]
                for k, v in vergleich(lauf).items():
                    if isinstance(v, float):
                        self.assertAlmostEqual(float(z[k]), v, places=5)
                    else:
                        self.assertEqual(z[k], str(v))
            for p in parteien:
                for g in GEBURTEN:
                    for d in SPALTEN:
                        r = [gruppen[p, g, b][d] for b in GRUPPEN]
                        for k in FELDER:
                            y = [float(z[k]) for z in r]
                            self.assertAlmostEqual(y[5]-y[0], y[7], places=5)
                            self.assertAlmostEqual(sum(q*x for q, x in zip(P, y)), y[6], places=5)

    def test_ansicht(self):
        with tempfile.TemporaryDirectory() as tmp:
            schreiben(Path(tmp), mit_deckung=True)
            html = (Path(tmp)/'index.html').read_text(encoding='utf-8')
        daten = json.loads(html.split('const daten=')[1].split(';\n')[0])
        self.assertEqual(set(daten['bedarf']), set(PARTEIEN))
        self.assertEqual(set(daten['rest']), set(daten['salden']))
        self.assertEqual(set(daten['weitergabe']), {k for k in daten['rest'] if k.split('/')[0] in FTT})
        for name in ('rest', 'weitergabe'):
            for z in lesen('ergebnisse/'+name+'finanzierung'):
                if z['geburt'] == '1990':
                    key = '/'.join(z[k] for k in ('partei', 'geburt', 'dauer', 'band'))
                    self.assertEqual(daten[name][key], [float(z[k]) for k in FELDER])

    def test_paarung(self):
        from forschung.simulation.alter.restvergleich import index, wechsel
        self.assertEqual(wechsel([-1., 0., 1., 1.], [1., -1., -.005, -1.]), 2)
        alt, neu, probe = (index(k) for k in ('gegen', 'rest', 'weitergabe'))
        zeilen = lesen('ergebnisse/restvergleich')
        self.assertEqual(len(zeilen), len(neu)*5)
        for z in zeilen:
            key = z['partei'], int(z['geburt']), z['band']
            if z['dauer'] != 'alle':
                continue
            def reihe(quelle):
                return [x for d in SPALTEN for x in quelle[key][d]]
            a, b = reihe(alt), reihe(neu)
            c = reihe(probe) if key in probe else []
            self.assertEqual(z['vorher'], stabil(a))
            self.assertEqual(z['nachher'], stabil(b))
            self.assertEqual(z['durchgehend'], stabil(a+b+c))
            self.assertEqual(z['einschliesslich_weitergabe'], stabil(b+c))
            self.assertEqual(int(z['wechsel_durch_deckung']), wechsel(a, b))
            self.assertEqual(z['wechsel_durch_weitergabe'], str(wechsel(b, c)) if c else '')
            delta = [y-x for x, y in zip(a, b)]
            self.assertAlmostEqual(float(z['delta_min']), min(delta), places=5)
            self.assertAlmostEqual(float(z['delta_max']), max(delta), places=5)

    def test_bericht(self):
        text = (ORT/'Restfinanzierung.md').read_text(encoding='utf-8')
        daten = {(r['partei'], int(r['geburt']), r['band'], r['dauer']): r
                 for r in lesen('ergebnisse/restvergleich') if 1959 <= int(r['geburt']) <= 2005}
        alt = {(z['partei'], z['band']): z for z in lesen('ergebnisse/gegenfinanzierung')
               if z['dauer'] == 'vier' and z['geburt'] == '1990'}
        neu = {(z['partei'], z['band']): z for z in lesen('ergebnisse/restfinanzierung')
               if z['dauer'] == 'vier' and z['geburt'] == '1990'}
        haushalt = {z['partei']: z for z in lesen('ergebnisse/restkonten')
                    if z['dauer'] == 'vier' and z['jahr'] == '2026'
                    and z['steuer'] == 'netto' and z['sozial'] == 'mix'}
        abstand = 'Oben minus unten'
        for p, name in PARTEIEN.items():
            def anzahl(b, zustand, feld='nachher', alle=False):
                return sum(z[feld] == zustand for (a, _, band, d), z in daten.items()
                           if a == p and band in b and (d == 'alle') == alle)

            def zeile(werte):
                zahlen = [format(round(x), ',d').replace(',', '.').replace('-', '−') for x in werte]
                self.assertIn('| '+' | '.join([name]+zahlen)+' |', text)

            zeile([anzahl([abstand], 'wechsel', 'vorher')]+
                  [anzahl([abstand], k) for k in ('wechsel', 'minus', 'plus')]+
                  [anzahl([abstand], 'minus', alle=True)])
            zeile([anzahl(BAENDER, k) for k in ('plus', 'minus', 'wechsel')]+
                  [anzahl([BAENDER[0]], 'plus', alle=True), anzahl([BAENDER[-1]], 'minus', alle=True)])
            zeile([float(neu[p, b]['netto_mix']) for b in (BAENDER[0], BAENDER[-1])]+
                  [float(alt[p, abstand]['netto_mix']), float(neu[p, abstand]['netto_mix']),
                   float(neu[p, abstand]['frei_mix'])])
            zahlen = [format(float(haushalt[p][k]), '.3f').replace('.', ',').replace('-', '−')
                      for k in ('ohne80', 'differenz', 'luecke81', 'primaer82')]
            self.assertIn('| '+' | '.join(zahlen)+' |', text)
        self.assertAlmostEqual(float(haushalt['gruene']['differenz']), 9.474796)
        abstaende = [z for (p, g, b, d), z in daten.items() if b == abstand and d == 'alle']
        self.assertEqual(sum(r['durchgehend'] == 'minus' for r in abstaende), 136)
        for b, kipp, deckung, weitergabe in [([abstand], 726, 14, 100), (BAENDER, 4369, 2293, 346)]:
            auswahl = [z for (_, _, band, d), z in daten.items() if band in b and d != 'alle']
            self.assertEqual(sum(z['einschliesslich_weitergabe'] == 'wechsel' for z in auswahl), kipp)
            self.assertEqual(sum(int(z['wechsel_durch_deckung']) for z in auswahl), deckung)
            self.assertEqual(sum(int(z['wechsel_durch_weitergabe'] or 0) for z in auswahl), weitergabe)
        for g, d in ((1960, 'zwanzig'), (1961, 'dauerhaft')):
            z = daten['spd', g, abstand, d]
            self.assertEqual((z['nachher'], z['weitergabe']), ('plus', 'minus'))
