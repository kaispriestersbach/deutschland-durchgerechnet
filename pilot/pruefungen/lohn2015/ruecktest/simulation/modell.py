"""Künstliche Erwerbsbiografien. Kein Importpfad für Forschungsdaten."""
from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import product
from random import Random

from pilot.f1.pruefen import gruppe, lese
from ..pruefen import folgemonat, monatsbrutto

PLAN = lese("pilot/f1/plan.json")
B, T, ZIEL = (PLAN[k] for k in ("b_kandidat", "t", "ziel"))
GRENZE = PLAN["grenze_cent"]
VOR = tuple(PLAN["vorlauf"])
BAND = PLAN["vergleich_prozent_rechts_offen"]
FORMEN = {"kurz": 36, "teil": 96, "voll": 160}


def kalender():
    m = B
    while m < ZIEL:
        m = folgemonat(m)
        yield m


NACH = tuple(kalender())


@dataclass(frozen=True)
class Job:
    id: str
    betrieb: str
    form: str
    satz: int  # Cent je Stunde vor zusätzlichem Eingriff
    zeit: int  # bezahlte Stunden, einschließlich Mehrarbeit
    zulage: int = 0  # laufende Cent im Monat
    recht: str = "regel"
    tarif: int = 0  # fiktiver bereits vereinbarter Sockel ab T

    def __post_init__(self):
        if (self.form not in FORMEN or self.recht not in PLAN["reichweite"]
                or not self.id or not self.betrieb
                or any(type(x) is not int or x < 0 for x in
                       (self.satz, self.zeit, self.zulage, self.tarif))):
            raise ValueError("Fehler im Kunstjob")

    @property
    def brutto(self):
        return self.satz * self.zeit + self.zulage


@dataclass(frozen=True)
class Person:
    id: str
    region: int
    branche: str
    vor: tuple  # genau B−11 bis B, je Monat ein vollständiger Jobbestand

    def __post_init__(self):
        if len(self.vor) != 12 or any(not jobs for jobs in self.vor):
            raise ValueError("Kunstvorlauf unvollständig")
        for jobs in self.vor:
            brutto(jobs)


def brutto(jobs):
    if len({j.id for j in jobs}) != len(jobs):
        raise ValueError("Doppelter Job")
    # Nur die vollständig simulierte Welt belegt mit () einen ganzen Monat ohne Job.
    return monatsbrutto([j.brutto for j in jobs], vollstaendig=True, ohne_verdienst=not jobs)


def zuteilung(p, band="nah", modus="B"):
    """Gleiche Job-ID über drei Monate verlangen. Keine Folgedaten als Argument."""
    fenster = {"B": p.vor[-1:], "mittel": p.vor[-3:], "placebo": p.vor[:1]}[modus]
    kandidaten = []
    offen = False
    for j in fenster[-1]:
        if j.recht != "regel":
            offen |= j.recht in ("offen", "sonderpfad")
            continue
        werte = [a.satz for jobs in fenster for a in jobs if a.id == j.id and a.recht == "regel"]
        if len(werte) != len(fenster):
            offen = True
            continue
        kandidaten.append((Fraction(sum(werte), len(werte)), -j.brutto, j.id, j.form))
    if not kandidaten:
        return ("offen" if offen else "ausgenommen"), None
    satz, _, _, form = min(kandidaten)
    if offen and satz >= GRENZE:
        return "offen", None
    return gruppe(satz, "regel", BAND[band]), (p.region, p.branche, form)


def panel(seed, regionen):
    """Bewusst besetzte Vergleichszellen, keine Nachbildung der Bevölkerungsanteile."""
    if type(regionen) is not int or regionen < 1:
        raise ValueError("Regionenzahl")
    rng = Random(seed)
    for r, zweig, form in product(range(regionen), ("A", "B"), FORMEN):
        betrieb = f"{r}-{zweig}"
        # Mindestanzahl in jedem Band, ungleiche Zahl Betroffener.
        saetze = [760, 800, 822, 844] + [810] * (r % 3) + [855, 880, 910, 926, 956, 1000]
        for i, satz in enumerate(saetze):
            pid = f"{betrieb}-{form}-{i}"
            job = Job("H", betrieb, form, satz, FORMEN[form] + rng.randint(-3, 3),
                      rng.choice((0, 0, 500)), tarif=860 if i == 2 and zweig == "B" else 0)
            neben = (Job("N", betrieb + "N", "kurz", 960, 12),) if i == 1 else ()
            # Vorübergehender Einbruch am Rand und gemeinsame Monatsschwankungen.
            vor = tuple((replace(job, satz=862 if i == 3 and k < 11 else satz,
                                 zeit=job.zeit + (k % 3 - 2)),) + neben for k in range(12))
            yield Person(pid, r, zweig, vor)


@dataclass(frozen=True)
class Regel:
    aktiv: bool = True
    kuerzung: int = 0  # Prozent vom jeweiligen Stundenangebot, nicht kumulativ
    zusatzaustritt: int = 0  # je 10.000 Monate mit ungedeckter Lücke
    ausstrahlung: int = 0  # Cent je Stunde im nahen Band
    einhaltung: int = 100  # Prozent der Jobs nach festem Los

    def __post_init__(self):
        if type(self.aktiv) is not bool or any(
                type(x) is not int or not 0 <= x <= grenze
                for x, grenze in ((self.kuerzung, 100), (self.zusatzaustritt, 9800),
                                  (self.ausstrahlung, 850), (self.einhaltung, 100))):
            raise ValueError("Szenario außerhalb des Modellbereichs")


OHNE = Regel(False)
MECHANISCH = Regel()
REAKTION = Regel(kuerzung=5, zusatzaustritt=35, einhaltung=90)
STRESS = Regel(kuerzung=10, zusatzaustritt=70, ausstrahlung=20, einhaltung=80)


def luecke(j, monat):
    return monat >= T and j.recht == "regel" and max(j.satz, j.tarif) < GRENZE


def abrechnung(j, monat, regel, los=0):
    """Sockel in beiden Welten anwenden. Keine Änderung des latenten Angebots."""
    if j.recht in ("offen", "sonderpfad"):
        raise ValueError("Ungeklärter oder gesonderter Pfad")
    satz = max(j.satz, j.tarif) if monat >= T else j.satz
    zeit = j.zeit
    if regel.aktiv and monat >= T and j.recht == "regel":
        if satz < GRENZE and los < regel.einhaltung:
            satz = GRENZE
            zeit = (zeit * (100 - regel.kuerzung) + 50) // 100
        elif GRENZE <= satz < 935:
            satz += regel.ausstrahlung
    return replace(j, satz=satz, zeit=zeit)


def referenz(p, monat, reform):
    return tuple(abrechnung(j, monat, MECHANISCH if reform else OHNE) for j in p.vor[-1])


def schocks(seed, regionen):
    # Gemeinsame Stundenschwankung innerhalb einer Region und eines Monats.
    rng = Random(f"region/{seed}")
    return {(r, m): rng.choice((-3, 0, 0, 3)) for r in range(regionen) for m in NACH}


@dataclass(frozen=True)
class Mobilitaet:
    """Monatliche Schwellen je 10.000. Standard bleibt der ursprüngliche Kunstversuch."""
    ab_kurz: int = 150
    ab_sonst: int = 85
    ein: int = 1800
    wechsel: int = 180
    formwechsel: int = 120

    def __post_init__(self):
        if any(type(x) is not int or not 0 <= x <= 10000 for x in vars(self).values()):
            raise ValueError("Ungültige Übergangsrate")

    def abgang(self, form):
        return self.ab_kurz if form == "kurz" else self.ab_sonst


def verlauf(p, seed, regel, umfeld, *, paar=None, mobilitaet=Mobilitaet(), monate=NACH, markt=None):
    """Alle Zufallszahlen auch für inaktive Zustände ziehen, pro Person fester Strom."""
    rng = Random(f"person/{seed}/{p.id if paar is None else paar}")
    jobs = p.vor[-1]
    lose = {j.id: rng.randrange(100) for j in jobs}
    if paar is not None and len(jobs) == 1:
        # Auch ohne Nebenjob dessen Los verbrauchen, damit die Monatslose übereinstimmen.
        rng.randrange(100)
    for m in monate:
        # Feste Reihenfolge unabhängig von früheren Ereignissen in beiden Welten.
        ab, ein, wechsel, formwechsel, zweit, ende = (rng.randrange(10000) for _ in range(6))
        form = rng.choice(tuple(FORMEN))
        angebot = rng.randrange(775, 1051)
        sprung = rng.choice((-15, 0, 10, 25))
        zeit = rng.randint(-3, 3)
        los_h, los_n = rng.randrange(100), rng.randrange(100)
        if not jobs:
            eintritt = (ein < mobilitaet.ein if markt is None else markt.ziel(None, ein))
            if eintritt:
                daten = ((form, angebot, FORMEN[form]) if markt is None else
                         markt.angebot(eintritt, form, angebot))
                jobs = (Job("H" + m, p.id + m, *daten),)
                lose[jobs[0].id] = los_h
        else:
            h, *neben = jobs
            risiko = mobilitaet.abgang(h.form) if markt is None else markt.abgang(h)
            if regel.aktiv and luecke(h, m) and lose[h.id] < regel.einhaltung:
                risiko += regel.zusatzaustritt
            if ab < risiko:
                jobs = ()  # gemeinsamer Abgang aus sämtlichen Jobs
            else:
                if markt is not None:
                    ziel = markt.ziel(h, ab)
                    if wechsel < mobilitaet.wechsel:
                        h = Job("H" + m, p.id + m, *markt.angebot(ziel, form, angebot))
                        lose[h.id] = los_h
                    elif ziel != markt.klasse(h) or formwechsel < mobilitaet.formwechsel:
                        art, lohn, umfang = markt.angebot(ziel, form, angebot)
                        h = replace(h, form=art, satz=lohn, zeit=umfang)
                elif wechsel < mobilitaet.wechsel:
                    h = Job("H" + m, p.id + m, form, angebot, FORMEN[form])
                    lose[h.id] = los_h
                elif formwechsel < mobilitaet.formwechsel:
                    h = replace(h, form=form, zeit=FORMEN[form])
                elif m.endswith("-01"):
                    h = replace(h, satz=max(650, h.satz + sprung))
                if neben and ende < 700:
                    neben = []
                elif not neben and zweit < 140:
                    neben = [Job("N" + m, p.id + "N" + m, "kurz", angebot, 12)]
                    lose[neben[0].id] = los_n
                jobs = (h, *neben)
        ausgabe = []
        for i, j in enumerate(jobs):
            basis = j if i else replace(j, zeit=j.zeit + zeit + umfeld[p.region, m])
            ausgabe.append(abrechnung(basis, m, regel, lose[j.id]))
        yield tuple(ausgabe)
