"""Gegenrechnung des Arbeitgeberanteils und der im Zeitraum erworbenen Rechte."""
import unittest

from forschung.simulation.alter.ansprueche import (
    ENDE, GRUPPEN, MAXALTER, dienst, eingang, jahrespfad, rechte, ueberleben, wert,
)
from forschung.simulation.alter.basis import ALTER, LEBEN, ORT, REGELN, Probe, differenz, referenz
from forschung.simulation.alter.konsolidierung import Annahme, barwert, restrechte, vergleich


class Versorgung(unittest.TestCase):
    def test_quellen(self):
        self.assertAlmostEqual(sum(ALTER[2, ENDE]), 74.692)
        self.assertEqual(len(LEBEN), MAXALTER+1)
        self.assertAlmostEqual(LEBEN[0], 100000)
        self.assertAlmostEqual(LEBEN[100], (1992.824313+635.329029)/2)
        self.assertTrue(all(b < a for a, b in zip(LEBEN, LEBEN[1:])))
        self.assertAlmostEqual(ueberleben(25, 67)*ueberleben(67, 87), ueberleben(25, 87))
        self.assertEqual(ueberleben(67, 111), 0)

    def test_wanderung(self):
        for name in REGELN:
            for z in jahrespfad(name, Probe()):
                j = z['jahr']
                delta, jobs, lohn = differenz(name, j, Probe())
                self.assertAlmostEqual(sum(delta)+sum(ALTER[2, j]), z['einwohner'])
                self.assertAlmostEqual(sum(jobs), z['migration_jobs'])
                self.assertFalse(any(lohn[67:]))
                self.assertFalse(any(jobs[67:]))

    def test_beitraege_und_punkte(self):
        for name in REGELN:
            t = Probe()
            pfad, basis, _ = rechte(name, t, 1., 2045)
            for z, ref in zip(pfad, basis):
                j = z['jahr']
                r = referenz(j)
                punkte = sum(x[-1] for x in eingang(j, name, z, ref, t))
                # Zugang und Auszahlung des Arbeitgeberanteils sind eigene Kanäle.
                diff = z['rv_beitraege']-ref['rv_beitraege']+z['ag_auszahlung']
                self.assertAlmostEqual(diff, (punkte+.85*z['frueh_jobs'])*r['lohn']/1000*r['satz'])

    def test_einzeljahr(self):
        pop = ALTER[2, 2036]
        z = vergleich('spd')
        for r in z[:11]:
            self.assertEqual(r['rente_beamte'], 0)
        # 2037 bezieht nur der erste Jahrgang mit genau einem Beitragsjahr.
        jahrgang = 1.8*.10*pop[66]/sum(ALTER[2, 2025][25:67])
        self.assertAlmostEqual(z[11]['rente_beamte'],
                               jahrgang*ueberleben(66, 67)*1.1*wert(2037, 'spd', Probe()))
        neu = vergleich('spd', Annahme(pfad=Probe(nur_einstellungen=True)))
        self.assertTrue(all(r['rente_beamte'] == 0 for r in neu))
        self.assertGreater(barwert('spd', Annahme(pfad=Probe(nur_einstellungen=True)))['spaetere_anrechnung'], 0)

    def test_keine_doppelte_entlastung(self):
        for name in REGELN:
            for z in vergleich(name):
                self.assertAlmostEqual(z['entlastung'], z['referenzkosten']-z['kosten'])
                self.assertAlmostEqual(z['entlastung'], z['kassenentlastung']-z['arbeitgeber']
                                       -z['besoldungsausgleich']+z['anrechnung'])
                self.assertAlmostEqual(z['renten_neu'], sum(z['rente_'+k] for k in GRUPPEN))
                self.assertAlmostEqual(z['versorgung']+z['anrechnung'], sum(dienst(z['jahr'], 1.)))
                self.assertGreaterEqual(z['versorgung'], z['pension_alt']+z['hinterbliebene'])
                self.assertLessEqual(z['anrechnung'], z['rente_beamte']+1e-10)
                if name == 'referenz':
                    self.assertAlmostEqual(z['entlastung'], 0)

    def test_ueberleitung(self):
        for name in ('linke', 'bsw', 'spd', 'gruene'):
            voll = vergleich(name)
            ohne = vergleich(name, Annahme(pfad=Probe(beamte=False)))
            privat = vergleich(name, Annahme(ausgleich=0))
            zusatz = vergleich(name, Annahme(anrechnung=0))
            for z, o, p, a in zip(voll, ohne, privat, zusatz):
                self.assertEqual(o['ag_beamte']+o['rente_beamte']+o['anrechnung'], 0)
                self.assertAlmostEqual(z['pension_alt'], o['pension_alt'])
                self.assertAlmostEqual(p['entlastung']-z['entlastung'], z['ag_beamte'])
                self.assertAlmostEqual(z['entlastung']-a['entlastung'], z['anrechnung'])
                if not z['rente_beamte']:
                    self.assertAlmostEqual(z['entlastung'], o['entlastung'])

    def test_stichtag(self):
        for name in REGELN:
            for bis in (2045, 2070):
                b = barwert(name, bis=bis)
                jahre = vergleich(name, bis=bis)
                folge = list(restrechte(name, Annahme(), bis))
                self.assertEqual(jahre[-1]['jahr']+1, folge[0]['jahr'])
                self.assertLess(abs(folge[-1]['rest']), .00001)
                saldo = sum(z['entlastung']/1.02**i for i, z in enumerate(jahre, 1))
                kosten = sum(z['rest']/1.02**i for i, z in enumerate(folge, bis-2024))
                self.assertAlmostEqual(saldo-kosten, b['nach_restlast'])
                self.assertAlmostEqual(b['fondsbestand'], sum(z['fonds_ein']/1.02**i
                                       for i, z in enumerate(jahre, 1)))

    def test_zeitliche_abgrenzung(self):
        for name in ('gruene', 'spd'):
            self.assertGreater(vergleich(name, Annahme(ausgleich=0))[19]['entlastung'], 0)
            self.assertLess(vergleich(name)[19]['entlastung'], 0)
            self.assertLess(barwert(name, Annahme(ausgleich=0))['nach_restlast'], 0)
        self.assertGreater(barwert('union')['nach_restlast'], 0)
        self.assertLess(barwert('union', Annahme(zins=0))['nach_restlast'], 0)

    def test_tabellen(self):
        bericht = (ORT/'Langfrist.md').read_text(encoding='utf-8')
        for n, titel in dict(afd='AfD', bsw='BSW', union='CDU/CSU', fdp='FDP',
                             gruene='Grüne', linke='Linke', spd='SPD').items():
            pfad = vergleich(n)
            r = [pfad[19]['kassenentlastung']]+[pfad[i]['entlastung'] for i in (9, 19, 44)]
            zeile = ' | '.join(f'{v:+.1f}'.replace('.', ',') for v in r)
            self.assertIn(f'| {titel} | {zeile} |', bericht)
            b = barwert(n)
            zeile = ' | '.join(format(b[k], '.0f' if k == 'restlast' else '+.0f')
                                for k in ('kassen', 'zahlungsbilanz', 'restlast', 'nach_restlast'))
            self.assertIn(f'| {titel} | {zeile} |', bericht)
