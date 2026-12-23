"""Verzögerte Leistungen je Investitionsjahr. Alle Volumina in Mrd. Euro 2025."""
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache

from .ausgabenpfad import laufzeit, quellen
from .basis import lesen
from .jahrgaenge import ARBEIT, JAHRE, personen
from .steuerbruecke import BAENDER, P, fordere

POSTEN = ('wohnen', 'sprache', 'digital', 'bildung', 'lehre', 'ktf', 'sport', 'forschung')
IMPULSE = ('wohnimpuls', 'schulimpuls', 'bauimpuls')
NETTO = .60


@dataclass(frozen=True)
class Wirkung:
    ausfuehrung: float
    zuschuss: int
    mietabstand: float
    bildung: float
    infrastruktur: float
    wissen: float
    betrieb: float
    verteilung: float


# Annahmen, keine Schätzintervalle. Die Nullwirkung ist der alte Lebensbudgetlauf.
FAELLE = {
    'schwach': Wirkung(.4, 150000, .40, 0., 0., 0., .02, 0.),
    'mittel': Wirkung(.7, 100000, 1., .15, .06, .04, .01, 1.),
    'stark': Wirkung(1., 75000, 1.60, .30, .12, .08, .005, 2.),
}


def einsatz(p, j, bis, impuls=''):
    """Bereits finanzierte Mittel, brutto bei Lehrpersonal. Nur der Impuls kostet extra."""
    x = dict.fromkeys(POSTEN, 0.)
    if j <= bis:
        for k, r in quellen('ansatz')[0][p, min(j, 2029)].items():
            if k in x:
                x[k] = float(r['brutto'])*(laufzeit(p, k, j, 'ansatz') if j > 2029 else 1.)
    x['zusatz'] = float(bool(impuls) and j == 2026)
    if impuls == 'wohnimpuls':
        x['wohnen'] += x['zusatz']
    if impuls == 'schulimpuls':
        x['bildung'] += x['zusatz']
    x['bau'] = .25*x['ktf']+.20*x['sport']+(x['zusatz'] if impuls == 'bauimpuls' else 0.)
    return x


def pfad(p, bis, fall):
    """Fertigstellung, Bestand, Exposition von Kindern und Lohn im Erwerbsalter."""
    impuls = fall if fall in IMPULSE else ''
    w = FAELLE['mittel' if impuls else fall]
    mittel = {j: einsatz(p, j, bis, impuls) for j in JAHRE}
    kompetenz = defaultdict(float)
    bau = wissen = 0.
    for j in JAHRE:
        z = mittel[j]
        def zugang(k, verzug):
            return mittel.get(j-verzug, {}).get(k, 0.)*w.ausfuehrung
        def bestand(k, verzug, dauer):
            return sum(zugang(k, t) for t in range(verzug, verzug+dauer))
        bau = .97*bau+zugang('bau', 4)
        wissen = .90*wissen+zugang('forschung', 6)
        schule = bestand('bildung', 3, 25)
        geraete = bestand('digital', 1, 5)
        wohnungen = bestand('wohnen', 3, 30)*1e9/w.zuschuss
        miete = wohnungen*60*12*w.mietabstand/1e9
        pop = personen(j)
        def lernen(alter, betrag):
            betrag_pro_kopf = 1000*betrag/sum(pop[a] for a in alter)
            for a in alter:
                kompetenz[j-a] += w.bildung*.7/12*betrag_pro_kopf/10000
        lernen(range(6, 18), schule/25+geraete/5)
        lernen(range(16, 20), zugang('lehre', 0))
        lernen(range(4 if p == 'fdp' else 5, 6), zugang('sprache', 0))
        # Die Approximation bleibt auf einen kleinen Lohnimpuls je Jahrgang begrenzt.
        quote = tuple(min(.05, kompetenz.get(j-a, 0.)) for a in range(20, 67))
        yield dict(jahr=j, **z, wohnungen=wohnungen, miete=miete, schulbau=schule,
                   geraete=geraete, sachkapital=bau, wissenskapital=wissen,
                   produkt=bau*w.infrastruktur, forschungsertrag=wissen*w.wissen,
                   betrieb=w.betrieb*(bau+schule+geraete), lohnquote=quote)


@lru_cache(None)
def gewichte():
    # Bedingter Jahreslohn je Erwerbsposition. Die Summe folgt der Referenz 2025.
    r = {BAENDER.index(z['band']): z for z in lesen('ergebnisse/rangprofile')
         if z['variante'] == 'basis' and z['rentenbezug'] == 'ohne'}
    lohn = [float(r[i]['lohn']) for i in range(len(P))]
    mittel = sum(q*x for q, x in zip(P, lohn))
    return tuple(x/mittel for x in lohn), tuple(float(r[i]['netto']) for i in range(len(P)))


def wirkung(z, fall):
    """Lohnkanäle und private Miete je Person, Staat und verbleibende Produktion separat."""
    j = z['jahr']
    pop = personen(j)
    w = FAELLE['mittel' if fall in IMPULSE else fall]
    lohn, netto = gewichte()
    rang = [(netto[0]/x)**w.verteilung for x in netto]
    mietbasis = sum(pop[20:])*sum(x*q for x, q in zip(rang, P))
    arbeit = sum(x*n for x, n in zip(ARBEIT, pop))
    werte = {}
    bildung = 0.
    for a in range(20, len(pop)):
        for i, anteil in enumerate(P):
            f = ARBEIT[a]*lohn[i]
            b = f*50500*z['lohnquote'][a-20] if f else 0.
            bildung += pop[a]*anteil*b/1000
            k = f*1000*.6/arbeit
            werte[a, i] = (.8*1000*z['miete']*rang[i]/mietbasis, NETTO*b,
                           NETTO*k*z['produkt'], NETTO*k*z['forschungsertrag'])
    produkt = z['produkt']+z['forschungsertrag']
    brutto = bildung+.6*produkt
    staat = (1-NETTO)*brutto+.2*z['miete']-z['betrieb']-z['zusatz']
    privat = NETTO*brutto+.8*z['miete']
    kontrolle = sum(pop[a]*P[i]*sum(v) for (a, i), v in werte.items())/1000
    fordere(abs(kontrolle-privat) < 1e-8, 'Verteilung der Investitionserträge')
    fordere(abs(privat+staat+.4*produkt+z['betrieb']+z['zusatz']
                -bildung-produkt-z['miete']) < 1e-8, 'Gegenkonten Investitionen')
    return werte, dict(bildungslohn=bildung, brutto=brutto, privat=privat,
                       staat=staat, sonstige=.4*produkt)
