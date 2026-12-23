"""Lebenszeitkonten mit laufenden Rückwirkungen und vollständigem Nachlauf."""
import argparse
from collections import defaultdict

from .ansprueche import ueberleben
from .ausgabenpfad import PARTEIEN, ergaenzen, sichern
from .basis import lesen
from .gegenfinanzierung import (
    DAUER, GEBURTEN, P, SOZIAL, SPALTEN, START, STEUER,
    befristet, fordere, konten, profile, querschnitte, tabellen)
from .investition import IMPULSE, JAHRE, NETTO, pfad, wirkung
from .lebensbudget import GRUPPEN
from .lebenslauf import ZINS
from .restfinanzierung import angleichung, anschluss, deckungsweg

KANAELE = ('miete', 'bildung', 'infra', 'wissen')


def gruppen(werte):
    mittel = sum(q*x for q, x in zip(P, werte))
    return dict(zip(GRUPPEN, (*werte, mittel, werte[-1]-werte[0])))


def rueckwirkung(p, d, bis, fall, jahre):
    daten, bw = {}, defaultdict(float)
    for z in pfad(p, bis, fall):
        j = z['jahr']
        werte, saldo = wirkung(z, fall)
        quoten = z.pop('lohnquote')
        jahre.append(dict(partei=p, dauer=d, fall=fall, **z, **saldo,
                          quote20=quoten[0], maximum=max(quoten)))
        netto = NETTO*saldo['brutto']
        # Im Steuerkonto zählen fixe Haushaltszahlungen zunächst als öffentlicher
        # Aufwand. Der Gegenposten neutralisiert dies für privat erwirtschaftete Löhne.
        daten[j] = (werte, netto+saldo['staat'])
        if saldo['privat']:
            for (a, i), v in werte.items():
                g = j-a
                if g in GEBURTEN:
                    start = max(START, g)
                    faktor = ueberleben(start-g, a)/(1+ZINS)**(j-start)
                    for k, x in zip(KANAELE, v):
                        bw[g, i, k] += faktor*x

    def zusatz(j, zellen):
        werte, extern = daten[j]
        if not extern and not any(any(v[1:]) for v in werte.values()):
            return zellen, extern
        return [(*r[:7], (*r[7], sum(werte[r[:2]][1:])), *r[8:]) for r in zellen], extern

    teile = defaultdict(dict)
    for g in GEBURTEN:
        for k in KANAELE:
            for b, x in gruppen([bw[g, i, k] for i in range(len(P))]).items():
                teile[g, b][k] = x
    return zusatz, teile


def rechnung():
    daten, quelle = tabellen(), anschluss()
    angleichung(daten)
    ref = dict(profile('referenz', *daten))
    alt = {(z['partei'], z['dauer'], int(z['geburt']), z['band']): z
           for z in lesen('ergebnisse/ausgabengeld')}
    privat = {(z['partei'], z['dauer'], int(z['geburt']), z['band']): float(z['erspart'])
              for z in lesen('ergebnisse/lebensbudget')}
    jahre, salden, staat = [], [], []
    for p in PARTEIEN:
        direkt = dict(profile(p, *daten))
        deckung = ergaenzen(p, deckungsweg(p, quelle))
        for d, n in zip(SPALTEN, (*DAUER, 0)):
            schnitte = list(befristet(p, START+n) if n else querschnitte(p))
            zeilen = {}
            for g in GEBURTEN:
                for b in GRUPPEN:
                    key = p, d, g, b
                    zeilen[g, b] = dict(partei=p, dauer=d, geburt=g, band=b,
                                        vorher=float(alt[key]['netto_mix'])+privat[key])
            for fall in ('mittel', 'schwach', 'stark', *(IMPULSE if d == 'vier' else ())):
                folge, teile = rueckwirkung(p, d, START+n if n else JAHRE[-1], fall, jahre)
                haupt = fall == 'mittel'
                wege = STEUER if haupt else ('netto',)
                for w in SOZIAL if haupt else ('mix',):
                    kontoblatt = []
                    for (g, b), s, x in konten(p, d, w, schnitte, direkt, ref, kontoblatt,
                                               deckung=deckung, steuerwege=wege, folge=folge):
                        r, v = zeilen[g, b], teile[g, b]
                        wert = x+privat[p, d, g, b]+v['miete']
                        f = s+'_'+w if haupt else fall
                        r[f] = wert
                        if f == 'netto_mix':
                            r.update(v, folge=wert-r['vorher']-sum(v.values()))
                        if p == 'afd' and fall not in IMPULSE:
                            soll = float(alt[p, d, g, b][s+'_'+w])
                            fordere(abs(x-soll) < 1e-6, 'Nullanschluss AfD')
                    staat.extend(dict(fall=fall, **a) for a in kontoblatt)
            salden.extend(zeilen.values())
            print(p, d, flush=True)
    return dict(investjahre=jahre, investkonten=staat, investsalden=salden)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    for name, zeilen in rechnung().items():
        sichern(name, zeilen, schreiben)
