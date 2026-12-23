"""Verteilung der bestehenden Jahrgangskonten auf relative Nettovermögensränge."""
from collections import defaultdict
from functools import lru_cache

from .ansprueche import ENDE, MAXALTER, ueberleben
from .basis import REGELN, referenz
from .jahrgaenge import (ALTERSJAHRE, ARBEIT, GEBURTEN, NETTOBASIS, personen,
                        querschnitte)
from .lebenslauf import NETTO, START, ZINS
from .vermoegensrang import BAENDER, P, profile
from ..steuer.regeln import fordere

VARIANTEN = ('basis', 'locker', 'eng')
KONTEN = ('rente', 'pflege', 'verdienst', 'direkt', 'laufend', 'schuldendienst', 'dienst_mrd')
PROBEN = ('locker', 'eng', 'beweglich', 'pflege_unten', 'pflege_oben', 'dienst_kopf',
          'dienst_bestand', 'umlage_kopf', 'rechte_gleich', 'selbst_gleich')
PFLEGE_UNTEN = (1.5, 1.25, 1., .75, .5, .5)
PFLEGE_OBEN = (.5, .75, 1., 1.25, 1.5, 1.5)


def normiert(werte):
    mittel = sum(p*x for p, x in zip(P, werte))
    fordere(mittel > 0 and min(werte) >= 0, 'Unzulässige Verteilungsbasis')
    return tuple(x/mittel for x in werte)


@lru_cache(None)
def faktoren(variante):
    werte = profile(variante)
    f = {'gleich': (1.,)*len(P)}
    for phase in ('ohne', 'mit'):
        daten = [z for z in werte if z['rentenbezug'] == phase]
        for k in ('netto', 'positiv', 'pflege', 'mehr', 'kapital'):
            f[k+'_'+phase] = normiert([z[k] for z in daten])
        for k in (('lohn', 'selbst', 'grenze') if phase == 'ohne' else ('klein', 'rente', 'weiter')):
            f[k] = normiert([z[k] for z in daten])
    return f


def stroeme(name, d, a, dienst):
    """Jahrgang je Kalenderjahr in Mrd. Euro. Lasten positiv, Rückzahlungen negativ."""
    m, s, f = d['m'], d['anteil'], d['f']
    bestand = d['niveau']-d['pauschal']-d['mindest']
    renten = NETTO*s['rente'][a]*f
    yield 'rente', 'rente', bestand*renten
    yield 'rente', 'klein', d['mindest']*renten
    yield 'rente', 'gleich', d['pauschal']*renten
    yield 'rente', 'lohn', NETTO*d['zugang'][a]*f
    for art, werte in d['rechte'].items():
        key = art if art in ('selbst', 'grenze') else 'gleich'
        yield 'rente', key, NETTO*werte[a]
    yield 'pflege', 'gleich', f*(d['heim']*s['heim'][a]+d['ambulant']*s['ambulant'][a])
    yield 'verdienst', 'lohn', f*d['lohn'][a]
    yield 'direkt', 'selbst', f*m['selbst']*s['selbst'][a]
    yield 'direkt', 'grenze', f*m['an_rv']*s['grenze'][a]
    yield 'direkt', 'weiter', -f*m['auszahlung']*s['weiter'][a]
    if not NETTOBASIS[a]:
        return
    vor = d['jahr'] <= ENDE
    if vor:
        yield 'laufend', 'lohn', m['an']*s['arbeit'][a]
    umlage = m['umlage'] if vor else d['primaer']
    pv = dict(bsw='pflege', linke='mehr', gruene='kapital').get(name, 'netto')
    arbeit = ARBEIT[a]/NETTOBASIS[a]
    for phase, anteil in (('_ohne', arbeit), ('_mit', 1-arbeit)):
        if anteil:
            q = anteil*s['netto'][a]
            yield 'direkt', pv+phase, f*m['privat_pv']*q
            yield 'laufend', 'netto'+phase, umlage*q
            yield 'schuldendienst', 'netto'+phase, dienst*q


def summen(name, dienst):
    """Vor der Rangaufteilung nach Konto und Verteilungsbasis bündeln."""
    raten = {z['jahr']: z['dienst'] for z in dienst if z['plan'] == 'basis'}
    konten = {g: defaultdict(float) for g in GEBURTEN}
    for d in querschnitte(name):
        j = d['jahr']
        pop = personen(j)
        for a in ALTERSJAHRE:
            g = j-a
            if g not in konten:
                continue
            start = max(START, g)
            bw = 1000*ueberleben(start-g, a)/pop[a]/(1+ZINS)**(j-start)
            bindung = .5**(max(0, j-max(START, g+20))/20)
            b = konten[g]
            for konto, key, wert in stroeme(name, d, a, raten.get(j, 0.)):
                if not wert:
                    continue
                b[konto, key] += wert*bw
                if konto == 'schuldendienst':
                    b['dienst_mrd', key] += wert
                vorzeichen = 1 if konto in ('rente', 'pflege', 'verdienst') else -1
                b['bindung', key] += vorzeichen*wert*bw*bindung
    return konten


@lru_cache(None)
def bezugsnetto(g):
    """Vergleichsmaßstab ab 20, mit gleicher Preisbasis, Überlebensquote und Abzinsung."""
    start = max(START, g)
    basis = profile('basis')
    summen = [0.]*len(P)
    for a in range(max(20, start-g+1), MAXALTER+1):
        j = g+a
        faktor = referenz(min(j, ENDE))['lohn']/50500*(1.03/1.02)**max(0, j-ENDE)
        bw = faktor*ueberleben(start-g, a)/(1+ZINS)**(j-start)
        q = ARBEIT[a]/NETTOBASIS[a]
        for i in range(len(P)):
            summen[i] += bw*(q*basis[i]['netto']+(1-q)*basis[i+len(P)]['netto'])
    return tuple(summen)


def verteilen(z, b):
    f = faktoren('basis')
    for i, (band, p) in enumerate(zip(BAENDER, P)):
        def betrag(k, fakt=f):
            return sum(x*fakt[key][i] for (konto, key), x in b.items() if konto == k)
        def saldo(fakt):
            return (sum(betrag(k, fakt) for k in KONTEN[:3])
                    -sum(betrag(k, fakt) for k in KONTEN[3:6]))
        def abstand(k, ersatz):
            return sum(x*(f[key][i]-ersatz(key)) for (konto, key), x in b.items() if konto == k)
        konten = {k: betrag(k) for k in KONTEN}
        # In der Summenspalte steht der Gruppenbetrag, nicht ein Pro-Kopf-Betrag.
        konten['dienst_mrd'] *= p
        netto = saldo(f)
        dienst = konten['schuldendienst']-z['schuldendienst']
        umlage = abstand('laufend', lambda key: f[key][i] if key == 'lohn' else 1.)
        bestand = abstand('schuldendienst', lambda key: f[key.replace('netto', 'positiv')][i])
        rechte = abstand('rente', lambda key: 1. if key in ('selbst', 'grenze') else f[key][i])
        selbst = saldo(dict(f, selbst=f['gleich']))
        bezug = bezugsnetto(z['geburt'])[i]
        pflege = konten['pflege']
        # Zwei entgegengesetzte Verteilungen des unveränderten Pflegebudgets.
        yield dict(partei=z['partei'], geburt=z['geburt'], band=band, anteil=p,
                   **konten, saldo=netto, mittel=z['saldo'], abweichung=netto-z['saldo'],
                   locker=saldo(faktoren('locker')), eng=saldo(faktoren('eng')),
                   beweglich=z['saldo']+abstand('bindung', lambda key: 1.),
                   pflege_unten=netto+pflege*(PFLEGE_UNTEN[i]-1), pflege_oben=netto+pflege*(PFLEGE_OBEN[i]-1),
                   dienst_kopf=netto+dienst, dienst_bestand=netto+bestand,
                   umlage_kopf=netto+dienst+umlage, rechte_gleich=netto-rechte,
                   selbst_gleich=selbst, bezugsnetto=bezug, prozent=100*netto/bezug)


def ausgaben(generationen):
    index = {(z['partei'], z['geburt']): z for z in generationen['jahrgaenge']}
    daten = []
    for name in REGELN:
        dienst = [z for z in generationen['schuldendienst'] if z['partei'] == name]
        for g, b in summen(name, dienst).items():
            z = index[name, g]
            gruppe = list(verteilen(z, b))
            for k in (*KONTEN, 'saldo', *PROBEN):
                ist = sum(x[k]*(1 if k == 'dienst_mrd' else x['anteil']) for x in gruppe)
                ziel = z['saldo'] if k in PROBEN else z[k]
                fordere(abs(ist-ziel) < 1e-6, 'Jahrgangsanschluss '+str((name, g, k)))
            daten.extend(gruppe)
    return dict(rangprofile=[z for v in VARIANTEN for z in profile(v)], vermoegensbilanz=daten)
