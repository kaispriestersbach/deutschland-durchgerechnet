"""Direkte Zahlungen und ersparte Rechnungen über das verbleibende Leben."""
import argparse
from collections import defaultdict

from .ansprueche import ENDE, ueberleben
from .ausgabenpfad import PARTEIEN, plan, sichern, verteilen
from .gegenfinanzierung import BAENDER, DAUER, GEBURTEN, P, SPALTEN, START, fordere
from .jahrgaenge import JAHRE
from .lebenslauf import ZINS
from ..nutzen.modell import TAGE

GELD = ('geburtspraemie', 'eltern', 'lohn')
PRIVAT = ('kita', 'schule', 'ticket', 'netz')
PROBEN = ('erspart', 'eng', 'weit', 'anders', 'frueh', 'spaet')
GRUPPEN = (*BAENDER, 'Mittel', 'Oben minus unten')


def anteile(z):
    """Jährliche Volumina und Verteilungsschlüssel, einschließlich isolierter Gegenproben."""
    for k in ('geburt', 'eltern', 'lohn', *PRIVAT):
        if z[k]:
            yield 'geburtspraemie' if k == 'geburt' else k, k, z[k], 31
    for k in ('kita', 'schule'):
        if z[k]:
            for probe, alter in (('frueh', 27), ('spaet', 35)):
                yield probe, k, z[k], alter
    if z['schule']:
        yield 'anders', 'schule_einkommen', z['schule'], 31
    if z['ticket']:
        yield 'anders', 'ticket_personen', z['ticket'], 31
    for k in ('ticket', 'netz'):
        if z[k]:
            yield 'weit', k, z[k+'_voll'], 31


def barwerte(p, fall='ansatz'):
    """Kumulieren bis zum jeweils letzten Programmjahr, ohne Endbestand zu addieren."""
    konto = defaultdict(lambda: defaultdict(float))
    ende = dict(zip([START+n for n in DAUER]+[JAHRE[-1]], SPALTEN))
    for j in JAHRE:
        z = plan(p, j, fall)
        for feld, k, betrag, alter in anteile(z):
            for (a, i), w in verteilen(k, min(j, ENDE), alter).items():
                g = j-a
                if g in GEBURTEN:
                    start = max(g, START)
                    bw = ueberleben(start-g, a)/(1+ZINS)**(j-start)
                    konto[g, i][feld] += bw*betrag*w
        if j in ende:
            for g in GEBURTEN:
                werte = [bilanz(konto[g, i]) for i in range(len(P))]
                mittel = {k: sum(q*z[k] for q, z in zip(P, werte)) for k in werte[0]}
                abstand = {k: werte[-1][k]-werte[0][k] for k in werte[0]}
                for b, r in zip(GRUPPEN, (*werte, mittel, abstand)):
                    yield dict(partei=p, dauer=ende[j], geburt=g, band=b, **r)


def bilanz(z):
    """Die Direktzahlungen stecken schon im Geldsaldo. Nur Ersparnisse hinzurechnen."""
    r = {k: z[k] for k in GELD+PRIVAT}
    r.update(erspart=sum(z[k] for k in PRIVAT),
             eng=z['kita']+z['schule']*.27/TAGE+z['ticket'],
             weit=z['kita']+z['schule']+z['weit'],
             anders=z['kita']+z['anders']+z['netz'],
             frueh=z['frueh']+z['ticket']+z['netz'],
             spaet=z['spaet']+z['ticket']+z['netz'])
    fordere(0 <= r['eng'] <= r['erspart']+1e-8 and r['erspart'] <= r['weit']+1e-8,
            'Ersparnisgrenzen')
    return r


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    sichern('lebensbudget', [r for p in PARTEIEN for r in barwerte(p)], schreiben)
