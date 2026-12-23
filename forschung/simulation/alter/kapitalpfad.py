"""Jährliche Differenzen in Euro 2025. Gemeinsame Gegenfinanzierung über alle Erwachsenen."""
from bisect import bisect_right
from collections import defaultdict
from functools import lru_cache

from .ansprueche import ENDE, MAXALTER, ueberleben
from .basis import REGELN, lesen, referenz
from .generationen import schuldendienst
from .jahrgaenge import ARBEIT, GEBURTEN, NETTOBASIS, personen, querschnitte
from .lebenslauf import NETTO, START, ZINS
from .steuerbruecke import BAENDER, FELDER, P, PHASEN, PUNKTE, RENTEN
from .vermoegen import faktoren, stroeme
from ..steuer.regeln import fordere
from ...programmauftrag.r2.erbe import Erwerb, berechnen
from ...programmauftrag.r2.modell import Modell

SPAREN = (.01, .04, .07, .10, .13, .18)
KLEIN = (.10, .15, .20, .25, .30, .35)
GROSS = (.005, .01, .02, .04, .08, .15)
ERBALTER = 55
FAELLE = (0, 50000, 600000)
PROBEN = ('basis', 'kopf', 'ohne_erbe', 'ohne_sparen', 'zins0', 'zins4')
FELDER_BW = ('steuern', 'transfers', 'sv', 'bereinigung', 'rentenfolge', 'erbschaft',
             'ertrag', 'kapitalfolge', 'abgabe', 'finanzierung')


@lru_cache(None)
def erbe(p, betrag, firma=False, alternativ=False):
    fall = Erwerb('Übergang', 'Kind', betrag, betrieb=firma)
    return berechnen(fall, '' if p == 'referenz' else p, parameter(), alternativ)


@lru_cache(None)
def parameter():
    return Modell().w


@lru_cache(None)
def raten(p, betrag, alter):
    """Übertragung zum Jahresende. Offene Forderung bei Tod aus dem Nachlass bedienen."""
    t = alter-ERBALTER
    if not betrag or t < 0:
        return 0., 0., 0.
    z = erbe(p, betrag)
    if t >= z['Jahre']:
        return 0., 0., 0.
    rate = z['Letzte_Rate'] if t+1 == z['Jahre'] else z['Erste_Zahlung']
    rest = z['Steuerschuld']-t*z['Erste_Zahlung']-rate
    fordere(rest >= 0, 'Negative Erbschaftsteuerforderung')
    ausgleich = rest*(1-ueberleben(alter, alter+1))
    return rate/100, rest/100, ausgleich/100


def interpolieren(x, werte, punkte=PUNKTE):
    if not punkte[0] <= x <= punkte[-1]:
        raise ValueError('Außerhalb des Kurvenbereichs '+str(x))
    i = min(len(punkte)-2, bisect_right(punkte, x)-1)
    return werte[i]+(werte[i+1]-werte[i])*(x-punkte[i])/(punkte[i+1]-punkte[i])


def tabellen():
    def index(r):
        return r['partei'], PHASEN.index(r['rentenbezug']), BAENDER.index(r['band'])
    direkt = {index(z): z for z in lesen('ergebnisse/steueranschluss')}
    kurven = defaultdict(list)
    for z in lesen('ergebnisse/zusatzkurven'):
        liste = kurven[index(z), z['art']]
        punkte = RENTEN if z['art'] == 'rente' else PUNKTE
        fordere(int(z['basis']) == punkte[len(liste)], 'Reihenfolge der Stützstellen')
        liste.append(float(z['euro']))
    return direkt, kurven


def profile(p, direkt, kurven):
    netto = {(z['rentenbezug'], z['band']): float(z['netto'])
             for z in lesen('ergebnisse/rangprofile') if z['variante'] == 'basis'}
    for a in range(20, MAXALTER+1):
        q = ARBEIT[a]/NETTOBASIS[a]
        for i, band in enumerate(BAENDER):
            def mix(x, y):
                return q*x+(1-q)*y
            def feld(k):
                if p == 'referenz':
                    return 0.
                return mix(*(float(direkt[p, phase, i][k]) for phase in range(2)))
            def kurve(name, art):
                return tuple(mix(x, y) for x, y in zip(kurven[(name, 0, i), art],
                                                       kurven[(name, 1, i), art]))
            basis = mix(*(netto[phase, band] for phase in PHASEN))
            kosten = (sum(feld(k) for k in FELDER[:4]), sum(feld(k) for k in FELDER[5:]),
                      feld('sv'), feld('korrektur_an'))
            last = kurve(p, 'bestand')
            fordere(abs(last[0]-feld('abgabe')) < 2e-6, 'Bestandsanschluss')
            zinsen = {s: (kurve('referenz', str(s)), kurve(p, str(s))) for s in (0, 2, 4)}
            yield (a, i), (basis, kosten, feld('ag')-feld('korrektur_ag'), last, zinsen,
                           kurven[(p, 1, i), 'rente'])


def jahresdaten(p, daten, *, pfad=None, wechsel=None):
    """Die Jahresflüsse aus #82 und die festen Steuerblöcke nur einmal je Szenario bilden."""
    fakt = faktoren('basis')
    plan = {}
    for d in (querschnitte(p) if pfad is None else pfad):
        j = d['jahr']
        if wechsel is not None and j > wechsel[0]:
            daten = wechsel[1]
        if j == ENDE:
            plan = {r['jahr']: r['dienst'] for r in schuldendienst(p, 'basis', d['m']['schuld'])}
        skala = referenz(min(j, ENDE))['lohn']/50500*d['f']
        zellen = []
        for a in range(20, MAXALTER+1):
            n, g = personen(j)[a], j-a
            start = max(START, g)
            bw = ueberleben(start-g, a)/(1+ZINS)**(j-start)
            teile = [(k, fakt[key], x*1000/n) for k, key, x in stroeme(p, d, a, plan.get(j, 0.)) if x]
            for i, anteil in enumerate(P):
                grund, kosten, ag, last, zinsen, rente = daten[a, i]
                alt = sum((x if k in ('rente', 'pflege', 'verdienst') else -x)*f[i]
                          for k, f, x in teile)
                rv = sum(x*f[i] for k, f, x in teile if k == 'rente')
                folge = interpolieren(rv/NETTO/skala, rente, RENTEN)*skala
                fix = tuple(x*skala for x in kosten)+(folge,)
                zellen.append((a, i, g, n*anteil, bw, grund*skala, alt, fix, ag*skala, last, zinsen))
        yield j, skala, zellen


def zweige(g, a, i, probe):
    if probe == 'ohne_erbe' or g+ERBALTER <= START or a < ERBALTER:
        return ((0, 1.),)
    return ((0, 1-KLEIN[i]-GROSS[i]), (50000, KLEIN[i]), (600000, GROSS[i]))


FREIBETRAG = 15000


def jahr(p, probe, j, skala, zellen, bestand, konten, bedingt, *, bis=None, kredit=None, extern=0.):
    zins = 0 if probe == 'zins0' else 4 if probe == 'zins4' else 2
    zeilen = []
    haushalt = arbeitgeber = basis = 0.
    for a, i, g, masse, bw, netto, alt, fix, ag, last, zinsen in zellen:
        steuer0, steuer1 = zinsen[zins]
        umlage = 1. if probe == 'kopf' else netto
        if probe == 'frei':
            umlage = max(0., netto-FREIBETRAG*skala)
        basis += masse*umlage
        arbeitgeber += masse*ag
        for betrag, q in zweige(g, a, i, probe):
            vorher = 0 if a == ERBALTER else betrag
            v0, v1 = bestand.get((g, i, vorher), (0., 0.))
            rate0, rest0, tod0 = raten('referenz', betrag, a)
            # Maßgeblich bleibt das Recht bei der Übertragung, auch für spätere Raten.
            recht = p if bis is None or g+ERBALTER <= bis else 'referenz'
            rate1, rest1, tod1 = raten(recht, betrag, a)
            erbschaft = rate0-rate1+tod0-tod1
            r0, r1 = v0*zins/100, v1*zins/100
            k0 = interpolieren(v0/skala, steuer0)*skala
            k1 = interpolieren(v1/skala, steuer1)*skala
            abgabe = interpolieren(v1, last)
            fiskal = sum(fix)+erbschaft+k1-k0-abgabe
            haushalt += masse*q*fiskal
            zeilen.append((g, a, i, betrag, q, bw, umlage, netto, alt, fix, v0, v1, r0, r1,
                           k0, k1, abgabe, erbschaft, rate0, rate1, rest0, rest1))
    # Eine einheitliche Zusatzumlage für die gesamte Bevölkerung des Kalenderjahrs.
    # Vorzeichen des Arbeitgeberbeitrags wie in #81. Überschüsse werden erstattet.
    # Nur Mittel von außerhalb der Haushalte zusätzlich abziehen (Mrd. → Mio.).
    bedarf = haushalt-arbeitgeber-1000*extern
    if kredit is not None:
        bedarf = kredit(j, bedarf/1000)*1000
    fordere(basis > 0, 'Leere Umlagebasis')
    satz = bedarf/basis
    neu, gedeckt = {}, 0.
    for (g, a, i, betrag, q, bw, umlage, netto, alt, fix, v0, v1, r0, r1, k0, k1, abgabe,
         erbschaft, rate0, rate1, rest0, rest1) in zeilen:
        finanzierung = satz*umlage
        gedeckt += personen(j)[a]*P[i]*q*finanzierung
        spar = SPAREN[i] if a < 67 and probe != 'ohne_sparen' else 0.
        # Anlage aus laufendem Netto. Bei Verlusten werden Rücklagen aufgebraucht.
        ein0 = netto+r0+k0
        ein1 = netto+alt+sum(fix)+r1+k1-abgabe-finanzierung
        erwerb = betrag if a == ERBALTER else 0
        ende0 = v0+erwerb-rate0+min(ein0, spar*ein0)
        ende1 = v1+erwerb-rate1+min(ein1, spar*ein1)
        fordere(min(ende0, ende1) >= 0., 'Ungedeckter Fehlbetrag')
        if a < MAXALTER:
            neu[g, i, betrag] = ende0, ende1
        if g not in GEBURTEN:
            continue
        x = konten[g, i]
        zahlung = ein1-ein0-alt+erbschaft
        x['zusatz'] += q*bw*zahlung
        if probe != 'basis':
            continue
        for feld, wert in zip(FELDER_BW, (*fix, erbschaft, r1-r0, k1-k0, -abgabe, -finanzierung)):
            x[feld] += q*bw*wert
        if a in (67, 80):
            x['referenz'+str(a)] += q*(ende0-rest0)
            x['reform'+str(a)] += q*(ende1-rest1)
        if g+ERBALTER > START:
            if a < ERBALTER:
                x['vor_erbe'] += bw*zahlung
            else:
                bedingt[g, i, betrag] += bw*zahlung
    fordere(abs(gedeckt-bedarf) < 1e-5, 'Gegenfinanzierung')
    return neu, dict(partei=p, variante=probe, jahr=j, haushalte_mrd=haushalt/1000,
                     beitrag_ag_mrd=arbeitgeber/1000, umlage_mrd=gedeckt/1000, satz=satz)
