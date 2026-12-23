"""Vergleiche bei gleicher Laufzeit und Finanzierung, getrennt von den Zusatzimpulsen."""
import argparse
from collections import defaultdict

from .ausgabenpfad import sichern
from .basis import lesen
from .gegenfinanzierung import FELDER, GEBURTEN, SPALTEN, START, fordere, stabil
from .investition import FAELLE, IMPULSE, JAHRE
from .investitionspfad import KANAELE, PARTEIEN
from .lebensbudget import GRUPPEN
from .lebenslauf import ZINS
from .restvergleich import wechsel


def index(name):
    daten = lesen('ergebnisse/'+name)
    z = {(r['partei'], int(r['geburt']), r['band'], r['dauer']): r for r in daten}
    fordere(len(z) == len(daten) == len(PARTEIEN)*len(GEBURTEN)*len(GRUPPEN)*4, name)
    return z


def befund(x, y, proben):
    aenderung = [b-a for a, b in zip(x, y)]
    alle = x+y+proben
    return dict(vorher=stabil(x), mittel=stabil(y), robust=stabil(alle),
                robust1000=stabil(alle, 1000), minimum=min(alle), maximum=max(alle),
                delta_min=min(aenderung), delta_max=max(aenderung), wechsel=wechsel(x, y),
                gross=sum(min(a, b) < -1000 and max(a, b) > 1000 for a, b in zip(x, y)))


def vergleich():
    geld, kosten, neu = (index(k) for k in ('ausgabengeld', 'lebensbudget', 'investsalden'))
    for p in PARTEIEN:
        for g in GEBURTEN:
            for b in GRUPPEN:
                basis = dict(partei=p, geburt=g, band=b)
                alt, jetzt, zusatz = [], [], []
                for d in SPALTEN:
                    key = p, g, b, d
                    r = neu[key]
                    x = [float(geld[key][f])+float(kosten[key]['erspart']) for f in FELDER]
                    y = [float(r[f]) for f in FELDER]
                    z = [float(r[f]) for f in ('schwach', 'stark')]
                    fordere(abs(x[0]-float(r['vorher'])) < 2e-6 and
                            abs(y[0]-x[0]-sum(float(r[k]) for k in (*KANAELE, 'folge'))) < 5e-6,
                            'Anschluss Lebensbudget')
                    alt.extend(x)
                    jetzt.extend(y)
                    zusatz.extend(z)
                    yield dict(**basis, dauer=d, **befund(x, y, z), delta=y[0]-x[0],
                               **{f: float(r[f])-y[0] for f in IMPULSE if d == 'vier'})
                yield dict(**basis, dauer='alle', **befund(alt, jetzt, zusatz))


def finanzierung():
    # Gegenüber dem schon gebuchten Nettoaufwand. Keine erneute Belastung im Modell.
    result = defaultdict(lambda: defaultdict(float))
    for z in lesen('ergebnisse/investjahre'):
        p, d, fall = z['partei'], z['dauer'], z['fall']
        if fall not in FAELLE:
            continue
        r = result[p, d, fall]
        q = (1+ZINS)**(START-int(z['jahr']))
        r['anzahl'] += 1
        for k in ('wohnen', 'sprache', 'bildung', 'digital', 'bau', 'forschung', 'lehre',
                  'privat', 'staat', 'betrieb', 'bildungslohn', 'produkt', 'forschungsertrag', 'miete'):
            r[k] += q*float(z[k])
    for (p, d, fall), r in result.items():
        fordere(r.pop('anzahl') == len(JAHRE), 'Unvollständige Kalenderjahre')
        kosten = sum(r[k] for k in ('wohnen', 'sprache', 'bildung', 'digital', 'bau', 'forschung'))
        kosten += .60*r['lehre']
        yield dict(partei=p, dauer=d, fall=fall, **r, kosten=kosten, rest=kosten-r['staat'],
                   anteil_prozent=100*r['staat']/kosten if kosten else '')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    sichern('investvergleich', list(vergleich()), schreiben)
    sichern('investbilanz', list(finanzierung()), schreiben)
