"""Enger und weiter Aufwand aus #80 bei identischen Finanzierungsregeln."""
import argparse

from .ausgabenpfad import PARTEIEN, ergaenzen, sichern
from .basis import lesen
from .gegenfinanzierung import (
    DAUER, SPALTEN, START, befristet, fordere, konten, profile, querschnitte, stabil, tabellen)
from .lebensbudget import barwerte
from .restfinanzierung import angleichung, anschluss, deckungsweg


def rechnung():
    daten, quelle = tabellen(), anschluss()
    angleichung(daten)
    ref = dict(profile('referenz', *daten))
    def key(z):
        return z['partei'], z['dauer'], int(z['geburt']), z['band']
    mittel = {key(z): float(z['netto_mix']) for z in lesen('ergebnisse/ausgabengeld')}
    for z in lesen('ergebnisse/lebensbudget'):
        mittel[key(z)] += float(z['erspart'])
    for p in PARTEIEN:
        direkt = dict(profile(p, *daten))
        pfade = {}
        for fall in ('eng', 'weit'):
            pfade[fall] = {key(z): z['erspart'] for z in barwerte(p, fall)}
        for dauer, n in zip(SPALTEN, (*DAUER, 0)):
            schnitte = list(befristet(p, START+n) if n else querschnitte(p))
            konto = {}
            for fall, budget in pfade.items():
                weg = ergaenzen(p, deckungsweg(p, quelle), fall)
                for (g, band), _, x in konten(p, dauer, 'mix', schnitte, direkt, ref, [],
                                              deckung=weg, steuerwege=('netto',)):
                    k = p, dauer, g, band
                    konto.setdefault(k, {})[fall] = x+budget[k]
            for k, z in konto.items():
                fordere(len(z) == 2, 'Ausgabenvarianten')
                yield dict(partei=p, dauer=dauer, geburt=k[2], band=k[3], eng=z['eng'],
                           ansatz=mittel[k], weit=z['weit'], richtung=stabil([mittel[k], *z.values()]))
        print(p, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    sichern('ausgabenband', list(rechnung()), schreiben)
