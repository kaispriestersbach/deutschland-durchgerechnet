"""Vergleiche bei exakt gleicher Laufzeit und Finanzierung, einschließlich Weitergabe."""
import argparse
from collections import defaultdict

from .basis import lesen
from .gegenfinanzierung import ERG, FELDER, SPALTEN, fordere, stabil, tabelle
from ..deckung.modell import FTT


def index(name, suffix='finanzierung'):
    gruppen = defaultdict(dict)
    for r in lesen('ergebnisse/'+name+suffix):
        if r['partei'] == 'referenz':
            continue
        lauf = gruppen[r['partei'], int(r['geburt']), r['band']]
        fordere(r['dauer'] not in lauf, 'Doppelte Laufzeit')
        lauf[r['dauer']] = tuple(float(r[k]) for k in FELDER)
    for lauf in gruppen.values():
        fordere(set(lauf) == set(SPALTEN), 'Fehlende Laufzeit')
    return gruppen


def zusammen(lauf, dauer):
    return [x for d in (SPALTEN if dauer == 'alle' else (dauer,)) for x in lauf[d]]


def wechsel(a, b):
    return sum(min(x, y) < -.005 and max(x, y) > .005 for x, y in zip(a, b))


def vergleich():
    alt, neu, anleger = (index(k) for k in ('gegen', 'rest', 'weitergabe'))
    fordere(alt.keys() == neu.keys() and anleger.keys() == {k for k in neu if k[0] in FTT},
            'Unvollständige Paarung')
    for key in neu:
        p, g, band = key
        for d in (*SPALTEN, 'alle'):
            a, b = zusammen(alt[key], d), zusammen(neu[key], d)
            c = zusammen(anleger[key], d) if p in FTT else []
            delta = [y-x for x, y in zip(a, b)]
            yield dict(partei=p, geburt=g, band=band, dauer=d, vorher=stabil(a), nachher=stabil(b),
                       wechsel_durch_deckung=wechsel(a, b), delta_min=min(delta), delta_max=max(delta),
                       weitergabe=stabil(c) if c else '', wechsel_durch_weitergabe=wechsel(b, c) if c else '',
                       einschliesslich_weitergabe=stabil(b+c), durchgehend=stabil(a+b+c))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    ziel = ERG/'restvergleich.csv'
    zeilen = list(vergleich())
    text = tabelle(zeilen).encode()
    if parser.parse_args().schreiben:
        ziel.write_bytes(text)
    fordere(ziel.read_bytes() == text, 'Paarvergleich')
    print(len(zeilen), 'Paarvergleiche geprüft')
