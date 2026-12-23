"""Laufzeitvergleich auf denselben Lebenszeitkonten wie der dauerhafte Hauptlauf."""
import argparse
from collections import defaultdict

from .ansprueche import ENDE, ueberleben
from .auslauf import befristet
from .basis import REGELN, lesen
from .generationen import schuldendienst
from .jahrgaenge import GEBURTEN, personen, querschnitte
from .kapitalpfad import FELDER_BW, jahr, jahresdaten, profile, tabellen
from .lebenslauf import START, ZINS
from .pruefen import ERG, tabelle
from .steuerbruecke import BAENDER, P, fordere
from .stuetzprobe import verfeinern
from .vermoegen import stroeme

DAUER = (4, 8, 20)
SPALTEN = ('vier', 'acht', 'zwanzig', 'dauerhaft')


def stabil(werte, grenze=.005):
    if min(werte) > grenze:
        return 'plus'
    if max(werte) < -grenze:
        return 'minus'
    if min(werte) < -grenze and max(werte) > grenze:
        return 'wechsel'
    return 'nullnah'


def rechnung(p, bis, daten, ref, jahre):
    konto = defaultdict(lambda: defaultdict(float))
    bestand, bedingt, plan = {}, defaultdict(float), {}
    schnitte = befristet(p, bis) if bis else querschnitte(p)
    wechsel = (bis, ref) if bis else None

    def pfad():
        for d in schnitte:
            j = d['jahr']
            if j == ENDE:
                for z in schuldendienst(p, 'basis', d['m']['schuld']):
                    plan[z['jahr']] = z
            # Unter 20 Jahren erhalten alle Ränge denselben Pflegebetrag.
            for a in range(20):
                g = j-a
                if g not in GEBURTEN:
                    continue
                start = max(START, g)
                bw = ueberleben(start-g, a)/(1+ZINS)**(j-start)
                for k, key, x in stroeme(p, d, a, 0.):
                    if x:
                        fordere((k, key) == ('pflege', 'gleich'), 'Kinderprofil')
                        for i in range(len(P)):
                            konto[g, i]['alt'] += x*1000/personen(j)[a]*bw
            m = d['m']
            tilgung = plan.get(j, {})
            jahre.append(dict(partei=p, dauer=bis-START if bis else 'dauerhaft', jahr=j,
                              primaer=d['primaer'], rechte=d['brutto'], ersatz=d['ersatz'],
                              schuld=m['schuld'] if j <= ENDE else tilgung.get('ende', 0.),
                              dienst=tilgung.get('dienst', 0.)))
            yield d

    for j, skala, zellen in jahresdaten(p, daten, pfad=pfad(), wechsel=wechsel):
        for _, i, g, _, bw, _, alt, *_ in zellen:
            if g in GEBURTEN:
                konto[g, i]['alt'] += bw*alt
        bestand, z = jahr(p, 'basis', j, skala, zellen, bestand, konto, bedingt, bis=bis)
        jahre[-1].update(haushalte=z['haushalte_mrd'], ag=z['beitrag_ag_mrd'], umlage=z['umlage_mrd'])
        if j == bis:
            for x in konto.values():
                x['bis'] = x['alt']+x['zusatz']
    for g in GEBURTEN:
        for i, band in enumerate(BAENDER):
            x = konto[g, i]
            fordere(abs(x['zusatz']-sum(x[k] for k in FELDER_BW)) < 1e-6, 'Lebenssaldo')
            saldo = x['alt']+x['zusatz']
            if p == 'referenz':
                fordere(abs(saldo) < 1e-7, 'Nullpfad')
            yield (g, band), (saldo, saldo-x['bis'])


def vergleich(p, werte, fein):
    for g in GEBURTEN:
        for band in (*BAENDER, 'Mittel', 'Oben minus unten'):
            def betrag(lauf, k):
                if band == 'Mittel':
                    return sum(q*lauf[g, b][k] for b, q in zip(BAENDER, P))
                if band == 'Oben minus unten':
                    return lauf[g, BAENDER[-1]][k]-lauf[g, BAENDER[0]][k]
                return lauf[g, band][k]
            salden = [betrag(lauf, 0) for lauf in werte]
            probe = [betrag(lauf, 0) for lauf in fein]
            rest = {'nach_'+s: betrag(lauf, 1) for s, lauf in zip(SPALTEN[:3], werte)}
            yield dict(partei=p, geburt=g, band=band, **dict(zip(SPALTEN, salden)), **rest,
                       **{'fein_'+s: x for s, x in zip(SPALTEN, probe)},
                       richtung=stabil(salden), beide=stabil(salden+probe),
                       ab_1000=stabil(salden+probe, 1000))


def ausgaben():
    daten = tabellen()
    ref = dict(profile('referenz', *daten))
    alt = {(z['partei'], int(z['geburt']), z['band']): float(z['saldo'])
           for z in lesen('ergebnisse/lebenskonten')}
    fein_alt = {(z['partei'], int(z['geburt']), z['band']): float(z['fein'])
                for z in lesen('ergebnisse/stuetzprobe')}
    fein = tabellen()
    verfeinern(fein, 'referenz')
    ref_fein = dict(profile('referenz', *fein))
    jahre, salden = [], []
    for p in REGELN:
        direkt = dict(profile(p, *daten))
        werte = [dict(rechnung(p, START+n if n else None, direkt, ref, jahre)) for n in (*DAUER, 0)]
        for (g, band), (saldo, _) in werte[-1].items():
            fordere(abs(saldo-alt[p, g, band]) < 2e-6, 'Daueranschluss '+str((p, g, band, saldo)))
        proben = werte
        if p != 'referenz':
            verfeinern(fein, p)
            neu = dict(profile(p, *fein))
            proben = [dict(rechnung(p, START+n, neu, ref_fein, [])) for n in DAUER]
            proben.append({key: (fein_alt[(p,)+key], None) for key in werte[-1]})
        salden.extend(vergleich(p, werte, proben))
        print(p, 'geprüft', flush=True)
    return dict(laufzeiten=salden, laufzeitkonten=jahre)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    args = parser.parse_args()
    for name, daten in ausgaben().items():
        pfad = ERG/(name+'.csv')
        text = tabelle(daten).encode()
        if args.schreiben:
            pfad.write_bytes(text)
        fordere(pfad.read_bytes() == text, name)
        print(name, len(daten), flush=True)


if __name__ == '__main__':
    main()
