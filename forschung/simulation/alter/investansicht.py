"""Eigenständige HTML-Datei zum Paarvergleich der Lebenszeitkonten."""
import argparse
import json
from pathlib import Path

from .basis import ORT, lesen
from .gegenfinanzierung import FELDER, GEBURTEN, SPALTEN, fordere
from .investition import IMPULSE
from .investitionspfad import KANAELE, PARTEIEN
from .investvergleich import index
from .lebensbudget import GRUPPEN


def schreiben(ziel):
    daten = dict(parteien=PARTEIEN, gruppen=GRUPPEN, jahre=list(GEBURTEN), dauer=SPALTEN,
                 wege=FELDER, salden={}, verlauf={})
    alt, erspart = index('ausgabengeld'), index('lebensbudget')
    for key, r in index('investsalden').items():
        name = '/'.join(map(str, key))
        vorher = [float(alt[key][k])+float(erspart[key]['erspart']) for k in FELDER]
        nachher = [float(r[k]) for k in FELDER]
        extra = [float(r[k]) for k in ('schwach', 'stark', *KANAELE, 'folge')]
        if key[-1] == 'vier':
            extra.extend(float(r[k])-nachher[0] for k in IMPULSE)
        daten['salden'][name] = [round(x, 6) for x in vorher+nachher+extra]
    for r in lesen('ergebnisse/investjahre'):
        if r['fall'] == 'mittel' and int(r['jahr']) in (2026, 2035, 2045, 2070, 2100):
            k = r['partei']+'/'+r['dauer']
            daten['verlauf'].setdefault(k, []).append([float(r[f]) for f in (
                'jahr', 'miete', 'bildungslohn', 'produkt', 'forschungsertrag', 'staat')])
    fordere(len(daten['verlauf']) == 28 and all(len(v) == 5 for v in daten['verlauf'].values()),
            'Zeitverlauf')
    js = json.dumps(daten, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = (ORT/'investansicht.html').read_text(encoding='utf-8')
    ziel.mkdir(exist_ok=True, parents=True)
    (ziel/'index.html').write_text(html.replace('__DATEN__', js), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ziel', type=Path, default=Path('output/forschung/investitionen-82'))
    schreiben(parser.parse_args().ziel)
