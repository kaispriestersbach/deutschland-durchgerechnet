"""Reformdifferenzen zur allgemeinen Rentenversicherung. Kohorten in Millionen."""
from functools import lru_cache

from .basis import ALTER, referenz

# Anteil, eigene Jahre, Kinderjahre, Entgeltpunkte pro Erwerbsjahr.
BIOGRAFIEN = ((.12, 17, 3, .65), (.18, 30, 3, .7), (.10, 40, 0, .8),
              (.25, 45, 0, 1.), (.35, 38, 0, 1.2))
ABZUG = .1215


def zusatz(name, standard, jahre, kinder, punkte, t):
    brutto = (jahre*punkte+kinder)*standard/45
    pauschal = 120 if name == 'bsw' and t.anhebung else 0
    grenze = quote = 0.
    if t.mindest:
        if name == 'bsw':
            grenze = 1500 if jahre+kinder >= 40 else 1300 if jahre+kinder >= 30 else 1200
            quote = float(jahre+kinder >= 15)
        if name == 'gruene' and jahre+kinder >= 30:
            grenze, quote = 1200, .5
        if name == 'linke':
            grenze, quote = 1400/(1-ABZUG), .35
    aufstockung = max(0., grenze-brutto-pauschal)
    return brutto, pauschal, aufstockung, quote


def wechsel(name, t):
    # Anteil des gesamten Jahrgangs, Zugang vorher und nachher, Punkte je Erwerbsjahr
    if not t.ueberleitung:
        return []
    if name == 'linke':
        return [(.25*t.frueh, 65, 60, 1.), (.10*t.frueh, 67, 60, .8),
                (.75-.10*t.frueh, 67, 65, 1.)]
    if name in ('afd', 'bsw'):
        return [(.25*t.frueh, 65, 63, 1.)]
    if name == 'fdp':
        return [(.1, 67, 68, 1.)]
    return []


def zugang(name, j, pop, standard, t):
    zahlende = renten = ausgabe = 0.
    for q, vor, nach, ep in wechsel(name, t):
        for a in range(min(vor, nach), min(101, j-2026+min(vor, nach)+1)):
            # Kein rückwirkender Wechsel bereits abgeschlossener Rentenzugänge.
            masse = pop[a]*.85*q
            diff = int(a >= nach)-int(a >= vor)
            zahlende -= masse*diff*.8
            renten += masse*diff
            if diff:
                punkte = (40 if nach == 60 else 45 if vor == 65 else 38)*ep
                ausgabe += masse*diff*punkte*standard/45*.012
            else:
                # Weniger Beitragsjahre bei Vorziehung. Ein Jahr Aufschub mit Zuschlag.
                aenderung = (nach-vor)*.8*ep + (38*.06 if nach > vor else 0)
                ausgabe += masse*aenderung*standard/45*.012
    return zahlende, renten, ausgabe


@lru_cache(None)
def pool(j, variante):
    return sum(ALTER[variante, j][25:67])


def einbezug(regel, j, t, standard):
    zahl = punkte = beamte = 0.
    alter = 65 if regel['partei'] == 'linke' and t.ueberleitung else 67
    for art, beginn, ep in (('selbst', 2026, .8), ('beamte', int(regel['start_beamte']), 1.1)):
        ziel = float(regel[art])*t.kreis
        if not ziel or j < beginn or (art == 'beamte' and not t.beamte):
            continue
        # Auf alle Jahrgänge verteilt, jährlich zehn Prozentpunkte mehr im neuen System.
        def quote(y, a):
            if art == 'beamte' and t.nur_einstellungen:
                return float(j-a+25 >= beginn)
            return min(1., max(0., (y-beginn+1)/10))
        for a in range(25, min(101, alter+j-beginn)):
            masse = ALTER[t.variante, j][a]*ziel/pool(2025, t.variante)
            if a < alter:
                zahl += masse*quote(j, a)
                if art == 'beamte':
                    beamte += masse*quote(j, a)
            else:
                punkte += masse*ep*sum(quote(y, a) for y in range(max(beginn, j-a+25), j-a+alter))
    return zahl, beamte, (.8*zahl+.3*beamte), punkte*standard/45*.012


def niveau(name, regel, r, t):
    ziel = float(regel['niveau'])
    if name in ('afd', 'bsw', 'union') and t.niveau:
        ziel = t.niveau
    return max(r['niveau'], ziel)


def rente(name, regel, j, pop, t):
    r = referenz(j)
    stufe = niveau(name, regel, r, t)
    standard = r['standard']*stufe/r['niveau']
    zusatz_jobs, vorgezogen, zugangskosten = zugang(name, j, pop, standard, t)
    neu, beamte, basis, ansprueche = einbezug(regel, j, t, standard)
    # Verdoppelte Grenze. Zusätzliche beitragspflichtige Lohnsumme und spätere Ansprüche.
    oberhalb = .04*t.kreis if name == 'linke' else 0.
    deckel = r['beitraege']/r['satz']*oberhalb
    punkte = sum(referenz(y)['aequivalent']*oberhalb*min(1., (j-y)/40)
                 for y in range(2026, j))
    deckelrente = punkte*standard/45*.012
    bestand = 19.087911*sum(pop[65:])/sum(ALTER[2, 2025][65:])+vorgezogen
    aufstockung = zuschlag = 0.
    for w, jahre, kinder, ep in BIOGRAFIEN:
        _, pauschal, mindest, anteil = zusatz(name, standard, jahre, kinder, ep, t)
        aufstockung += bestand*w*mindest*anteil*.012
        zuschlag += bestand*w*pauschal*.012
    # Über Regelalter angenommene Beschäftigung ohne eigenen RV-Beitrag.
    weiter = sum(pop[67:70])*.08 if name in ('spd', 'gruene') else 0.
    auszahlung = weiter*r['lohn']/1000*.5*r['satz']/2
    # Zusätzliche Zahlungen ändern den Zahlbetrag auch ohne Änderung des Rentenwerts.
    plus = 120 if name == 'bsw' and t.anhebung else 0
    return dict(niveau=stufe, standard=standard, standard_mit_plus=standard+plus,
                vergleichsniveau=stufe*(1+plus/standard), frueh_jobs=zusatz_jobs,
                frueh_renten=vorgezogen, zugangskosten=zugangskosten, neu=neu, beamte=beamte,
                neue_basis=basis*r['lohn']/1000, neue_renten=ansprueche,
                deckel=deckel, deckelrente=deckelrente, mindest=aufstockung,
                pauschal=zuschlag, ag_auszahlung=auszahlung)


def muster(name, jahr, standard, t):
    # Fallproben ohne Hochrechnung. Rentnerbeiträge abgezogen, Einkommensteuer offen.
    for _, jahre, kinder, ep in BIOGRAFIEN:
        brutto, plus, minimum, quote = zusatz(name, standard, jahre, kinder, ep, t)
        zahlbetrag = (brutto+plus+minimum*bool(quote))*(1-ABZUG)
        for lohn in (0, 1500):
            yield dict(partei=name, jahr=jahr, monate=jahre*12, kinderjahre=kinder,
                       ep_pro_jahr=ep, brutto=brutto, zuschlag=plus, aufstockung=minimum*bool(quote),
                       rente_vor_steuer=zahlbetrag, letztes_netto=2400*ep,
                       lebensnetto=2100*ep, ersatz_letztes=100*zahlbetrag/(2400*ep),
                       ersatz_leben=100*zahlbetrag/(2100*ep), hinzu_brutto=lohn,
                       vor_steuer_mit_lohn=zahlbetrag+.875*lohn)
