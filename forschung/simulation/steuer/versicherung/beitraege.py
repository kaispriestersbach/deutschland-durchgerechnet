"""Jahresbeiträge in Cent. PKV und übrige Träger bleiben separat nachvollziehbar."""
from dataclasses import dataclass, replace
from functools import lru_cache

from ..regeln import anteil, cent, fordere, sozial
from .bestand import GRENZE, MINDEST

REGEL = 69657*12
PRIVAT = 53600*12
PFLEGE = 10572*12
RV_ABZUG = 2934400


@dataclass(frozen=True)
class Regel:
    rente: str = "ziel"
    wechsel: bool = True
    kapital: str = "anteil"
    praemie: int = 100
    ziel: bool = True       # Sozialbeiträge bei Union und FDP auf 40 % senken
    kern: bool = False      # BSW ohne Freibetrag und höhere Grenzen, deren Höhe fehlt

    def __post_init__(self):
        fordere(self.rente in ("bestand", "regel", "ziel", "pflicht")
                and self.kapital in ("anteil", "voll", "ohne_neu")
                and self.praemie in (80, 100, 120), "Beitragsvariante")


def grenze(p, regel):
    if p == "bsw" and regel.kern:
        return 9660000
    return {"linke": 19320000, "bsw": 12558000}.get(p, 9660000)


def rente(a, p, regel):
    """Ersetzt alte Zahlungen. Keine zusätzlichen GRV-Beiträge auf Kapital."""
    if not a.gewinn:
        return 0
    ksk = a.rv == "kunst"
    vorhanden = {"ohne": 0, "regel": REGEL, "land": 31200*12,
                 "kunst": anteil(min(a.gewinn, 9660000), 930),
                 "grv": anteil(min(a.gewinn, 9660000), 1860),
                 "werk": anteil(min(a.gewinn, 9660000), 1860)}[a.rv]
    alle = p in ("linke", "bsw")
    offen = a.rv == "ohne" and (p in ("spd", "gruene") or (
        p == "union" and regel.rente in ("pflicht", "regel")))
    if regel.rente == "bestand" or not (alle or offen):
        return vorhanden
    deckel = grenze(p, regel)
    neu = anteil(min(a.gewinn, deckel), 930 if ksk else 1860)
    if regel.rente == "regel":
        # Regelbeitrag als Option für neue Fälle, Bestandsschutz für andere.
        return min(neu, REGEL) if a.rv == "ohne" else vorhanden
    return neu


@dataclass(frozen=True)
class Konto:
    eigen: int
    vorsorge: int
    arbeit: int
    mini: int
    rv_selbst: int = 0
    privat_eigen: int = 0
    privat_ag: int = 0
    auf_kapital: int = 0
    kapitalbasis: int = 0

    def werte(self):
        return self.eigen, self.vorsorge, self.arbeit, self.mini


def pkv(a, p, regel, rv):
    """Nur Erwachsene. Zuschuss und steuerlich abziehbarer Basisschutz als Näherung."""
    gesund = cent(PRIVAT*regel.praemie, 100)
    pflege = cent(PFLEGE*regel.praemie, 100)
    brutto = gesund+pflege
    zuschuss = cent(brutto, 2) if a.lohn else 0
    eigen = brutto-zuschuss
    abzug = anteil(gesund, 8000)+pflege-zuschuss
    # In dieser Gruppe liegen nur Löhne über der JAEG ohne Rentenbezug.
    lohn = min(a.lohn, grenze(p, regel))
    basis = max(0, lohn-(667200 if p == "bsw" and not regel.kern else 0))
    scale = 4000 if regel.ziel and p in ("union", "fdp") else 4190
    def beitrag(satz, wert=basis):
        return cent(wert*satz*scale, 4190*10000)
    an = beitrag(1060)
    return Konto(rv+eigen+an, min(rv, RV_ABZUG)+abzug+beitrag(930), zuschuss+beitrag(1060, lohn),
                 0, rv, eigen, zuschuss)


@lru_cache(180000)
def konto(a, k, p, mini, gruen_frei, linke_kv, regel):
    rv = rente(a, p, regel)
    neu_kv = regel.wechsel and p in ("linke", "bsw")
    if a.kv == "privat" and not neu_kv:
        return pkv(a, p, regel, rv)

    linke = p == "linke"
    bsw = p == "bsw"
    deckel = a.brutto if linke else 8599500 if bsw and not regel.kern else GRENZE
    scale = 4000 if regel.ziel and p in ("union", "fdp") else 4190
    # Pflegeanteil wie im bisherigen Modell, Kinderzahl einschließlich weiterer Berechtigter.
    pv = 180+(60 if not k and not a.rente and not a.ausbildung else -25*min(4, max(0, k-1)))
    voll = (1330 if linke else 1460 if bsw else 1710)+pv+180
    reduziert = voll-(0 if linke else 60)
    def beitrag(basis, satz):
        return cent(basis*satz*scale, 4190*10000)

    # Bestehende freiwillige Versicherung: Mindestbasis wirkt nur einmal.
    frei = a.kv == "frei" or (a.kv == "privat" and neu_kv and a.gewinn)
    minimum = MINDEST if frei and p not in ("fdp", "linke") else 0
    if a.gewinn:
        gebraucht = min(deckel, max(minimum, a.gewinn))
        satz = (linke_kv if linke else 730 if bsw else 855)+pv if a.rv == "kunst" else (
            reduziert if frei else voll)
        krank = beitrag(gebraucht, satz)
        eigen, abzug, ag, pauschal = krank+rv, krank+min(rv, RV_ABZUG), 0, 0
        # Bestehender Krankengeldanspruch in der Pflichtgruppe.
        if not frei:
            abzug -= beitrag(gebraucht, 30 if a.rv == "kunst" else 60)
        kern = a.gewinn
    else:
        # Der bestehende Lohn-/Rentenrechner erhält keine Kapitalbasis.
        ohne = replace(a, kapital=0) if a.kapital and linke else a
        eigen, abzug, ag, pauschal = sozial(ohne, k, p, mini, linke_kv=linke_kv, ziel=regel.ziel,
                                          kern=regel.kern)
        kern = a.lohn-pauschal+a.rente
        gebraucht = min(deckel, max(minimum, kern))
        luecke = max(0, gebraucht-kern)
        if kern and luecke:
            zusatz = beitrag(luecke, reduziert)
            eigen += zusatz
            abzug += zusatz

    # Beiträge auf Kapital nur auf den zusätzlichen Teil der gemeinsamen Basis.
    # Bei bestehendem freiwilligem Schutz keine zweite Abgabe für dieselben Euro.
    freiabzug, satz = 5100, reduziert
    einbezug = bool(frei)
    erweiterung = regel.kapital != "ohne_neu"
    if linke and erweiterung:
        einbezug, freiabzug = True, 0
        satz = voll if a.gewinn or regel.kapital == "voll" else linke_kv+pv
    elif p == "gruene" and gruen_frei >= 0 and not frei and erweiterung:
        einbezug, freiabzug = True, gruen_frei
        satz = voll if regel.kapital == "voll" else 855+pv
    kapital = 0
    if einbezug and a.kapital:
        basis = min(deckel, max(minimum, kern+max(0, a.kapital-freiabzug)))
        kapital = max(0, basis-gebraucht) if kern else basis
    auf_kapital = beitrag(kapital, satz)
    return Konto(eigen+auf_kapital, abzug+auf_kapital, ag, pauschal, rv,
                 auf_kapital=auf_kapital, kapitalbasis=kapital)


class PaketSV:
    """Übernimmt alle übrigen Regeln einschließlich Familien- und Tarifvarianten."""
    def __init__(self, m, regel=Regel()):
        self.modell = m
        self.regel = regel
        self.parameter = (m.p("sv"), m.mini_regel(), m.kapital_sv_frei,
                          getattr(m, "kv", None), regel)
        self.p, self.quelle, self.steuer = m.p, m.quelle, m.steuer

    def __getattr__(self, name):
        return getattr(self.modell, name)

    def konto(self, a, k):
        return konto(a, k, *self.parameter)

    def beitraege(self, a, k):
        return self.konto(a, k).werte()
