"""Verknüpfung #81 und #82. Ohne --aus-tabellen auch die Steuerfälle neu rechnen."""
import argparse
from collections import defaultdict

from .basis import REGELN, lesen
from .jahrgaenge import GEBURTEN
from .kapitalpfad import (ERBALTER, FAELLE, FELDER_BW, PROBEN, START, erbe, jahr, jahresdaten,
                          profile, tabellen, zweige)
from .pruefen import ERG, tabelle
from .steuerbruecke import BAENDER, P, direkt, kurven
from ..steuer.regeln import fordere


def erbvergleich():
    for p in REGELN:
        for x, firma in ((50000, False), (600000, False), (5000000, False), (5000000, True)):
            ref = erbe('referenz', x, firma)
            for alt in (False, True):
                z = erbe(p, x, firma, alt)
                yield dict(partei=p, art='Betrieb' if firma else 'Geld', euro=x,
                           variante='alternativ' if alt else 'basis', jahre=z['Jahre'],
                           steuer=z['Steuerschuld']/100, erste_rate=z['Erste_Zahlung']/100,
                           netto=z['Nettoerwerb']/100,
                           differenz=(ref['Steuerschuld']-z['Steuerschuld'])/100)


def lauf(p, daten, alt, jahre):
    bestand = {probe: {} for probe in PROBEN}
    konten = {probe: defaultdict(lambda: defaultdict(float)) for probe in PROBEN}
    bedingt = defaultdict(float)
    for j, skala, zellen in jahresdaten(p, dict(profile(p, *daten))):
        for probe in PROBEN:
            bestand[probe], z = jahr(p, probe, j, skala, zellen, bestand[probe], konten[probe], bedingt)
            jahre.append(z)
    for g in GEBURTEN:
        for i, band in enumerate(BAENDER):
            vorher = alt[p, g, band]
            x = konten['basis'][g, i]
            saldo = vorher+x['zusatz']
            fordere(abs(x['zusatz']-sum(x[k] for k in FELDER_BW)) < 1e-6, 'Lebenssaldo')
            erben = {}
            if g+ERBALTER > START:
                for betrag in FAELLE:
                    erben['erbe_'+str(betrag)] = vorher+x['vor_erbe']+bedingt[g, i, betrag]
                mittel = sum(q*erben['erbe_'+str(b)] for b, q in zweige(g, ERBALTER, i, 'basis'))
                fordere(abs(mittel-saldo) < 1e-6, 'Erbzweige')
            proben = {k: vorher+konten[k][g, i]['zusatz'] for k in PROBEN[1:]}
            if p == 'referenz':
                fordere(all(abs(v) < 1e-7 for v in (saldo, *proben.values())), 'Referenz')
            yield dict(partei=p, geburt=g, band=band, anteil=P[i], rente_pflege=vorher,
                       **{k: x[k] for k in FELDER_BW}, saldo=saldo,
                       vor_finanzierung=saldo-x['finanzierung'],
                       **{k: x.get(k, '') for k in ('referenz67', 'reform67', 'referenz80', 'reform80')},
                       **erben, **proben)


def ausgaben():
    daten = tabellen()
    alt = {(z['partei'], int(z['geburt']), z['band']): float(z['saldo'])
           for z in lesen('ergebnisse/vermoegensbilanz')}
    jahre, salden = [], []
    for p in REGELN:
        salden.extend(lauf(p, daten, alt, jahre))
        print(p, 'geprüft', flush=True)
    return dict(lebenskonten=salden, steuerfinanzierung=jahre, erbvergleich=list(erbvergleich()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    parser.add_argument('--aus-tabellen', action='store_true')
    args = parser.parse_args()
    def pruefe(name, daten):
        pfad = ERG/(name+'.csv')
        text = tabelle(daten).encode()
        if args.schreiben:
            pfad.write_bytes(text)
        fordere(pfad.read_bytes() == text, name)
        print(name, len(daten), flush=True)
    if not args.aus_tabellen:
        pruefe('steueranschluss', direkt())
        pruefe('zusatzkurven', list(kurven()))
    for name, daten in ausgaben().items():
        pruefe(name, daten)


if __name__ == '__main__':
    main()
