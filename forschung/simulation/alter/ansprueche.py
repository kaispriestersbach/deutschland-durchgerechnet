"""Rechte je Beitragsjahr. Entgeltpunkte und Personen in Millionen, Zahlungen in Mrd. Euro."""
from collections import defaultdict
from functools import lru_cache

from .basis import ALTER, LEBEN, REGELN, besetzung, differenz, referenz
from .rente import niveau, wechsel
from .modell import lauf
from ..steuer.regeln import fordere

ENDE = 2070
MAXALTER = len(LEBEN)-1
GRUPPEN = ('beamte', 'selbst', 'grenze', 'wanderung', 'pflege')
PENSION = 3576*.012/1.02  # Januar 2026 in Preisen von 2025


def ueberleben(a, b, exponent=1.):
    return (LEBEN[b]/LEBEN[a])**exponent if a <= b <= MAXALTER else 0.


def eingang(j, name, z, ref, t):
    """Überführe die tatsächliche zusätzliche Bemessungsgrundlage genau einmal in Punkte."""
    regel = REGELN[name]
    r = referenz(j)
    pop = ALTER[2, j]
    alter = 65 if name == 'linke' and t.ueberleitung else 67
    lohn = r['lohn']/1000
    for art, gruppe, ep in (('beamte', z['beamte'], 1.1), ('selbst', z['neu']-z['beamte'], .8)):
        if gruppe:
            ende = alter
            if art == 'beamte' and t.nur_einstellungen:
                ende = min(ende, 26+j-int(regel['start_beamte']))
            basis = sum(pop[25:ende])
            for a in range(25, ende):
                yield art, a, alter, gruppe*ep*pop[a]/basis
    # Über der alten Grenze und für Angehörige fehlen beobachtete Altersprofile.
    pflege = z['arbeit_frei']*.85+(z['pflege_an_rv']-ref['pflege_an_rv'])/(r['satz']*lohn)
    for art, punkte, start in (('grenze', z['deckel']/lohn, 35), ('pflege', pflege, 25)):
        if punkte:
            basis = sum(pop[a]*besetzung(a) for a in range(start, 67))
            for a in range(start, 67):
                yield art, a, 67, punkte*pop[a]*besetzung(a)/basis
    for a, tausch in enumerate(differenz(name, j, t)[2]):
        if tausch:
            yield 'wanderung', a, 67, tausch/50.5


@lru_cache(None)
def dienst(j, exponent):
    """Laufende Versorgung und Zugänge ohne Reform. Hinterbliebenenversorgung getrennt."""
    basis = ALTER[2, 2025]
    wachstum = referenz(j)['lohn']/50500
    rest = sum(basis[a]*ueberleben(a, a+j-2025, exponent) for a in range(65, 101))
    alt = 60.9*wachstum*rest/sum(basis[65:])
    neu = sum(.0545*ALTER[2, y][67]/basis[67]*ueberleben(67, 67+j-y, exponent)
              for y in range(2026, j+1))*PENSION*wachstum
    hinter = 9.6*wachstum*sum(ALTER[2, j][67:])/sum(basis[67:])
    return alt, neu, hinter


def wert(j, name, t):
    """Realwert eines Punktes im Zahlungsjahr. Nach 2070 nur Rentenwertindexierung."""
    r = referenz(min(j, ENDE))
    faktor = (1.03/1.02)**max(0, j-ENDE)
    return r['standard']*niveau(name, REGELN[name], r, t)/r['niveau']*.012/45*faktor


@lru_cache(None)
def jahrespfad(name, t):
    return list(lauf(name, t, bis=ENDE))


@lru_cache(None)
def rechte(name, t, exponent, bis):
    fordere(t.variante == 2 and 2026 <= bis <= ENDE, 'Anschluss nur auf mittlerem Alterspfad')
    pfad = jahrespfad(name, t)[:bis-2025]
    basis = jahrespfad('referenz', t)[:bis-2025]
    bestand = defaultdict(lambda: defaultdict(float))
    for z, ref in zip(pfad, basis):
        j = z['jahr']
        basis_neu = 0.
        for art, a, ab, ep in eingang(j, name, z, ref, t):
            if art in ('beamte', 'selbst', 'grenze'):
                basis_neu += ep
            for b in range(ab, MAXALTER+1):
                y = j+b-a
                masse = ep*ueberleben(a, b, exponent)
                bestand[y][art] += masse
                # Keine Anrechnung auf Altzeiten oder vor der Vergleichspension ab 67.
                if art == 'beamte' and b >= 67:
                    bestand[y]['ersetzbar'] += masse
        fordere(abs(basis_neu*referenz(j)['lohn']/1000-z['neue_basis']-z['deckel']) < 1e-8,
                'Rechte und Beitragsbasis')
    return pfad, basis, bestand


def nachlauf_zugang(name, bis, t, exponent):
    """Nur bis zum Stichtag erfolgte Zugangswechsel fortführen, keine neuen Fälle."""
    betrag = defaultdict(float)
    for q, vor, nach, ep in wechsel(name, t):
        for a in range(min(vor, nach), min(101, min(vor, nach)+bis-2025)):
            anzahl = ALTER[2, bis][a]*.85*q
            for b in range(a+1, MAXALTER+1):
                diff = int(b >= nach)-int(b >= vor)
                if diff:
                    punkte = diff*(40 if nach == 60 else 45 if vor == 65 else 38)*ep
                else:
                    punkte = (nach-vor)*.8*ep+(38*.06 if nach > vor else 0)
                betrag[bis+b-a] += anzahl*ueberleben(a, b, exponent)*punkte
    return betrag


def zahlungen(bestand, j, name, t):
    punkte = bestand.get(j, {})
    rentenwert = wert(j, name, t)
    ansprueche = {'rente_'+k: punkte.get(k, 0.)*rentenwert for k in GRUPPEN}
    # Pro zusätzlichem Dienstjahr maximal ein 42stel der Vergleichspension ersetzbar.
    wachstum = referenz(min(ENDE, j))['lohn']/50500*(1.03/1.02)**max(0, j-ENDE)
    grenze = punkte.get('ersetzbar', 0.)*min(rentenwert, PENSION*wachstum/(42*1.1))
    return ansprueche, grenze
