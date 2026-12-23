"""Vergleich identischer synthetischer Ausgangsfälle über ihre restliche Lebenszeit."""
from collections import defaultdict
from dataclasses import replace

from .basis import REGELN
from .finanzlast import HAUPT
from .haushaltslast import faelle, gruppen
from .lebenslauf import Person, person, pflegeanteil
from .rente import wechsel
from ..basis import quantil
from ..steuer.regeln import fordere

PROBEN = ('saldo', 'ohne_pflege', 'heimjahre', 'ohne_minimum', 'anrechnung', 'umlage',
          'bis2070', 'zins0', 'zins4', 'alter', 'luecke', 'transfer', 'mit_zeit')


def erwachsene(z, variante='start'):
    f = z.h.fall
    anteil = sum(p.brutto for p in f.erw)
    for i, p in enumerate(f.erw):
        gewicht = p.brutto/anteil if anteil else 1/len(f.erw)
        start = 55 if variante == 'alter' else 40
        if p.rente:
            start = 68 if variante == 'alter' or p.lohn else 75
        elif any(a.rente for a in f.erw):
            start = 62
        jahre = 35 if p.rente else 10 if p.gewinn else 40 if p.lohn > 667200 else 17
        if variante == 'luecke':
            jahre = max(5, jahre-10)
        yield Person(start, gewicht*max(0., z.netto/100), p.lohn/100, p.gewinn/100,
                     p.kapital/100, p.rente/100, jahre, 3 if f.alter and i == 0 else 0)


def bilanz(name, personen, kinder=()):
    d = defaultdict(float)
    for p in personen:
        for k, v in person(name, p).items():
            d[k] += v
    for a in kinder:
        for k, v in pflegeanteil(name, a, True).items():
            d[k] += v
    rente = d['stamm']+d['neu']+d['plus']+d['minimum']
    pflege = d['heim']+d['ambulant']+d['geld']
    kosten = d['rv']+d['pv']+d['rest']-d['rueck']
    saldo = rente+pflege+d['verdienst']-kosten
    d.update(mit_zeit=saldo+d['zeitwert'], rente=rente, pflege=pflege, kosten=kosten, saldo=saldo,
             ohne_pflege=saldo-pflege, heimjahre=saldo-pflege+d['heimdrei'],
             ohne_minimum=saldo-d['minimum'],
             anrechnung=saldo-.5*(rente+d['heim']+d['ambulant']),
             umlage=saldo+d['alternativ'], bis2070=saldo-d['spaet']-d['pflege_spaet'],
             zins0=d['null']+d['pflege_null'], zins4=d['hoch']+d['pflege_hoch'])
    return dict(d)


def vergleiche(name):
    for z in faelle():
        d = bilanz(name, erwachsene(z), z.h.fall.alter)
        # Grenzfall vollständiger Verrechnung, nur bei heutigem Bezug.
        d['transfer'] = (d['saldo']-d['rente']-d['heim']-d['ambulant']
                         if any(z.konto[7:11]) else d['saldo'])
        for k in ('alter', 'luecke'):
            d[k] = (bilanz(name, erwachsene(z, k), z.h.fall.alter)['saldo']
                    if name != 'referenz' else 0.)
        yield z, d


def auswerten(name):
    teil = defaultdict(list)
    for z, d in vergleiche(name):
        for g in gruppen(z):
            teil[g].append((z.w, d))
    for g, zeilen in teil.items():
        w = sum(a for a, _ in zeilen)
        def mittel(k):
            return sum(a*d[k] for a, d in zeilen)/w
        def anteil(test):
            return 100*sum(a for a, d in zeilen if test(d))/w
        proben = {k: mittel(k) for k in PROBEN}
        pos = anteil(lambda d: d['saldo'] > .005)
        neg = anteil(lambda d: d['saldo'] < -.005)
        yield dict(partei=name, gruppe=g, faelle=len(zeilen), **proben,
                   median=quantil([(d['saldo'], a) for a, d in zeilen], .5),
                   gewinn=pos, verlust=neg, gleich=100-pos-neg,
                   immer_plus=anteil(lambda d: all(d[k] > .005 for k in PROBEN)),
                   immer_minus=anteil(lambda d: all(d[k] < -.005 for k in PROBEN)),
                   **{k: mittel(k) for k in ('rente', 'stamm', 'neu', 'plus', 'minimum',
                       'pflege', 'heim', 'ambulant', 'geld', 'stunden', 'kosten', 'rv',
                       'pv', 'rest', 'rueck')})


def beispiele(name):
    # Gleiche Einheiten für alle Parteien. Zusätzliche Fälle mit geändertem Rentenbeginn.
    normal = Person(40, 33000, 50500)
    faelle = {
        'durchschnitt': (normal,),
        'paar': (replace(normal, kinder=3), Person(40, 19000, 25250, jahre=30)),
        'hoch': (Person(40, 90000, 150000, kapital=6000),),
        'selbst': (Person(40, 33000, gewinn=50500, jahre=10),),
        'kleine_rente': (Person(75, 12000, rente=10800, jahre=32),),
        'hohe_rente': (Person(75, 23500, rente=27600, jahre=42),),
    }
    for fall, personen in faelle.items():
        d = bilanz(name, personen, (6, 10) if fall == 'paar' else ())
        yield dict(partei=name, fall=fall, vor=67 if not personen[0].rente else '',
                   nach=67 if not personen[0].rente else '', **d)
    for _, vor, nach, ep in wechsel(name, HAUPT.pfad):
        jahre = 40 if nach == 60 else 45 if vor == 65 else 38
        p = Person(55, 33000*ep, lohn=50500*ep, jahre=jahre, vor=vor, nach=nach)
        d = bilanz(name, (p,))
        fest = bilanz(name, (replace(p, nach=vor),))
        yield dict(partei=name, fall='wechsel', vor=vor, nach=nach, **d,
                   ohne_wechsel=fest['saldo'], differenz=d['saldo']-fest['saldo'])


def ausgaben():
    gruppen, muster = [], []
    for name in REGELN:
        gruppen.extend(auswerten(name))
        muster.extend(beispiele(name))
    fordere(len(gruppen) == 21*len(REGELN), 'Lebensverläufe')
    return dict(lebensbilanz=gruppen, lebensfaelle=muster)
