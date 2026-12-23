"""Den Hauptlauf mit doppelt so vielen Fällen für die zusätzlichen Steuerreaktionen prüfen."""
import argparse
from collections import defaultdict

from .basis import lesen
from .kapitalpfad import jahr, jahresdaten, profile, tabellen
from .pruefen import ERG, tabelle
from .steuerbruecke import BAENDER, PARTEIEN, fordere, reaktion


def verfeinern(daten, p):
    for phase in (0, 1):
        for i in range(len(BAENDER)):
            for art in ((2, 'rente') if phase else (2,)):
                daten[1][(p, phase, i), str(art)] = [
                    round(x, 6) for x in reaktion(p, phase, i, art, n=96)]


def probe():
    basis = lesen('ergebnisse/lebenskonten')
    daten = tabellen()
    for p in ('referenz', *PARTEIEN):
        verfeinern(daten, p)
        if p == 'referenz':
            continue
        bestand, konto = {}, defaultdict(lambda: defaultdict(float))
        bedingt = defaultdict(float)
        for j, skala, zellen in jahresdaten(p, dict(profile(p, *daten))):
            bestand, _ = jahr(p, 'basis', j, skala, zellen, bestand, konto, bedingt)
        for z in basis:
            if z['partei'] != p:
                continue
            g, i = int(z['geburt']), BAENDER.index(z['band'])
            x = float(z['saldo'])
            y = float(z['rente_pflege'])+konto[g, i]['zusatz']
            yield dict(partei=p, geburt=g, band=z['band'], haupt=x, fein=y,
                       wechsel=int(x*y < 0), abstand=y-x)
        print(p, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    pfad = ERG/'stuetzprobe.csv'
    schreiben = parser.parse_args().schreiben
    text = tabelle(list(probe())).encode()
    if schreiben:
        pfad.write_bytes(text)
    fordere(pfad.read_bytes() == text, 'Stützprobe')
