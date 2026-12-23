"""Bedingte Personenströme 2026–29. Mengen in Personen, Jahreskosten in Mio. Euro."""
import csv
from collections import defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from pathlib import Path

from ..modell import JAHRE
from ..steuer.bestand import MENSCHEN
from ..steuer.regeln import Fall, Paket, Person, fordere, veranlagen

ORT = Path(__file__).resolve().parent
START = round(MENSCHEN * 1e6)
ZU, AB, GEBOREN, TOT = 1479944, 1244944, 654241, 1006588
SCHUTZ, ARBEIT, FAMILIE = 95529, 54590, 92735
# Im Rest sind bereits die sonstigen Wanderungen enthalten.
SONST_ZU = ZU - SCHUTZ - ARBEIT - FAMILIE
DULDUNG, PFLICHT = 190974, 232067
# Zuschnitt des offenen Bestands und des Prüfbestands ist synthetisch.
ANFANG = dict(antrag=70000, rechtsmittel=291000, schutz=500000,
              geduldet=DULDUNG, pflicht=PFLICHT-DULDUNG)
OFFEN = ('antrag', 'rechtsmittel', 'geduldet', 'pflicht')
STATUS = (*OFFEN, 'schutz', 'titel', 'pass', 'arbeit', 'familie')


@dataclass(frozen=True)
class Pfad:
    schutz: float
    arbeit: float
    nachzug: str
    monate: int
    pruefung: int
    wechsel: float
    frei: float
    plaetze: int
    zugang: str
    integration: float


def lesen():
    with (ORT / 'pfade.csv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter=';'):
            yield r['partei'], Pfad(**{k: t(r[k]) for k, t in Pfad.__annotations__.items()})


PFADE = dict(lesen())
REF = PFADE['referenz']


@dataclass(frozen=True)
class Test:
    arbeit: float = 1.0       # Erwerbschancen
    lohn: float = 1.0
    kosten: float = 1.0       # realisierbare laufende Ausgabendifferenz
    verwaltung: float = 1.0
    vollzug: float = 1.0
    hindernis_weg: float = .15
    widerruf: float = .06
    ohne_duldung: bool = False   # keine zusätzlichen Rückkehranreize bei Duldung
    mitnahme: bool = False
    tausch: int = 0
    transfer: float = 1.0
    wieder: float = 0.0
    passquote: float = .02
    verbot: float = 1.0
    nur_neu: bool = False
    offen_anteil: float = 1.0
    rechtsmittel: float = .35
    erfolg: float = .3
    familie: float = .4


@dataclass(frozen=True)
class Gruppe:
    eintritt: int       # 0 für Ausgangskohorte
    weg: str
    familie: bool
    stadt: bool

    @property
    def kinder(self):
        return .5 if self.familie else 0.

    def dauer(self, jahr):
        return jahr-self.eintritt+1 if self.eintritt else jahr-2025+2


def teile(weg, jahr, masse):
    # Personenanteile in Familien mit Kindern und in Ballungsräumen
    familien = {'arbeit': 0., 'familie': .8}.get(weg, .5)
    for fam, q in ((True, familien), (False, 1-familien)):
        for stadt, r in ((True, .6), (False, .4)):
            if masse*q*r:
                yield Gruppe(jahr, weg, fam, stadt), masse*q*r


def start(t=Test()):
    return {(g, s): w for s, n in ANFANG.items()
            for g, w in teile(s, 0, n*(t.offen_anteil if s in ('antrag', 'rechtsmittel') else 1))}


def nachzug(p, jahr):
    monate = {'pause': 0, 'offen': 12, 'normal': {2026: 0, 2027: 5}.get(jahr, 12)}
    return monate[p.nachzug] * 800


def zugaenge(p, jahr, t):
    return dict(antrag=SCHUTZ*(1+p.schutz), arbeit=ARBEIT*(1+p.arbeit)+t.tausch,
                familie=FAMILIE+nachzug(p, jahr)-t.tausch)


def verteile(b, ziel, anteil):
    """Entnehme eine Teilmenge. Keine negativen Reste, kein zweiter Abgang."""
    fordere(0 <= anteil <= 1, 'Übergangsquote')
    menge = b[ziel]*anteil
    b[ziel] -= menge
    return menge


def schritt(bestand, p, jahr, t, rueck):
    f = defaultdict(float)
    gruppen = defaultdict(lambda: defaultdict(float))
    for (g, s), w in bestand.items():
        gruppen[g][s] += w
    for s, n in zugaenge(p, jahr, t).items():
        f['zu_'+s] = n
        for g, w in teile(s, jahr, n):
            gruppen[g][s] += w
    for g, w in rueck.items():
        gruppen[g]['titel'] += w
    # Jahreshorizont. Neue Rechtsmittel werden frühestens im Folgejahr entschieden.
    offen = sum(b['antrag'] for b in gruppen.values())
    pruefbar = sum(b['schutz'] for b in gruppen.values())
    entscheid = min(150000, offen*12/(12+p.monate))
    pruefen = min(p.pruefung, pruefbar)
    kandidaten = {}
    ab = defaultdict(float)
    freiwillig = defaultdict(float)
    for g, b in gruppen.items():
        if g.eintritt and g.eintritt < jahr:
            for s in ('arbeit', 'familie'):
                fort = verteile(b, s, .05)
                f['weiter'] += fort
                ab[g] += fort
        # Einbürgerung in einem Teil des länger ansässigen Titelbestands
        if not g.eintritt:
            neu = verteile(b, 'titel', t.passquote)
            b['pass'] += neu
            f['einbuergerung'] += neu
        spur = verteile(b, 'geduldet', p.wechsel)
        b['titel'] += spur
        f['bleiberecht'] += spur
        weg = verteile(b, 'geduldet', t.hindernis_weg)
        b['pflicht'] += weg
        f['entfallen'] += weg
        urteil = verteile(b, 'rechtsmittel', t.rechtsmittel)
        f['entschieden_rechtsmittel'] += urteil
        b['schutz'] += t.erfolg*urteil
        b['geduldet'] += (1-t.erfolg)*.7*urteil
        b['pflicht'] += (1-t.erfolg)*.3*urteil
        f['neu_pflicht'] += (1-t.erfolg)*urteil
        # Nur Schutz zu Jahresbeginn prüfen. Kein unmittelbarer Vollzug.
        pruef = bestand.get((g, 'schutz'), 0)*pruefen/pruefbar if pruefbar else 0.
        widerruf = pruef*t.widerruf
        b['schutz'] -= widerruf
        f['pruefungen'] += pruef
        f['widerruf_vorlaeufig'] += widerruf
        faelle = verteile(b, 'antrag', entscheid/offen if offen else 0.)
        f['entschieden'] += faelle
        b['schutz'] += .35*faelle
        b['rechtsmittel'] += .65*faelle+widerruf
        f['neu_rechtsmittel'] += .65*faelle+widerruf
        for s, q in (('geduldet', .08), ('pflicht', .27)):
            faktor = 1 if t.mitnahme or (s == 'geduldet' and t.ohne_duldung) else p.frei
            freiwillig[g] += verteile(b, s, q*faktor)
        f['freiwillig'] += freiwillig[g]
        ab[g] += freiwillig[g]
        # Familiäre Bindung als zusätzlicher Prüfvorbehalt. Keine Trennung unterstellen.
        gebunden = b['pflicht']*t.familie if g.familie else 0
        f['familienvorbehalt'] += gebunden
        kandidaten[g] = (b['pflicht']-gebunden)*.8
    f['nach_hindernissen'] = sum(kandidaten.values())
    quote = min(.75*t.vollzug, p.plaetze/f['nach_hindernissen']) if f['nach_hindernissen'] else 0
    neu, rueck_neu = {}, {}
    for g, b in gruppen.items():
        zwang = kandidaten[g]*quote
        b['pflicht'] -= zwang
        f['vollzug'] += zwang
        ab[g] += zwang
        if t.wieder and zwang+freiwillig[g]:
            rueck_neu[g] = t.wieder*(zwang+freiwillig[g])
        f['ab_neu' if g.eintritt else 'ab_start'] += ab[g]
        f['wieder_neu' if g.eintritt else 'wieder_start'] += rueck.get(g, 0)
        for s, w in b.items():
            fordere(w >= -1e-8 and s in STATUS, 'Bestand')
            if w > 0:
                neu[g, s] = w
    f['warte_antrag'] = sum(w for (g, s), w in neu.items() if s == 'antrag')
    f['warte_monate'] = 12*f['warte_antrag']/f['entschieden'] if f['entschieden'] else 0
    f['familie_36a'] = nachzug(p, jahr)
    f['schutz_delta'] = SCHUTZ*p.schutz
    f['wieder'] = f['wieder_start']+f['wieder_neu']
    return neu, f, rueck_neu


@lru_cache(None)
def abgaben(lohn, kind):
    fall = Fall((Person(lohn=lohn*100),), (8,) if kind else ())
    konto, ag = veranlagen(fall, Paket())
    return -konto['est']/100, -konto['sv']/100, ag/100


def profil(g, s, jahr, p, t):
    alter = g.dauer(jahr)
    if s == 'arbeit':
        q, fach = .85, .75
    elif s == 'familie':
        q, fach = min(.6, .2+.1*(alter-1)), .35
    else:
        q = (.07, .18, .33, .41, .51)[min(4, alter-1)]
        fach = .25
        if s in OFFEN:
            q *= .75
            if p.zugang == 'sofort':
                q /= .75
            if p.zugang == 'verbot' and (not t.nur_neu or g.eintritt):
                # Für den vorbestehenden Pflichtbestand nur die angenommene Teilgruppe
                # mit abgelehntem Antrag, keine Gleichsetzung aller Ausreisepflichtigen.
                anteil = 158053/PFLICHT if g.weg in ('geduldet', 'pflicht') else 1.
                q *= 1-t.verbot*anteil
        elif s == 'schutz':
            q += p.integration
    return min(.98, q*t.arbeit), fach


def jobs(g, s, jahr, p, t, n):
    q, fach = profil(g, s, jahr, p, t)
    return n*(1-g.kinder)*q, fach


def konten(alt, neu, f, jahr, p, t):
    k = defaultdict(float)
    for (g, s), n in neu.items():
        arbeit, fach = jobs(g, s, jahr, p, t, n)
        k['erwerb_ende'] += arbeit
        k['erwerb_neu' if g.eintritt else 'erwerb_start'] += arbeit
        k['erwerb_familie'] += arbeit*g.familie
        k['erwerb_stadt'] += arbeit*g.stadt
        k['qualifiziert'] += arbeit*fach
        k['kinder'] += n*g.kinder
        k['stadt'] += n*g.stadt
        k['familien'] += n*g.familie
    # Mittlere Exposition pro Jahr. Im ersten Jahr liegt vor dem Zugang kein Bestand vor.
    for (g, s) in dict.fromkeys((*alt, *neu)):
        n = .5*(alt.get((g, s), 0)+neu.get((g, s), 0))
        arbeit, fach = jobs(g, s, jahr, p, t, n)
        k['erwerbsjahre'] += arbeit
        k['monate'] += 12*arbeit
        k['monate_neu' if g.eintritt else 'monate_start'] += 12*arbeit
        for anteil, brutto in ((fach, 45000), (1-fach, 26000)):
            lohn = round(brutto*t.lohn)
            steuer, an, ag = abgaben(lohn, g.familie)
            masse = anteil*arbeit/1e6
            k['lohn'] += masse*lohn
            k['steuer'] += masse*steuer
            k['an'] += masse*an
            k['ag'] += masse*ag
        # Unterhalt inklusive Unterkunft. Zahlungen für Kinder im Satz enthalten.
        quote = .85 if s in OFFEN else .15 if s in ('arbeit', 'familie') else .65
        bezug = (n-arbeit)*quote
        k['bezug'] += bezug
        betrag = bezug*(10000 if s in OFFEN else 12000)/1e6*t.kosten
        if s in ('pflicht', 'geduldet'):
            k['unterhalt_pflicht'] += betrag*t.transfer
            betrag *= t.transfer
        k['unterhalt'] += betrag
        k['infrastruktur'] += n*((1600 if g.stadt else 1100)+g.kinder*8500)/1e6*t.kosten
        # Versorgung außerhalb der Sozialkassen für Nichterwerbstätige im offenen Status
        direkt = n-arbeit if s in OFFEN else 0
        k['gesundheit'] += direkt*.003*t.kosten
        k['kassenleistung'] += ((n-direkt)*3000+arbeit*600)/1e6*t.kosten
    k['verfahren'] = (f['entschieden']*1800+f['entschieden_rechtsmittel']*2500+
                      f['pruefungen']*1000+f['bleiberecht']*600)/1e6*t.verwaltung
    k['rueckkehr'] = (f['vollzug']*8000+f['freiwillig']*1500*p.frei)/1e6*t.verwaltung
    # Zusätzliche Bereitstellung, auch wenn die Vollzugsplätze leer bleiben
    k['aufbau'] = (max(0, p.plaetze-REF.plaetze)*3000+abs(f['schutz_delta'])*2000+
                   max(0, 9-p.monate)*5e6+max(0, f['zu_arbeit']-ARBEIT)*1200)/1e6*t.verwaltung
    k['beitraege'] = k['an']+k['ag']
    k['kassen'] = k['beitraege']-k['kassenleistung']
    k['bund'] = .425*k['steuer']-.6*k['unterhalt']-.6*k['verfahren']-.5*(k['aufbau']+k['rueckkehr'])
    k['laender'] = (.425*k['steuer']-.2*k['unterhalt']-.4*k['verfahren']-
                    .5*(k['aufbau']+k['rueckkehr']+k['gesundheit'])-.4*k['infrastruktur'])
    k['gemeinden'] = .15*k['steuer']-.2*k['unterhalt']-.5*k['gesundheit']-.6*k['infrastruktur']
    k['haushalte'] = k['bund']+k['laender']+k['gemeinden']
    k['gesamt'] = k['haushalte']+k['kassen']
    k['lohn_netto'] = k['lohn']-k['an']-k['steuer']
    k['betriebe'] = -k['lohn']-k['ag']
    ausgaben = sum(k[x] for x in ('unterhalt', 'infrastruktur', 'gesundheit', 'verfahren',
                                  'rueckkehr', 'aufbau', 'kassenleistung'))
    fordere(abs(k['gesamt']+k['betriebe']+k['lohn_netto']+ausgaben) < 1e-7, 'Gegenkonten')
    return dict(k)


@lru_cache(None)
def sonst_ab():
    # Nur die unveränderte Referenz wird auf die Jahressumme von 2025 normiert.
    b, result = start(), {}
    for j in JAHRE:
        b, f, _ = schritt(b, REF, j, Test(), {})
        result[j] = AB-f['freiwillig']-f['vollzug']-f['weiter']
    return result


def lauf(p=REF, t=Test()):
    b, rueck = start(t), {}
    anfang = START
    start_rest, neue_rest, geburten = START-sum(b.values()), 0., 0
    for j in JAHRE:
        alt = b
        b, f, rueck = schritt(alt, p, j, t, rueck)
        k = konten(alt, b, f, j, p, t)
        status = {s: sum(w for (g, z), w in b.items() if z == s) for s in STATUS}
        # Hintergrund mit Rückwanderung auch unter früheren Zuzügen.
        weiter = neue_rest*.15
        start_rest -= TOT+sonst_ab()[j]-weiter
        neue_rest += SONST_ZU-weiter
        f['sonst_ab_start'] = sonst_ab()[j]-weiter
        f['sonst_ab_neu'] = weiter
        f['sonst_zu'] = SONST_ZU
        geburten += GEBOREN
        verbleib = start_rest+sum(w for (g, s), w in b.items() if not g.eintritt)
        neue = neue_rest+sum(w for (g, s), w in b.items() if g.eintritt)
        ende = verbleib+neue+geburten
        zu = SONST_ZU+f['zu_antrag']+f['zu_familie']+f['zu_arbeit']+f['wieder']
        ab = sonst_ab()[j]+f['freiwillig']+f['vollzug']+f['weiter']
        fordere(abs(ende-anfang-zu+ab-GEBOREN+TOT) < 1e-5, 'Wanderungsbilanz')
        fordere(abs(ende-start_rest-neue_rest-geburten-sum(status.values())) < 1e-5, 'Statusbilanz')
        fordere(abs(sum(alt.values())+sum(zugaenge(p, j, t).values())+f['wieder']-
                    f['ab_neu']-f['ab_start']-sum(b.values())) < 1e-5, 'Ausreisekohorten')
        yield dict(jahr=j, anfang=anfang, zu=zu, ab=ab, saldo=zu-ab, geboren=GEBOREN,
                   gestorben=TOT, ende=ende, verbleib=verbleib, fort_start=START-verbleib-TOT*(j-2025),
                   hinzu=neue, geborene=geburten, **status, **f, **k)
        anfang = ende
