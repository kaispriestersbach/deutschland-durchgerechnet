"""Reproduziere die vollständigen Jahrestabellen und die bedingten Gegenproben."""
import argparse
import csv
from dataclasses import replace
from functools import lru_cache

from ..steuer.pruefen import tabelle
from ..steuer.regeln import PARTEIEN, fordere
from .modell import JAHRE, ORT, PFADE, REF, Test, lauf

ERG = ORT/'ergebnisse'
BLOECKE = dict(schutzweg=['schutz'], fachkraefte=['arbeit'], familie=['nachzug'],
               verfahren=['monate'], pruefung=['pruefung'], titel=['wechsel'],
               freiwillig=['frei'], vollzug=['plaetze'], erlaubnis=['zugang'],
               integration=['integration'])
PROBEN = dict(halber_anfangsbestand=Test(offen_anteil=.5), arbeit_tief=Test(arbeit=.65), arbeit_hoch=Test(arbeit=1.2),
              lohn_tief=Test(lohn=.8), lohn_hoch=Test(lohn=1.2),
              halbe_kosten=Test(kosten=.5), hohe_kosten=Test(kosten=1.5),
              teure_verwaltung=Test(verwaltung=3), halber_vollzug=Test(vollzug=.5),
              hindernis_bleibt=Test(hindernis_weg=0), kein_widerruf=Test(widerruf=0),
              ohne_geduldete=Test(ohne_duldung=True), mitnahme=Test(mitnahme=True),
              rechtsmittel_lang=Test(rechtsmittel=.2), mehr_erfolg=Test(erfolg=.5),
              familienbindung=Test(familie=1), wiedereinreise=Test(wieder=.1),
              keine_einbuergerung=Test(passquote=0), halbes_verbot=Test(verbot=.5),
              schwach=Test(arbeit=.65, lohn=.8, kosten=1.5, verwaltung=3),
              stark=Test(arbeit=1.2, lohn=1.2, kosten=.5))
KENNZAHLEN = ('ende', 'erwerb_ende', 'bezug', 'beitraege', 'kassen', 'haushalte', 'gemeinden',
              'gesamt', 'freiwillig_summe', 'vollzug_summe', 'gesamt_summe', 'monate_summe')
STROEME = ('zu', 'ab', 'freiwillig', 'vollzug', 'zu_antrag', 'zu_familie', 'zu_arbeit',
          'weiter', 'erwerbsjahre', 'monate', 'beitraege', 'kassen', 'haushalte', 'gesamt')


def register():
    with (ORT/'../../programmauftrag/r0/konsens/register.csv').open(encoding='utf-8') as f:
        reg = {r['ID']: r for r in csv.DictReader(f, delimiter=';')}
    with (ORT/'pfade.csv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter=';'):
            for key in r['belege'].split():
                z = reg[key]
                fordere(z['Programm'] == r['partei'], key)
                yield dict(partei=r['partei'], id=key, feld=z['Feld'], pdf=z['PDF'],
                           art=z['Art'], lesart=z['Lesart'])


def jahre(p, t):
    summen = {k: 0. for k in STROEME}
    for r in lauf(p, t):
        for k in summen:
            summen[k] += r[k]
            r[k+'_summe'] = summen[k]
        yield r


@lru_cache(None)
def basis(t):
    return list(jahre(REF, t))


def differenzen(p, t=Test(), gegen=None):
    if gegen is None:
        gegen = basis(t)
    for r, b in zip(jahre(p, t), gegen):
        yield {k: v if k == 'jahr' else v-b[k] for k, v in r.items()}


def ende(p, t=Test(), gegen=None):
    z = list(differenzen(p, t, gegen))[-1]
    return {k: z[k] for k in KENNZAHLEN}


def proben(name, p):
    yield 'pfad', ende(p)
    for variante, t in PROBEN.items():
        yield variante, ende(p, t)
    for block, keys in BLOECKE.items():
        q = replace(p, **{k: getattr(REF, k) for k in keys})
        if q != p:
            yield 'ohne_'+block, ende(q)
    # Gleiche Verfahrensregeln, keine zusätzliche Steuerung der Zuzugszahlen.
    yield 'zuzug_gleich', ende(replace(p, schutz=0, arbeit=0, nachzug='normal'))
    yield 'nur_zuzug', ende(replace(REF, schutz=p.schutz, arbeit=p.arbeit, nachzug=p.nachzug))
    yield 'arbeit_unveraendert', ende(replace(p, zugang='normal', integration=0, arbeit=0))
    yield 'nur_binnen', ende(replace(p, schutz=0, arbeit=0, nachzug='normal', frei=1,
                                     plaetze=REF.plaetze))
    if name == 'afd':
        yield 'verbot_nur_neue', ende(p, Test(nur_neu=True))
    if name in ('afd', 'union', 'fdp'):
        yield 'unterhalt_minus_10', ende(p, Test(transfer=.9), basis(Test()))


def grenze(name, kanal, ziel, q):
    # Kapazitätsgrenzen können Knicke erzeugen. Nur einen belegten Wechsel ausweisen.
    def wert(x):
        regel, t = q(x)
        return ende(regel, t)[ziel]
    a, b = wert(0.), wert(1.)
    if a*b >= 0:
        return
    links, rechts = 0., 1.
    for _ in range(40):
        x = (links+rechts)/2
        if a*wert(x) > 0:
            links = x
        else:
            rechts = x
    fordere(abs(wert(x)) < 1e-5, 'Schwelle')
    yield dict(partei=name, kanal=kanal, ziel=ziel, bei_null=a, bei_eins=b, anteil=x)


def schwellen(name, p):
    def fach(x):
        return replace(p, arbeit=x*p.arbeit), Test()

    def zugang(x):
        return p, Test(verbot=x)

    def zuzug(x):
        return replace(p, schutz=x*p.schutz), Test()

    for ziel in ('ende', 'erwerb_ende', 'kassen', 'haushalte', 'gesamt', 'gesamt_summe'):
        if p.arbeit:
            yield from grenze(name, 'fachkraefte', ziel, fach)
        if p.zugang == 'verbot':
            yield from grenze(name, 'verbot', ziel, zugang)
        if p.schutz:
            yield from grenze(name, 'schutzweg', ziel, zuzug)


def ausgaben():
    fordere(set(PFADE) == set(PARTEIEN)|{'referenz'}, 'Parteien')
    absolut, delta, annahmen, mischung = [], [], [], []
    grenzen = []
    for name, p in PFADE.items():
        absolut.extend(dict(partei=name, **r) for r in jahre(p, Test()))
        if name == 'referenz':
            continue
        delta.extend(dict(partei=name, **r) for r in differenzen(p))
        annahmen.extend(dict(partei=name, variante=v, **z) for v, z in proben(name, p))
        grenzen.extend(schwellen(name, p))
    for tausch in (-20000, 20000):
        for r in differenzen(REF, Test(tausch=tausch), basis(Test())):
            fordere(abs(r['ende']) < 1e-6 and abs(r['saldo']) < 1e-6, 'Saldo bei Tausch')
            mischung.append(dict(tausch=tausch, jahr=r['jahr'], **{k: r[k] for k in KENNZAHLEN}))
    return dict(pfade=absolut, differenzen=delta, annahmen=annahmen,
                mischung=mischung, schwellen=grenzen, belege=list(register()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    if schreiben:
        ERG.mkdir(exist_ok=True)
    for name, daten in ausgaben().items():
        datei = ERG/(name+'.csv')
        text = tabelle(daten)
        if schreiben:
            datei.write_text(text, encoding='utf-8')
        fordere(datei.read_bytes() == text.encode(), name)
        print(name, len(daten))


if __name__ == '__main__':
    main()
