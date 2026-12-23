"""Offline-Vergleich der sechzehn Kombinationen aus den geprüften Ergebnissen."""
import argparse
import json
from pathlib import Path

from .basis import ORT, lesen
from .gegenfinanzierung import BAENDER, FELDER, GEBURTEN, SOZIAL, SPALTEN, STEUER, fordere
from ..steuer.vergleich import PARTEIEN

GRUPPEN = (*BAENDER, 'Mittel', 'Oben minus unten')


def schreiben(ziel):
    salden = {}
    for z in lesen('ergebnisse/gegenfinanzierung'):
        if z['partei'] == 'referenz':
            continue
        key = '/'.join(z[k] for k in ('partei', 'geburt', 'dauer', 'band'))
        fordere(key not in salden, 'Doppelte Gruppe')
        salden[key] = [float(z[f]) for f in FELDER]
    fordere(len(salden) == len(PARTEIEN)*len(GEBURTEN)*len(SPALTEN)*len(GRUPPEN), 'Umfang')
    daten = dict(parteien=PARTEIEN, gruppen=GRUPPEN, steuer=STEUER, sozial=SOZIAL,
                 dauer=SPALTEN, jahre=list(GEBURTEN), salden=salden)
    js = json.dumps(daten, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = (ORT/'finanzansicht.html').read_text(encoding='utf-8').replace('__DATEN__', js)
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel/'index.html').write_text(html, encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ziel', type=Path, default=Path('output/forschung/gegenfinanzierung-82'))
    schreiben(parser.parse_args().ziel)
