"""Ergebnistabellen für #82. Prüfung arbeitet ohne Download und ohne Fremdpakete."""
import argparse
import csv
from functools import lru_cache

from .basis import ORT, REGELN, PFADE, Probe
from .modell import lauf
from .langfrist import ausgaben as langfrist
from .rueckwirkung import ausgaben as finanzierung
from .lebensbilanz import ausgaben as leben
from .generationen import ausgaben as generationen
from .vermoegen import ausgaben as vermoegen
from .rente import muster
from ..steuer.pruefen import tabelle
from ..steuer.regeln import fordere

ERG = ORT/'ergebnisse'
ZIELE = (2035, 2045)
PROBEN = {
    'haupt': Probe(), 'wanderung_tief': Probe(variante=1), 'wanderung_hoch': Probe(variante=3),
    'ohne_migrationsdifferenz': Probe(migration=False), 'ende_2029': Probe(auslauf=True),
    'weniger_erwerb': Probe(arbeit=.95), 'mehr_erwerb': Probe(arbeit=1.05),
    'ohne_verbreiterung': Probe(kreis=0, pflegebasis=0),
    'ohne_rv_erweiterung': Probe(kreis=0), 'halb_rv_erweitert': Probe(kreis=.5),
    'ohne_beamte': Probe(beamte=False), 'ohne_pv_erweiterung': Probe(pflegebasis=0),
    'zugang_wie_referenz': Probe(ueberleitung=False), 'voller_fruehzugang': Probe(frueh=1),
    'pflege_tief': Probe(risiko=.85), 'pflege_hoch': Probe(risiko=1.15),
    'pflege_teurer': Probe(pflege_lohn=.01), 'mehr_plaetze': Probe(platzwachstum=.02),
    'ohne_entlastung': Probe(entlastung=False), 'ohne_mindest': Probe(mindest=False),
}
FELDER = ('zahlende', 'aequivalent', 'niveau', 'vergleichsniveau', 'dienstherr', 'bedarf', 'heimbedarf', 'fehlend', 'zeit',
          'rv_bund', 'pv_bund', 'bund', 'rv_alternativ', 'pv_alternativ', 'kapital')


def belege():
    with (ORT/'../../programmauftrag/r0/konsens/register.csv').open(encoding='utf-8') as f:
        reg = {z['ID']: z for z in csv.DictReader(f, delimiter=';')}
    for name, regel in REGELN.items():
        for key in regel['belege'].split():
            z = reg[key]
            fordere(z['Programm'] == name, key)
            yield dict(partei=name, id=key, feld=z['Feld'], pdf=z['PDF'], art=z['Art'],
                       lesart=z['Lesart'])


def proben(name):
    yield from PROBEN.items()
    if name in ('afd', 'bsw', 'union'):
        yield 'niveau_48', Probe(niveau=48)
    if name == 'bsw':
        yield 'ohne_120', Probe(anhebung=False)
        yield 'steuer_51', Probe(steueranteil=.51)
        yield 'steuer_75', Probe(steueranteil=.75)
    if name == 'union':
        yield 'praevention', Probe(praevention=True)
    if name == 'fdp':
        yield 'ohne_aktien', Probe(fonds=False)
        yield 'rendite_minus_1', Probe(rendite=-.01)
        yield 'rendite_4', Probe(rendite=.04)


@lru_cache(None)
def referenzprobe(t):
    return {z['jahr']: z for z in lauf('referenz', t)}


def schwellen(name):
    for j in ZIELE:
        # Der Kreis finanziert zusätzliche Beiträge und erzeugt spätere Ansprüche.
        def delta(q):
            t = Probe(kreis=q)
            z = next(x for x in lauf(name, t) if x['jahr'] == j)
            return z['bund']-referenzprobe(Probe())[j]['bund']
        a, b = delta(0), delta(1)
        if a*b < 0:
            links, rechts = 0., 1.
            for _ in range(28):
                q = (links+rechts)/2
                if delta(q)*a > 0:
                    links = q
                else:
                    rechts = q
            fordere(abs(delta(q)) < .00001, 'Finanzierungswechsel')
            yield dict(partei=name, jahr=j, ohne=a, voll=b, anteil=q)


def ausgaben():
    fordere(set(PFADE) == set(REGELN), 'Sieben Programme und Referenz')
    jahre, varianten, faelle, grenzen = [], [], [], []
    for name in REGELN:
        grenzen.extend(schwellen(name))
        for art, t in proben(name):
            ref = referenzprobe(t)
            for z in lauf(name, t):
                j = z['jahr']
                delta = {'delta_'+k: z[k]-ref[j][k] for k in FELDER}
                if art == 'haupt':
                    jahre.append(dict(**z, **delta))
                if j not in ZIELE:
                    continue
                if art == 'haupt':
                    faelle.extend(muster(name, j, z['standard'], t))
                varianten.append(dict(partei=name, jahr=j, variante=art, **delta,
                                      **{k: z[k] for k in FELDER}))
    return dict(jahre=jahre, vergleich=[z for z in varianten if z['variante'] == 'haupt'],
                annahmen=varianten, rentenfaelle=faelle, schwellen=grenzen, belege=list(belege()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    if schreiben:
        ERG.mkdir(exist_ok=True)
    tabellen = {**ausgaben(), **langfrist(), **finanzierung(), **leben(), **generationen()}
    tabellen.update(vermoegen(tabellen))
    for name, daten in tabellen.items():
        datei = ERG/(name+'.csv')
        text = tabelle(daten)
        if schreiben:
            datei.write_text(text, encoding='utf-8')
        fordere(datei.read_bytes() == text.encode(), name)
        print(name, len(daten))


if __name__ == '__main__':
    main()
