"""Verbleibende Lebenszeit der heutigen Erwachsenen. Euro 2025, Differenz zum selben Fall."""
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache

from .ansprueche import ENDE, MAXALTER, jahrespfad, ueberleben, wert
from .basis import ALTER, REGELN, referenz
from .finanzlast import HAUPT, pfad
from .haushaltslast import faelle, gewichte, merkmale, schluessel
from .pflege import GRUPPEN, GRENZEN, STUNDEN
from .rente import ABZUG, zusatz
from ..steuer.bestand import ZIELE
from ..steuer.regeln import fordere

START = 2025
NETTO = 1-ABZUG
ZINS = .02


@lru_cache(None)
def basen():
    """Exakt die Nenner aus haushaltslast.verteilung, ohne 45 Kopien der Profile."""
    zellen = defaultdict(lambda: defaultdict(float))
    for z in faelle():
        gruppe = zellen[merkmale(z)]
        for k, v in schluessel(z).items():
            gruppe[k] += v*z.w/1000
    ergebnis = {}
    for j in range(START+1, ENDE+1):
        w = gewichte(j)
        ergebnis[j] = {k: sum(w[g]*d[k] for g, d in zellen.items())
                       for k in next(iter(zellen.values()))}
    return ergebnis


@lru_cache(None)
def risiko(alter):
    """Erwartete SPV-Exposition je Person, keine Eintrittswahrscheinlichkeit."""
    for g, a, b in zip(GRUPPEN, GRENZEN, GRENZEN[1:]):
        if a <= min(alter, 100) < b:
            n = sum(ALTER[2, START][a:b])*1e6
            def je(art, gewichte):
                return sum(int(g[art+str(i)])*w for i, w in enumerate(gewichte, 1))/n
            return je('a', (1,)*5), je('h', (1,)*5), je('a', STUNDEN)*52
    raise ValueError(alter)


@dataclass(frozen=True)
class Jahr:
    jahr: int
    index: float
    punkt: float
    basis: float
    satz: float
    selbst: float
    grenze: float
    pv: float
    weiter: float
    umlage: float
    lohn: float
    alternativ: float
    heim: float
    geld: float
    ambulant: float


@lru_cache(None)
def kalender(name):
    """Preise je Euro der Verteilungsschlüssel. Nach 2070 konstante relative Belastung."""
    t = HAUPT.pfad
    pv = dict(bsw='pflege', linke='mehr', gruene='kapital').get(name, 'netto')
    mix, umlage = list(pfad(name, 'mix')), list(pfad(name, 'umlage'))
    konto = jahrespfad(name, t)
    jahre = []
    for j in range(2026, START+MAXALTER+1):
        y = min(j, ENDE)
        i = y-2026
        m, u, p, b = mix[i], umlage[i], konto[i], basen()[y]
        r = referenz(y)
        f = (1.03/1.02)**(j-y)
        index = r['lohn']/50500*f
        jahre.append(Jahr(
            j, index, 1000*wert(j, name, t), 1000*wert(j, 'referenz', t), r['satz'],
            f*m['selbst']/b['selbst'], f*m['an_rv']/b['grenze'],
            f*m['privat_pv']/b[pv], f*m['auszahlung']/b['weiter'],
            f*m['umlage']/b['netto'], f*m['an']/b['lohn'], f*u['umlage']/b['netto'],
            p['uebernahme']*1000/p['stationaer']*f, p['pflegegeld']*1000/p['ambulant']*f,
            p['ambulant_extra']*1000/p['ambulant']*f))
    return tuple(jahre)


@dataclass(frozen=True)
class Person:
    alter: int
    netto: float
    lohn: float = 0.
    gewinn: float = 0.
    kapital: float = 0.
    rente: float = 0.
    jahre: int = 40
    kinder: int = 0
    vor: int = 67
    nach: int = 67
    # Option für ausdrücklich angenommene Versicherungsverläufe.
    punkte: float = None


@lru_cache(None)
def pflegeanteil(name, start, kind=False):
    """Barwerte separat, bei Kindern bis zum Auszug. Stunden bleiben undiskontiert."""
    geld = heim = ambulant = zeit = zeitwert = spaet = drei = null = hoch = 0.
    ende = 17 if kind else MAXALTER
    for z in kalender(name)[:ende-start]:
        n = z.jahr-START
        a = start+n
        amb, stat, stunden = risiko(a)
        s = ueberleben(start, a)
        w = s/(1+ZINS)**n
        x, y, h = amb*z.geld, amb*z.ambulant, stat*z.heim
        geld += w*x
        ambulant += w*y
        heim += w*h
        zeit += s*stunden*float(REGELN[name]['hilfe'])
        zeitwert += w*stunden*float(REGELN[name]['hilfe'])*15
        spaet += w*(x+y+h)*(z.jahr > ENDE)
        null += s*(x+y+h)
        hoch += s*(x+y+h)/1.04**n
        # Drei Heimpflegejahre bei Überleben, sonst keine Pflege. Nur Pflegeanteil.
        if 85 <= a <= 87:
            eigen = (1583, 1303, 931)[a-85]*z.index
            art = REGELN[name]['heim']
            deckel = 1000*(1.03/1.02)**max(0, z.jahr-ENDE)
            drei += 12*w*(eigen if art == 'voll' else max(0., eigen-deckel) if art == 'deckel' else 0.)
    return dict(geld=geld, heim=heim, ambulant=ambulant, stunden=zeit, pflege_spaet=spaet,
                heimdrei=drei, zeitwert=zeitwert, pflege_null=null, pflege_hoch=hoch)


def aufschlag(name, z, ep, jahre):
    _, plus, luecke, anteil = zusatz(name, z.punkt*45/12, jahre, 0,
                                    ep/max(1, jahre), HAUPT.pfad)
    return 12*NETTO*plus, 12*NETTO*luecke*anteil


def stroeme(name, p):
    """Einzelperson je Überlebensjahr. Kein Vorwegnehmen späterer Rentenzahlungen."""
    fordere(0 <= p.alter < MAXALTER and p.jahre > 0 and
            (p.rente or p.alter < min(p.vor, p.nach)), 'Start vor Zugang oder Bestand')
    alt = bool(p.rente)
    selbst = min(96600, p.gewinn)
    lohn = p.lohn if p.lohn > 6672 else 0.
    oben = min(96600, max(0., lohn-96600))
    ep = min(96600, lohn)/50500
    basis = p.punkte if p.punkte is not None else p.jahre*(ep if lohn else .8 if selbst else .65)
    if alt:
        basis = p.rente/kalender(name)[0].basis
    basis += p.kinder
    delta = p.nach-p.vor
    geaendert = basis+delta*.8*ep+(.06*basis if delta > 0 else 0)
    q = float(REGELN[name]['selbst'])/ZIELE['Selbständige Mio.'] if selbst else 0.
    neue_jahre = sum(min(1., n/10) for n in range(1, p.nach-p.alter)) if q else 0.
    punkte = 0.
    for z in kalender(name)[:MAXALTER-p.alter]:
        a = p.alter+z.jahr-START
        bezug = alt or a >= p.nach
        vorher = alt or a >= p.vor
        arbeit = not bezug or (alt and a < 70)
        rv = 0.
        if not bezug:
            rv = selbst*z.selbst+oben*z.grenze
            punkte += (rv+oben*z.grenze)/(z.satz*50500*z.index)
        ref = basis*z.basis*vorher
        stamm = (geaendert*z.punkt*bezug-ref)*NETTO
        neu = plus = minimum = 0.
        if bezug:
            neu = punkte*z.punkt*NETTO
            jahre = p.jahre+p.kinder+delta
            plus, minimum = aufschlag(name, z, geaendert+(0 if selbst else punkte), jahre)
            if q:
                # Bedingter Rentenanspruch nur in der einbezogenen Teilgruppe.
                _, mit = aufschlag(name, z, geaendert+punkte/q, jahre+neue_jahre)
                minimum += q*(mit-minimum)
        # Arbeitsverzicht bzw. zusätzlicher Verdienst nur im Zugangsexperiment.
        verdienst = (vorher-bezug)*.8*.70*p.lohn*z.index
        netto = p.netto
        if not alt and bezug:
            netto = basis*z.basis*NETTO/z.index+p.kapital
        # Die Bemessung folgt beim Zugangswechsel dem Rentenstatus im Szenario.
        bezugsbasis = basis*z.basis*bezug/z.index
        b = p.kapital
        if name == 'bsw':
            b = min(66150, bezugsbasis)+arbeit*(min(66150, lohn)/2+min(66150, selbst))
        elif name == 'linke':
            b += max(0., bezugsbasis-66150)+arbeit*max(0., lohn+p.gewinn-66150)
        elif name == 'spd':
            b = netto
        pv = z.pv*b
        rueck = z.weiter*lohn if alt and arbeit else 0.
        rest = z.umlage*netto+z.lohn*min(96600, lohn)*arbeit
        yield z.jahr, stamm, neu, plus, minimum, verdienst, rv, pv, rueck, rest, z.alternativ*netto


def person(name, p):
    stamm = neu = plus = minimum = verdienst = rv = pv = rueck = rest = 0.
    spaet = null = hoch = alternativ = 0.
    for j, s, e, k, m, l, r, v, u, f, t in stroeme(name, p):
        n = j-START
        leben = ueberleben(p.alter, p.alter+n)
        w = leben/(1+ZINS)**n
        stamm += w*s
        neu += w*e
        plus += w*k
        minimum += w*m
        verdienst += w*l
        rv += w*r
        pv += w*v
        rueck += w*u
        rest += w*f
        saldo = s+e+k+m+l-r-v+u-f
        null += leben*saldo
        hoch += leben*saldo/1.04**n
        spaet += w*saldo*(j > ENDE)
        alternativ += w*(f-t)
    return dict(stamm=stamm, neu=neu, plus=plus, minimum=minimum, verdienst=verdienst,
                rv=rv, pv=pv, rueck=rueck, rest=rest, spaet=spaet, null=null, hoch=hoch,
                alternativ=alternativ, **pflegeanteil(name, p.alter))
