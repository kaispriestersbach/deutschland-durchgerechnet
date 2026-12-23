"""Nach Ende der Programme gelten Referenzregeln. Bereits entstandene Rechte bleiben."""
from dataclasses import replace
from itertools import islice

from .ansprueche import ENDE, MAXALTER, jahrespfad, ueberleben
from .basis import ALTER, kohorten, referenz
from .finanzlast import HAUPT, WEGE, finanzieren, grundlage
from .jahrgaenge import ALTERSJAHRE, querschnitte, rentenrechte, schluessel
from .lebenslauf import START
from .modell import lauf
from .rente import wechsel
from ..steuer.regeln import fordere


def zugang(name, bis, j):
    """Nur schon getroffene Entscheidungen. Überlebende aus dem letzten aktiven Jahr."""
    r = referenz(min(j, ENDE))
    rv, lohn = [0.]*len(ALTERSJAHRE), [0.]*len(ALTERSJAHRE)
    basis = 0.
    for q, vor, nach, ep in wechsel(name, HAUPT.pfad):
        anfang = min(vor, nach)
        for a in range(anfang, anfang+bis-START):
            b = a+j-bis
            if b > MAXALTER:
                continue
            masse = ALTER[2, bis][a]*.85*q*ueberleben(a, b)
            diff = int(b >= nach)-int(b >= vor)
            if diff:
                punkte = diff*(40 if nach == 60 else 45 if vor == 65 else 38)*ep
            else:
                punkte = (nach-vor)*.8*ep+(38*.06 if nach > vor else 0)
            rv[b] += masse*punkte*r['standard']/45*.012
            verdienst = -masse*diff*.8*.85*r['lohn']/1000
            basis += verdienst
            lohn[b] += verdienst*.70
    return rv, lohn, basis


def befristet(name, bis):
    fordere(START < bis <= 2045, 'Stichtag außerhalb des Wanderungspfads')
    for d in islice(querschnitte(name), bis-START):
        schuld = d['m']['schuld']
        yield d
    # Bestehende Wanderungsepisoden entwickeln sich nach Referenzregeln weiter.
    t = replace(HAUPT.pfad, wanderung_bis=bis)
    folge = list(lauf('referenz', t, ENDE, wanderungsquelle=name))
    ref = jahrespfad('referenz', HAUPT.pfad)
    rechte = rentenrechte(name, bis=bis, folgepfad=folge, probe=t)
    for j, brutto, ersatz, neu, gruppen in islice(rechte, bis-START, None):
        y = min(j, ENDE)
        f = (1.03/1.02)**(j-y)
        r = referenz(y)
        rv, lohn, basis = zugang(name, bis, j)
        # KV-Zuschuss, Pflegebeitrag und ersetzter Teil der Pension.
        faktor = 1+r['kv']/r['renten']-12.53/363.30335
        primaer = (brutto+sum(rv)*f)*faktor-ersatz
        if j <= ENDE:
            z, null = folge[j-2026], ref[j-2026]
            # Der interne Beitrag von der Pflege- zur Rentenkasse fällt heraus.
            pflege = z['pv_ausgaben']-null['pv_ausgaben']-(z['pflege_an_rv']-null['pflege_an_rv'])
            basis += kohorten(name, j, t)[2]*r['lohn']/50500
            primaer += pflege-basis*(r['satz']+.036)
            daten = dict(grundlage('referenz')[j-2026], partei=name, primaer=primaer)
            m = finanzieren(daten, WEGE['mix'], schuld)
            schuld = m['schuld']
        yield dict(jahr=j, m=m, anteil=schluessel(y), f=f, niveau=0., zugang=rv, lohn=lohn,
                   neu=neu, primaer=primaer, rechte=gruppen, pauschal=0., mindest=0.,
                   brutto=brutto, ersatz=ersatz, heim=0., ambulant=0.)
