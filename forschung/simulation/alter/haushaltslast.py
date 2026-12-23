"""Verteilung der Finanzierungsseite auf dieselben synthetischen Profile wie in #80."""
from collections import defaultdict
from functools import lru_cache

from .basis import ALTER, erwerb, referenz
from .finanzlast import WEGE
from ..basis import quantil
from ..steuer.bestand import bestand
from ..steuer.regeln import fordere
from ..steuer.vergleich import raenge, referenzzeilen


@lru_cache(None)
def faelle():
    return tuple(raenge(list(referenzzeilen(bestand()))))


def merkmale(z):
    p = z.h.fall.erw
    return (len(p)+len(z.h.fall.alter), sum(x.lohn+x.gewinn > 0 for x in p),
            sum(x.rente > 0 for x in p))


def gewichte(j, statisch=False):
    """Erhalte die Familienverbände. Passe nur drei Randverteilungen gemeinsam an."""
    zellen = defaultdict(float)
    for z in faelle():
        zellen[merkmale(z)] += z.w
    if statisch:
        return {key: 1. for key in zellen}
    start, neu = ALTER[2, 2025], ALTER[2, j]
    def menge(i):
        return sum(k[i]*x for k, x in zellen.items())
    ziel = (sum(neu), menge(1)*erwerb(neu)/erwerb(start),
            menge(2)*sum(neu[65:])/sum(start[65:]))
    vorher = zellen.copy()
    # Multiplikative Anpassung für nicht binäre Merkmale. Dieselbe Gewichtung je Partei.
    for _ in range(500):
        for i, soll in enumerate(ziel):
            faktor = (soll/menge(i))**(1/max(k[i] for k in zellen))
            for k in zellen:
                zellen[k] *= faktor**k[i]
        if max(abs(menge(i)-s) for i, s in enumerate(ziel)) < 1e-8:
            return {k: zellen[k]/vorher[k] for k in zellen}
    raise ValueError('Haushaltsgewichte konvergieren nicht')


def schluessel(z):
    erw = z.h.fall.erw
    # Die Grenzen des Basisjahres bleiben relativ zur Lohnskala konstant.
    lohn = [a.lohn/100 if a.lohn > 667200 else 0. for a in erw]
    selbst = [a.gewinn/100 for a in erw]
    rente = [a.rente/100 for a in erw]
    kapital = sum(a.kapital for a in erw)/100
    netto = max(0., z.netto/100)
    pflege = sum(min(x, 66150)/2 for x in lohn)+sum(min(x, 66150) for x in selbst+rente)
    mehr = kapital+sum(max(0., x-66150) for x in lohn+selbst+rente)
    weiter = sum(x for x, r in zip(lohn, rente) if r)
    return dict(netto=netto, lohn=sum(min(x, 96600) for x in lohn),
                selbst=sum(min(x, 96600) for x in selbst),
                grenze=sum(min(96600, max(0., x-96600)) for x in lohn),
                pflege=pflege, kapital=kapital, mehr=mehr, weiter=weiter)


def gruppen(z):
    f = z.h.fall
    yield 'Gesamt'
    yield z.dezil
    yield f.typ
    if any(z.konto[7:11]):
        yield 'Transferbezug'
    if any(a.rente for a in f.erw):
        yield 'Rentenbezug'
    if any(a.gewinn for a in f.erw):
        yield 'Selbststaendig'
    if any(a.lohn > 667200 for a in f.erw):
        yield 'Beschaeftigte'


@lru_cache(None)
def verteilung(j, statisch=False):
    faktoren = gewichte(j, statisch)
    w = [z.w*faktoren[merkmale(z)] for z in faelle()]
    netto = [z.netto/100*referenz(j)['lohn']/50500 for z in faelle()]
    gruppen_ids = defaultdict(list)
    roh = []
    for i, z in enumerate(faelle()):
        roh.append(schluessel(z))
        for g in gruppen(z):
            gruppen_ids[g].append(i)
    anteile = {}
    for k in roh[0]:
        basis = sum(v*h[k] for v, h in zip(w, roh))/1000
        fordere(basis > 0, 'Verteilung '+k)
        anteile[k] = [h[k]/basis for h in roh]
    return w, netto, gruppen_ids, anteile


def verteilen(z, statisch=False):
    w, netto, ids, v = verteilung(z['jahr'], statisch)
    name = z['partei']
    pv = dict(bsw='pflege', linke='mehr', gruene='kapital').get(name, 'netto')
    def verteile(*terme):
        teile = [0.]*len(w)
        for k, wert in terme:
            if abs(wert) > 1e-12:
                teile = [x+wert*y for x, y in zip(teile, v[k])]
        return teile
    direkt = verteile(('selbst', -z['selbst']), ('grenze', -z['an_rv']),
                      (pv, -z['privat_pv']), ('weiter', z['auszahlung']))
    anteil = WEGE[z['weg']].weitergabe
    zusatz = verteile(('netto', -z['umlage']), ('lohn', -z['an']-anteil*z['ag']),
                      ('grenze', -anteil*z['ag_rv']), ('lohn', -anteil*z['ag_pv']))
    # Persönliche Steuerminderung ohne Abzug der allgemeinen Netto-Umlage.
    quote = WEGE[z['weg']].abzug_priv
    zusatz = [b-quote*(a+b+z['umlage']*f) for a, b, f in zip(direkt, zusatz, v['netto'])]
    gesamt = [a+b for a, b in zip(direkt, zusatz)]
    for reihe, ziel in ((direkt, -z['privat_direkt']), (gesamt, z['netto'])):
        fordere(abs(sum(x*y for x, y in zip(w, reihe))/1000-ziel) < 1e-7, 'Haushaltslast')
    for g, index in ids.items():
        masse = sum(w[i] for i in index)
        def mittel(x):
            return sum(w[i]*x[i] for i in index)/masse
        def anteil_mio(test):
            return sum(w[i] for i in index if test(i))*100/masse
        yield dict(partei=name, jahr=z['jahr'], weg=z['weg'], gruppe=g, mio=masse,
                   ausgang=mittel(netto), direkt=mittel(direkt), zusatz=mittel(zusatz),
                   netto=mittel(gesamt), prozent=100*mittel(gesamt)/mittel(netto),
                   median=quantil([(gesamt[i], w[i]) for i in index], .5),
                   belastet=anteil_mio(lambda i: gesamt[i] < -.005),
                   entlastet=anteil_mio(lambda i: gesamt[i] > .005),
                   unter_null=anteil_mio(lambda i: netto[i] >= 0 > netto[i]+gesamt[i]))
