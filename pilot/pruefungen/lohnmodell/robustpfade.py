"""Gepaarte Belastungsrechnung. NumPy parallelisiert die Zellen, nicht die Prozesse."""
from dataclasses import dataclass
import json
from random import Random

import numpy as np

from . import persistenz as p
from .basis import ORT, PLAN as BASIS, q
from .kern import Stelle

PLAN = json.loads((ORT / "robustheit.json").read_bytes())
TEMPO = json.loads((ORT / "arbeitszeit.json").read_bytes())["d"]
MINI = json.loads((ORT / "wechsel.json").read_bytes())["bossler"]["regulaer"][0]
VOLL = json.loads((ORT / "interaktion.json").read_bytes())["voll_teil"][0]


@dataclass(frozen=True)
class Probe:
    basis: str = "Q.3"
    sofort: bool = False
    stunden: float = 1.
    deckel: bool = True
    wechsel: bool = False
    ausfall: float = 0.
    fortschreiben: bool = True
    grenze: int = 45000
    lohn: bool = True
    einheitlich: bool = False
    nur_mini: bool = False
    nur_eintritt: bool = False
    nur_lohn_fort: bool = False
    nur_zeit_fort: bool = False
    neue_grenze: bool = False
    einmal: bool = False


@dataclass
class Stand:
    status: np.ndarray
    lohn: np.ndarray
    zeit: np.ndarray
    eintritt: np.ndarray
    getroffen: np.ndarray
    brutto: np.ndarray
    bezahlt: np.ndarray
    satz: np.ndarray
    gekuerzt: np.ndarray
    wiederholt: np.ndarray


def form(w, h, grenze):
    return np.where(np.rint(w*h) <= grenze, 2, np.where(h < 130, 1, 0))


def auswahl(pool, los):
    return pool[(los*len(pool)).astype(int)]


def ereignisse(jahr, stellen, gruppe, starts):
    """Q.1-Zufallsfolgen. Zusätzliche Lose unabhängig, vor jedem Pfad fixiert."""
    pool = tuple(stellen.values())
    n = len(gruppe)*len(starts)
    daten = np.empty((q.VORLAUF[jahr]+13, 7, n))
    for k, seed in enumerate(starts):
        for j, pid in enumerate(gruppe):
            band = q.lose(jahr, seed, pid, pool)
            extra = Random(f"bilanz/{jahr}/{seed}/{pid}").random()
            daten[:, :, k*len(gruppe)+j] = [
                (e.abgang,e.kontakt,e.freigabe,e.plus,e.deckel,e.angebotsdeckel,extra) for e in band]
    return daten


def startwerte(jahr, alternativ=False):
    stellen, gruppe = q.ausgang(jahr)
    if alternativ:
        if jahr != 2022:
            raise ValueError("Alternative Lohnskala nur für 2022")
        alt, _ = q.ausgang(2015)
        for pid in gruppe:
            j = alt[pid]
            w = 1045 + int(155*((j.lohn-300)/550)**2.472)
            h = min(j.stunden, 45000//w) if j.form(q.WELTEN[2015]["basis"]) == "kurz" else j.stunden
            stellen[pid] = Stelle(j.betrieb, w, h)
    return stellen, gruppe


class Panel:
    def __init__(self, jahr, starts, alternativ=False):
        self.jahr, self.starts = jahr, starts
        self.stellen, self.gruppe = startwerte(jahr, alternativ)
        self.n = len(self.gruppe)
        self.p = p.kalibrieren()
        self.vor = q.VORLAUF[jahr]
        self.boden = q.WELTEN[jahr]["paket"].boden
        self.ober = BASIS["lohn"]["grenzen"][str(jahr)][1]
        self.ereignisse = ereignisse(jahr, self.stellen, self.gruppe, starts)
        jobs = [self.stellen[i] for i in self.gruppe] * len(starts)
        w = np.array([j.lohn for j in jobs])
        h = np.array([j.stunden for j in jobs], dtype=float)
        self.start = Stand(form(w,h,45000), w, h, self.band(w), np.zeros_like(w,bool),
                           np.rint(w*h), h, w, np.zeros_like(w,bool), np.zeros_like(w,bool))
        self.form_cdf = np.array(list(map(p.b.cdf, self.p["form_monat"])))
        self.rueck = np.array(p.b.cdf(self.p["eintritt"]))
        self.eta = np.array(PLAN["eta"][str(jahr)])
        self.eintrittslos = self.ereignisse[0,5]

    def band(self, w):
        return (w >= self.boden).astype(int) + (w >= self.ober)

    def markt(self, name):
        if name == "Q.2":
            return p.b.Basis(self.jahr, self.stellen, self.p)
        option = {"Q.3": {}, "anfang": {"gewicht": 0.}, "eintritt": {"gewicht": 1.},
                  "termin": {"jahrestermin": True}}
        return p.Persistenz(self.jahr, self.stellen, self.p, **option[name])


class Lauf:
    """Ein Mobilitätsprofil je Stapel. Erste Dimension Szenario, zweite Person und Start."""
    reformstand = Stand

    def __init__(self, panel, name):
        self.panel = panel
        self.name = name
        m = self.m = panel.markt(name)
        self.zeiten = [np.asarray(x) for x in m.zeiten]
        self.loehne = [np.asarray(x) for x in m.loehne]
        self.faktoren = np.array(m.faktoren+[1.])
        self.regel = np.empty((3,3,2))
        self.jahresregel = np.empty_like(self.regel)
        # Alle 720 Fälle starten im unteren Band. Index 1 ist das Eintrittsband.
        if np.any(panel.start.eintritt != 0):
            raise ValueError("Falsche Startkohorte")
        for j in range(3):
            for k in range(3):
                self.regel[j,k] = m.lohn[k] if name == "Q.2" else m.regeln[0,j,k]
                if name == "termin":
                    self.jahresregel[j,k] = m.regeln[0,j,k,"jahr"]
        self.basis = self.ohne_reform()

    def normal(self, z, t, grenze=45000, mini_grenze=None):
        a, kontakt, frei, plus, zeit, _, _ = self.panel.ereignisse[t]
        alt = z.status
        neu = (self.panel.form_cdf[alt] <= a[:,None]).sum(axis=-1)
        extern = (alt >= 3) | (kontakt < self.m.wechsel)
        band = self.panel.band(z.lohn)
        regel = self.regel[z.eintritt,band]
        if self.name == "termin":
            termin = (self.panel.eintrittslos*12).astype(int) == t % 12
            regel = np.where((termin & ~extern)[...,None], self.jahresregel[z.eintritt,band], regel)
        ziel = (np.where((alt >= 3)[...,None], self.panel.rueck, regel) <= plus[:,None]).sum(axis=-1)
        if self.name == "termin":
            ziel = np.where(termin | extern, ziel, band)
        w = np.choose(ziel, [auswahl(x,frei) for x in self.loehne])
        w = np.where((alt < 3) & (band == ziel), z.lohn, w)
        idx = np.minimum(neu,2)
        h = np.choose(idx, [auswahl(x,zeit) for x in self.zeiten])
        h = np.where((alt == 2) & (neu < 2), h*self.faktoren[idx], h)
        h = np.where((alt == neu) & ~extern, z.zeit, h)
        # Reguläres Angebot unter den alten Konditionen. Umklassifizierung erst danach.
        deckel = grenze if mini_grenze is None else mini_grenze
        h = np.where(neu == 2, np.minimum(h,deckel/w),
                     np.where(neu == 1, np.clip(h,(grenze+1)/w,129.99), np.maximum(h, np.maximum(130,(grenze+1)/w))))
        return neu, w, h, extern

    def stundenregel(self, z, s, neu, extern, umbau, kuerzung, eta, h, w, satz, limit):
        """Historische Regel der Zwischenbilanz, einschließlich Einmal-Gegenprobe."""
        gekuerzt = z.gekuerzt & ~extern
        sperre = s["einmal"] & s["fortschreiben"] & gekuerzt
        wiederholt = z.wiederholt | (gekuerzt & kuerzung & ~sperre)
        bezahlt = h*(w/satz)**np.where(sperre,0.,eta)
        bezahlt = np.where(limit, np.minimum(bezahlt,s["grenze"]/satz), bezahlt)
        return bezahlt, gekuerzt | kuerzung, wiederholt, {}

    def schritt(self, z, t, s=None):
        angebot = 45000 if s is None else np.where(s["neue_grenze"], s["grenze"], 45000)
        mini = None if s is None else s.get("mini_grenze")
        neu, w, h, extern = self.normal(z, t, angebot, mini)
        if mini is not None:
            angebot = np.where(neu == 2, mini, angebot)
        zusatz = {}
        aktiv = neu < 3
        getroffen = z.getroffen
        gekuerzt = z.gekuerzt & ~extern
        wiederholt = z.wiederholt
        grenze = 45000
        bezahlt, satz = h, w
        if s is not None:
            grenze = s["grenze"]
            monat = t-self.panel.vor+1
            tempo = TEMPO[str(self.panel.jahr)]
            qwert = (1-(1-tempo["wert"])**monat if tempo["art"] == "aufbau" else tempo["wert"])
            los = self.panel.ereignisse[t,5]
            umsetzung = s["sofort"] | (self.panel.ereignisse[t,6] < qwert)
            luecke = aktiv & s["lohn"] & umsetzung & (w < self.panel.boden)
            erst = luecke & ~getroffen
            getroffen = getroffen | erst
            art = form(w, h, angebot)
            risiko = s["ausfall"] * (~s["nur_mini"] | (art == 2))
            aus = erst & (los < risiko) & (~s["nur_eintritt"] | (z.status >= 3))
            # Bei gescheitertem Einstieg bleibt der vorherige Außenstatus erhalten.
            neu = np.where(aus, np.where(z.status >= 3, z.status, 5), neu)
            aktiv = neu < 3
            umbau = erst & s["wechsel"] & ~aus & (
                los >= 1 - np.choose(art, [VOLL,0.,MINI]))
            satz = np.where(luecke,self.panel.boden,w)
            eta = s["stunden"]*np.where(s["einheitlich"],1.,self.panel.eta[art])
            kuerzung = luecke & aktiv & ~umbau & (eta > 0)
            limit = luecke & (art == 2) & s["deckel"]
            bezahlt, gekuerzt, wiederholt, zusatz = self.stundenregel(
                z, s, neu, extern, umbau, kuerzung, eta, h, w, satz, limit)
            teil = auswahl(self.zeiten[1], self.panel.ereignisse[t,4])
            bezahlt = np.where(umbau, np.maximum(teil,(grenze+1)/satz), bezahlt)
            # Schattenlohn und -stunden sind eigene Vertragswerte dieses Zweigs.
            # Bei Umwandlung gilt die neue Stundenzahl auch für die Fortschreibung.
            w = np.where(s["fortschreiben"] | s["nur_lohn_fort"], satz, w)
            h = np.where(s["fortschreiben"] | s["nur_zeit_fort"] | umbau, bezahlt, h)
        status = np.where(aktiv,form(satz,bezahlt,grenze),neu)
        eintritt = np.where(extern,self.panel.band(w),z.eintritt)
        klasse = Stand if s is None else self.reformstand
        return klasse(status, np.where(aktiv,w,0), np.where(aktiv,h,0),
                     np.where(aktiv,eintritt,0), getroffen,
                     np.where(aktiv,np.rint(satz*bezahlt),0), np.where(aktiv,bezahlt,0),
                     np.where(aktiv,satz,0), gekuerzt & aktiv, wiederholt, **zusatz)

    def ohne_reform(self):
        z = self.panel.start
        pfad = []
        for t in range(self.panel.vor+13):
            z = self.schritt(z,t)
            pfad.append(z)
        return pfad

    def paar(self, proben):
        if any(x.basis != self.name for x in proben):
            raise ValueError("Unterschiedliche Basisregeln")
        s = {k:np.array([getattr(x,k) for x in proben])[:,None]
             for k in vars(proben[0]) if k != "basis"}
        z = self.basis[self.panel.vor-1]
        for t in range(self.panel.vor, self.panel.vor+13):
            z = self.schritt(z,t,s)
            yield self.basis[t], z
