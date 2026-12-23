"""Trenne den Einfluss der Finanzierung von dem einer längeren Laufzeit."""
import argparse
from collections import defaultdict

from .basis import lesen
from .gegenfinanzierung import ERG, FELDER, SOZIAL, SPALTEN, STEUER, fordere, stabil, tabelle


def vergleich(lauf):
    fordere(set(lauf) == set(SPALTEN), 'Fehlende Laufzeit')
    alle = {d+'_'+k: float(lauf[d][k]) for d in SPALTEN for k in FELDER}
    # Paarweise Vergleiche bei unveränderter Laufzeit und unverändertem anderem Block.
    def wechsel(gruppen):
        return sum(stabil(werte) == 'wechsel' for werte in gruppen)

    def zeilen(d):
        return [[float(lauf[d][a+'_'+b]) for b in SOZIAL] for a in STEUER]

    aenderung81 = aenderung82 = 0.
    kipp81 = kipp82 = 0
    for d in SPALTEN:
        sozial = zeilen(d)
        steuern = list(zip(*sozial))
        kipp81 += int(wechsel(steuern) > 0)
        kipp82 += int(wechsel(sozial) > 0)
        aenderung81 = max(aenderung81, max(max(x)-min(x) for x in steuern))
        aenderung82 = max(aenderung82, max(max(x)-min(x) for x in sozial))
    return dict(haupt=stabil([float(lauf[d]['netto_mix']) for d in SPALTEN]),
                gemeinsam=stabil(alle.values()), ab_1000=stabil(alle.values(), 1000),
                ohne_kopf=stabil([x for k, x in alle.items() if '_kopf_' not in k]),
                wechsel81=kipp81, wechsel82=kipp82,
                spanne81=aenderung81, spanne82=aenderung82,
                minimum=min(alle.values()), geringster=min(alle, key=alle.get),
                maximum=max(alle.values()), hoechster=max(alle, key=alle.get))


def ausgabe(name='gegenfinanzierung'):
    daten = defaultdict(dict)
    for z in lesen('ergebnisse/'+name):
        gruppe = daten[z['partei'], int(z['geburt']), z['band']]
        fordere(z['dauer'] not in gruppe, 'Doppelte Laufzeit')
        gruppe[z['dauer']] = z
    for (p, g, band), lauf in daten.items():
        yield dict(partei=p, geburt=g, band=band, **vergleich(lauf))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    ziel = ERG/'finanzstabilitaet.csv'
    args = parser.parse_args()
    werte = list(ausgabe())
    text = tabelle(werte).encode()
    if args.schreiben:
        ziel.write_bytes(text)
    fordere(ziel.read_bytes() == text, 'Finanzierungsvergleich')
    print(len(werte), 'Gruppen einschließlich Mittel und Abstand geprüft')
