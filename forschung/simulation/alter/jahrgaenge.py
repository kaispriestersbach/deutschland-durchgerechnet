"""Inzidenz je Altersjahr. Beträge der Querschnitte in Mrd. Euro 2025, Personen in Mio."""
from collections import defaultdict
from functools import lru_cache

from .ansprueche import ENDE, MAXALTER, eingang, jahrespfad, zahlungen
from .basis import ALTER, LEBEN, REGELN, besetzung, referenz
from .finanzlast import HAUPT, pfad
from .lebenslauf import NETTO, START, risiko
from .rente import wechsel
from ..steuer.regeln import fordere

ALTERSJAHRE = range(MAXALTER+1)
LETZTER = ENDE+60-20
GEBURTEN = range(START-100, LETZTER+1)
JAHRE = range(START+1, LETZTER+MAXALTER+1)
ARBEIT = tuple(besetzung(a) for a in ALTERSJAHRE)
RENTE = tuple(1. if a >= 67 else .65 if a >= 65 else .18 if a >= 60 else 0.
              for a in ALTERSJAHRE)
NETTOBASIS = tuple(x+.5*y for x, y in zip(ARBEIT, RENTE))


@lru_cache(None)
def personen(j):
    pop = ALTER[2, min(j, ENDE)]
    # Offene letzte Klasse nach den Überlebenden der Sterbetafel teilen.
    return pop[:100]+tuple(pop[100]*x/sum(LEBEN[100:]) for x in LEBEN[100:])


def verteilen(menge, profil):
    basis = sum(n*x for n, x in zip(menge, profil))
    fordere(basis > 0, 'Leere Altersbasis')
    return tuple(n*x/basis for n, x in zip(menge, profil))


@lru_cache(None)
def schluessel(j, linke=False):
    pop = personen(j)
    def anteil(f):
        return verteilen(pop, tuple(f(a) for a in ALTERSJAHRE))
    return dict(netto=verteilen(pop, NETTOBASIS), arbeit=verteilen(pop, ARBEIT),
                rente=verteilen(pop, RENTE), grenze=anteil(lambda a: ARBEIT[a]*(a >= 35)),
                selbst=anteil(lambda a: 25 <= a < (65 if linke else 67)),
                weiter=anteil(lambda a: 67 <= a < 70),
                ambulant=anteil(lambda a: risiko(a)[0]), heim=anteil(lambda a: risiko(a)[1]))


def zugaenge(name, j, z):
    """Entspricht rente.zugang, gesonderter Arbeitsverdienst für die private Bilanz."""
    rv, lohn = [0.]*len(ALTERSJAHRE), [0.]*len(ALTERSJAHRE)
    for q, vor, nach, ep in wechsel(name, HAUPT.pfad):
        for a in range(min(vor, nach), min(101, j-2025+min(vor, nach))):
            masse = ALTER[2, j][a]*.85*q
            diff = int(a >= nach)-int(a >= vor)
            if diff:
                punkte = diff*(40 if nach == 60 else 45 if vor == 65 else 38)*ep
            else:
                punkte = (nach-vor)*.8*ep+(38*.06 if nach > vor else 0)
            rv[a] += masse*punkte*z['standard']/45*.012
            lohn[a] -= masse*diff*.8*.85*referenz(j)['lohn']/1000*.70
    fordere(abs(sum(rv)-z['zugangskosten']) < 1e-8, 'Zugang je Alter')
    for zahlen in (rv, lohn):
        zahlen[100:] = [zahlen[100]*n/ALTER[2, j][100] for n in personen(j)[100:]]
    return rv, lohn


def rentenrechte(name, *, bis=None, folgepfad=None, probe=HAUPT.pfad):
    """Anwartschaften nach Geburtsjahr statt nur nach Zahlungsjahr fortschreiben."""
    t = HAUPT.pfad
    szenario = jahrespfad(name, t)
    ref = jahrespfad('referenz', t)
    # Schlüssel (Geburt, Zugang, Beitragsart). Punkte bei Überleben bis zum Bezug.
    punkte = defaultdict(float)
    for j in JAHRE:
        y = min(j, ENDE)
        aktiv = bis is None or j <= bis
        z = szenario[y-2026] if aktiv else folgepfad[y-2026]
        zufluss = eingang(y, name, z, ref[y-2026], probe) if aktiv or j <= ENDE else ()
        for art, a, ab, ep in zufluss:
            # Die Wanderungsdifferenz wird ab 2046 bereits jahrgangsweise abgebaut.
            if ep and (j <= ENDE or art != 'wanderung'):
                punkte[j-a, ab, art] += ep/LEBEN[a]
        auszahlung = [0.]*len(ALTERSJAHRE)
        # Bei einer Aufteilung nach Vermögen müssen Beiträge und die jeweils
        # daraus entstehenden Rechte demselben Personenkreis zugeordnet werden.
        rechte = {k: [0.]*len(ALTERSJAHRE) for k in ('selbst', 'grenze', 'beamte', 'pflege')}
        brutto = ersatz = 0.
        for (geb, ab, art), ep in list(punkte.items()):
            a = j-geb
            if a > MAXALTER:
                del punkte[geb, ab, art]
            elif a >= ab:
                menge = ep*LEBEN[a]
                bestand = {art: menge, 'ersetzbar': menge if art == 'beamte' and a >= 67 else 0.}
                rv, minder = zahlungen({j: bestand}, j, name if aktiv else 'referenz', t)
                wert = rv['rente_'+art]
                brutto += wert
                ersatz += minder
                if art != 'wanderung':
                    auszahlung[a] += wert-minder
                    rechte[art][a] += wert-minder
        yield j, brutto, ersatz, auszahlung, rechte


def querschnitte(name):
    """Fester Bevölkerungsvergleich. Ansprüche reifen auch nach dem letzten Kassenjahr."""
    t = HAUPT.pfad
    prog = jahrespfad(name, t)
    mix = list(pfad(name, 'mix'))
    teuer = list(pfad(name, 'zins_drei'))
    faktor = 1+referenz(ENDE)['kv']/referenz(ENDE)['renten']
    if name != 'bsw':
        faktor -= 12.53/363.30335*(1+float(REGELN[name]['mehrbasis']))
    for j, brutto, ersatz, neu, rechte in rentenrechte(name):
        y = min(j, ENDE)
        i = y-2026
        m, z, r = mix[i], prog[i], referenz(y)
        anteil = schluessel(y, name == 'linke')
        if j <= ENDE:
            zugang, lohn = zugaenge(name, j, z)
            niveau = r['renten']*(z['niveau']/r['niveau']-1)+z['pauschal']+z['mindest']
            # Stand 2070 für die Gegenprobe mit unveränderter Altersverteilung.
            letzte = neu
            sockel = brutto*faktor-ersatz
        f = (1.03/1.02)**(j-y)
        aenderung = brutto*faktor-ersatz-sockel*f if j > ENDE else 0.
        # Nach 2070 laufende Primärlücke separat, ohne neue Kredite oder alte Zinsen.
        primaer = m['primaer']*f+aenderung
        yield dict(jahr=j, m=m, teuer=teuer[i], anteil=anteil, f=f, niveau=niveau,
                   zugang=zugang, lohn=lohn, neu=neu, letzte=letzte, primaer=primaer,
                   rechte=rechte, pauschal=z['pauschal'], mindest=z['mindest'],
                   reifung=aenderung, brutto=brutto, ersatz=ersatz,
                   heim=z['uebernahme'], ambulant=z['ambulant_extra']+z['pflegegeld'])


def privat(d, a):
    """Anteile am Jahresbetrag, einschließlich einer Probe mit Arbeitgeberüberwälzung."""
    m, s, f = d['m'], d['anteil'], d['f']
    rente = NETTO*((d['niveau']*s['rente'][a]+d['zugang'][a])*f+d['neu'][a])
    pflege = f*(d['heim']*s['heim'][a]+d['ambulant']*s['ambulant'][a])
    lohn = f*d['lohn'][a]
    direkt = f*(m['selbst']*s['selbst'][a]+m['an_rv']*s['grenze'][a]
                +m['privat_pv']*s['netto'][a]-m['auszahlung']*s['weiter'][a])
    firma = f*(m['ag_rv']*s['grenze'][a]+m['ag_pv']*s['arbeit'][a])
    if d['jahr'] <= ENDE:
        laufend = m['umlage']*s['netto'][a]+m['an']*s['arbeit'][a]
        firma += m['ag']*s['arbeit'][a]
    else:
        laufend = d['primaer']*s['netto'][a]
    return rente, pflege, lohn, direkt, laufend, firma
