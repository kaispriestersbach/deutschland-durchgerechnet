"""Offline-Vergleich der sechzehn Kombinationen aus den geprüften Ergebnissen."""
import argparse
import json
from pathlib import Path

from .basis import ORT, lesen
from .gegenfinanzierung import BAENDER, FELDER, GEBURTEN, SOZIAL, SPALTEN, STEUER, fordere
from .lebensbudget import PRIVAT, PROBEN
from ..deckung.modell import FTT
from ..steuer.vergleich import PARTEIEN

GRUPPEN = (*BAENDER, 'Mittel', 'Oben minus unten')


def werte(name, parteien, felder=FELDER):
    salden = {}
    for z in lesen('ergebnisse/'+name):
        if z['partei'] == 'referenz':
            continue
        fordere(z['partei'] in parteien, 'Programm')
        key = '/'.join(z[k] for k in ('partei', 'geburt', 'dauer', 'band'))
        fordere(key not in salden, 'Doppelte Gruppe')
        salden[key] = [float(z[f]) for f in felder]
    fordere(len(salden) == len(parteien)*len(GEBURTEN)*len(SPALTEN)*len(GRUPPEN), 'Umfang')
    return salden


def schreiben(ziel, mit_deckung=False, *, mit_ausgaben=False):
    salden = werte('restfinanzierung' if mit_ausgaben else 'gegenfinanzierung', PARTEIEN)
    daten = dict(parteien=PARTEIEN, gruppen=GRUPPEN, steuer=STEUER, sozial=SOZIAL,
                 dauer=SPALTEN, jahre=list(GEBURTEN), salden=salden)
    if mit_ausgaben:
        daten['geld'] = werte('ausgabengeld', PARTEIEN)
        daten['anleger'] = werte('anlegergeld', FTT)
        daten['altanleger'] = werte('weitergabefinanzierung', FTT)
        daten['ersparnis'] = werte('lebensbudget', PARTEIEN, PROBEN+PRIVAT)
        daten['proben'] = PROBEN
        daten['bandbreite'] = werte('ausgabenband', PARTEIEN, ('eng', 'ansatz', 'weit'))
    elif mit_deckung:
        daten['rest'] = werte('restfinanzierung', PARTEIEN)
        daten['weitergabe'] = werte('weitergabefinanzierung', FTT)
        daten['bedarf'] = {z['partei']: [float(z[k]) for k in ('ohne80', 'differenz', 'luecke81')]
                           for z in lesen('ergebnisse/restkonten') if z['dauer'] == 'vier'
                           and z['jahr'] == '2026' and z['steuer'] == 'netto' and z['sozial'] == 'mix'}
    js = json.dumps(daten, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = (ORT/'finanzansicht.html').read_text(encoding='utf-8').replace('__DATEN__', js)
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel/'index.html').write_text(html, encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ziel', type=Path)
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument('--mit-deckung', action='store_true')
    gruppe.add_argument('--mit-ausgaben', action='store_true')
    args = parser.parse_args()
    name = 'restfinanzierung-82' if args.mit_deckung else 'gegenfinanzierung-82'
    if args.mit_ausgaben:
        name = 'lebensbudget-82'
    schreiben(args.ziel or Path('output/forschung')/name, args.mit_deckung, mit_ausgaben=args.mit_ausgaben)
