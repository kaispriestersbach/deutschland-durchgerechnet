"""Q.1 – ein Monatsübergang je Welt. Beträge in Cent, Zeiten in Monatsstunden."""
from dataclasses import dataclass, replace
from math import isfinite
from typing import Optional


@dataclass(frozen=True)
class Politik:
    boden: int
    grenze: int

    def __post_init__(self):
        if self.boden < 0 or self.grenze <= 0:
            raise ValueError("Ungültige Politik")


@dataclass(frozen=True)
class Stelle:
    betrieb: str
    lohn: int
    stunden: float

    def __post_init__(self):
        if not self.betrieb or self.lohn <= 0 or not 0 < self.stunden < float("inf"):
            raise ValueError("Ungültige Stelle")

    @property
    def brutto(self):
        return round(self.lohn * self.stunden)

    def form(self, politik):
        if self.brutto <= politik.grenze:
            return "kurz"
        return "teil" if self.stunden < 130 else "voll"


@dataclass(frozen=True)
class Zustand:
    stelle: Optional[Stelle]
    dauer: int = 1  # laufende Monate im Betrieb bzw. ohne Hauptjob

    def __post_init__(self):
        if self.dauer < 1:
            raise ValueError("Dauer muss positiv sein")

    @property
    def brutto(self):
        return self.stelle.brutto if self.stelle else 0


@dataclass(frozen=True)
class Regeln:
    """Nullwerte frieren den Arbeitsmarkt für isolierte Gegenproben ein."""
    eta: float = 0.
    abgang_kurz: float = 0.
    abgang_teil: float = 0.
    abgang_voll: float = 0.
    trennung: float = 0.  # Änderung der Wahrscheinlichkeit je relativer Lohnlücke
    einstieg: float = 0.
    suchdauer: float = 0.
    freigabe: float = 1.
    einstellung: float = 0.  # Abschlag auf die Freigabe je Lohnlücke, auch negativ
    wechsel: float = 0.
    erhoehung: float = 0.
    mini_halten: float = 0.

    def __post_init__(self):
        if not all(map(isfinite, vars(self).values())) or min(self.eta, self.suchdauer) < 0:
            raise ValueError("Ungültige Reaktionsparameter")
        for p in (self.abgang_kurz, self.abgang_teil, self.abgang_voll,
                  self.einstieg, self.freigabe, self.wechsel, self.erhoehung, self.mini_halten):
            if not 0 <= p <= 1:
                raise ValueError("Ungültige Wahrscheinlichkeit")


@dataclass(frozen=True)
class Ereignis:
    """Extern vorgegebene Gelegenheit und unabhängige Lose aus [0, 1)."""
    angebot: Stelle
    abgang: float
    kontakt: float
    freigabe: float
    plus: float
    deckel: float
    angebotsdeckel: float


def luecke(stelle, politik):
    return max(0., politik.boden / stelle.lohn - 1)


def anpassen(stelle, mini, politik, regeln, los):
    lohn = max(stelle.lohn, politik.boden)
    zeit = stelle.stunden * (stelle.lohn / lohn) ** regeln.eta
    if mini and los < regeln.mini_halten:
        zeit = min(zeit, politik.grenze / lohn)
    return Stelle(stelle.betrieb, lohn, zeit)


def monat(vorher, alt, neu, ereignis, regeln):
    """Nur der eigene Vormonat und der heutige Schock sind zugänglich."""
    job = vorher.stelle
    e, r = ereignis, regeln
    if job is None:
        kontakt = r.einstieg / (1 + r.suchdauer * (vorher.dauer - 1))
        fortsetzung = Zustand(None, vorher.dauer + 1)
    else:
        form = job.form(alt)
        basis = {"kurz": r.abgang_kurz, "teil": r.abgang_teil, "voll": r.abgang_voll}
        if e.plus < r.erhoehung:
            job = replace(job, lohn=round(job.lohn * 1.03))
        risiko = basis[form] + r.trennung * luecke(job, neu)
        if e.abgang < min(1., max(0., risiko)):
            return Zustand(None)  # früheste Rückkehr im Folgemonat
        bleibe = anpassen(job, form == "kurz", neu, r, e.deckel)
        fortsetzung = Zustand(bleibe, vorher.dauer + 1)
        kontakt = r.wechsel
        if e.angebot.betrieb == job.betrieb:
            return fortsetzung

    # Ein identisches Angebot kann je nach Politik oder Verlauf anders enden.
    frei = r.freigabe - r.einstellung * luecke(e.angebot, neu)
    if e.kontakt < kontakt and e.freigabe < max(0., min(1., frei)):
        angebot = anpassen(e.angebot, e.angebot.brutto <= neu.grenze,
                           neu, r, e.angebotsdeckel)
        if angebot.brutto > fortsetzung.brutto:
            return Zustand(angebot)
    return fortsetzung


def verlauf(start, politik, folge, regeln):
    """Folge enthält Paare aus Monatsereignis und aktuell geltender Politik."""
    zustand = start
    for ereignis, aktuell in folge:
        zustand = monat(zustand, politik, aktuell, ereignis, regeln)
        yield zustand
        politik = aktuell
