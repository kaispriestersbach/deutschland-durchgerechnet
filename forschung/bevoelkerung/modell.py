"""#92 · Synthetische EVS-Haushalte. Geld in Euro, Monatsströme und Bestände getrennt."""
import csv
from collections import defaultdict
from dataclasses import dataclass, replace
from math import fsum
from pathlib import Path
from typing import Optional

from programmauftrag.r1.konten import fordere, teile

ORT = Path(__file__).resolve().parent
TYPEN = ("Allein", "Alleinerziehend", "Paar", "PaarMitKind", "Sonstige")
KLASSEN = (0, 900, 1300, 1500, 2000, 2600, 3600, 5000)
BESTAND = ("Geld", "Immobilien", "Schulden")


def lesen(name):
    with (ORT / (name+".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def wert(s):
    if s == "/":
        return None
    if s == "–":
        return 0
    return int(s.strip("()"))


def schluessel(z):
    return z["Typ"], int(z["Ab"])


def zellen():
    alle = lesen("zellen")
    d = {schluessel(z): z for z in alle}
    fordere(len(alle) == len(d) == 40 and set(d) == {(t, a) for t in TYPEN for a in KLASSEN},
            "Fehlende oder doppelte Gruppe")
    return {k: z for k, z in d.items() if wert(z["Tausend"]) is not None}


def rangmittel(gewichte, quelle, feld):
    """Überlappende Rangintervalle statt identischer Eurogrenzen bei Selbsteinstufung."""
    neu = [sum(w for (_, a), w in gewichte.items() if a == k) for k in KLASSEN]
    alt = [int(quelle[str(k)]["Tausend"]) for k in KLASSEN]
    # Beide Ränder auf dieselbe ganzzahlige Länge bringen.
    start, ergebnis = 0, {}
    for k, n in zip(KLASSEN, neu):
        ende = start+n*sum(alt)
        links = betrag = 0
        for a, m in zip(KLASSEN, alt):
            rechts = links+m*sum(neu)
            teil = max(0, min(ende, rechts)-max(start, links))
            v = quelle[str(a)]
            betrag += teil*(int(v[feld])/m if feld == "Eigentum_Tausend" else int(v[feld])*100)
            links = rechts
        ergebnis[k] = betrag/(ende-start)
        start = ende
    return ergebnis


def vermoegen(zellen, variante):
    """Komponentenweise Anpassung der Zellsummen an Typ und Einkommensrang."""
    fordere(variante in ("gemeinsam", "Typ", "Rang"), "Zuordnung Vermögen")
    quelle = {z["Gruppe"]: z for z in lesen("bestand")}
    w = {k: wert(z["Tausend"]) for k, z in zellen.items()}
    ausgabe = {k: {} for k in w}
    for feld in BESTAND:
        rang = rangmittel(w, quelle, feld)
        typ = {t: int(quelle[t][feld])*100 for t in TYPEN}
        zeile = {t: typ[t]*sum(w[k] for k in w if k[0] == t) for t in TYPEN}
        spalte = {a: rang[a]*sum(w[k] for k in w if k[1] == a) for a in KLASSEN}
        faktor = sum(zeile.values())/sum(spalte.values())
        daten = {k: w[k]*rang[k[1]] for k in w}
        if variante == "Typ":
            daten = {k: w[k]*typ[k[0]] for k in w}
        if variante == "gemeinsam":
            # Schutz der beobachteten Typgewichte. Keine neuen Haushaltstypen erzeugen.
            for _ in range(250):
                for achse, ziel, skala in [(0, zeile, 1), (1, spalte, faktor)]:
                    for gruppe, soll in ziel.items():
                        keys = [k for k in w if k[achse] == gruppe]
                        f = soll*skala/fsum(daten[k] for k in keys)
                        for k in keys:
                            daten[k] *= f
                if all(abs(fsum(daten[k] for k in w if k[0] == t)/s-1) < 1e-10
                       for t, s in zeile.items()):
                    break
            else:
                raise ValueError("Keine gemeinsame Anpassung")
        for k in w:
            ausgabe[k][feld] = daten[k]/w[k]
    return ausgabe


def eigentum(zellen, variante):
    """Haus- und Grundbesitz. Rangverlauf über einen Chancenfaktor je Typ verschieben."""
    quelle = {z["Gruppe"]: z for z in lesen("bestand")}
    w = {k: wert(z["Tausend"]) for k, z in zellen.items()}
    rang = rangmittel(w, quelle, "Eigentum_Tausend")
    quoten = {}
    for t in TYPEN:
        keys = [k for k in w if k[0] == t]
        ziel = int(quelle[t]["Eigentum_Tausend"])/int(quelle[t]["Tausend"])
        def q(k, faktor):
            p = rang[k[1]]
            return faktor*p/(1-p+faktor*p)
        lo, hi = 0., 100.
        for _ in range(60):
            f = (lo+hi)/2
            if fsum(w[k]*(q(k, f)-ziel) for k in keys) < 0:
                lo = f
            else:
                hi = f
        for k in keys:
            quoten[k] = {"Typ": ziel, "Rang": rang[k[1]], "gemeinsam": q(k, f)}[variante]
    return quoten


def profile(n, quote, kapital, streuung):
    """Zwei Profile je Eigentumsstatus. Erhält alle drei Bestandsmittel bis auf Euro-Rundung."""
    mit = round(n*quote)
    ohne = n-mit
    massen = [round(ohne/5), ohne-round(ohne/5), mit-round(mit/5), round(mit/5)]
    fordere(min(massen) > 0, "Profilgewicht")
    faktoren = ([0, .35, .85, 4], [0, 0, .75, 2], [.2, 0, 1.8, .6])
    if not streuung:
        faktoren = ([1]*4, [0, 0, 1, 1], [1]*4)
    werte = []
    for feld, skala in zip(BESTAND, faktoren):
        mittel = fsum(m*s for m, s in zip(massen, skala))/n
        werte.append([round(kapital[feld]*s/mittel) for s in skala])
    return list(zip(massen, *werte))


def familien(k, n, kinder):
    if k[0] in ("Allein", "Paar"):
        return {"0": n}
    if k[0] == "Sonstige":
        return {"offen": n}
    daten = {z["Kinder"]: wert(z["Tausend"]) for z in kinder if schluessel(z) == k}
    bekannt = {i: x for i, x in daten.items() if x}
    rest = n-sum(bekannt.values())
    fordere(rest >= -2, "Kindergewichte")
    if rest > 0 and None in daten.values():
        bekannt["Anzahl offen"] = rest
    return teile(n, bekannt)


@dataclass(frozen=True)
class Haushalt:
    id: str
    typ: str
    ab: int
    kinder: str
    gewicht: int
    brutto: int
    netto: int
    erwerb: Optional[int]
    vermoegenseinkommen: Optional[int]
    oeffentlich: int
    kindergeld_mittel: Optional[int]
    algii: Optional[int]
    geld: int
    immobilien: int
    schulden: int
    konsum: int
    wohnen: int
    nahrung: int
    teilkorb_cent: Optional[int] = None

    @property
    def bestand(self):
        return self.geld+self.immobilien-self.schulden

    @property
    def rest(self):
        return self.netto-self.konsum

    @property
    def sonstiges_brutto(self):
        if self.erwerb is None or self.vermoegenseinkommen is None:
            return None
        return self.brutto-self.oeffentlich-self.erwerb-self.vermoegenseinkommen

    def __post_init__(self):
        fordere(self.gewicht > 0 and type(self.gewicht) is int, "Gewicht")
        fordere(0 <= self.nahrung and 0 <= self.wohnen and
                self.nahrung+self.wohnen <= self.konsum, "Konsum")
        fordere(self.algii is None or 0 <= self.algii <= self.oeffentlich-(self.kindergeld_mittel or 0),
                "Transfer doppelt gezählt")
        fordere(min(self.geld, self.immobilien, self.schulden) >= 0, "Bestand")
        fordere(self.teilkorb_cent is None or
                type(self.teilkorb_cent) is int and 0 <= self.teilkorb_cent <= 100*self.nahrung,
                "Teilkorb")


@dataclass(frozen=True)
class Annahmen:
    zuordnung: str = "gemeinsam"
    zahlung: int = 900
    niedrige_zuerst: bool = True
    streuung: bool = True


def haushalte(annahmen=Annahmen()):
    """Ein Datensatz pro Teilgewicht. Bezug ist im öffentlichen Transfer bereits enthalten."""
    fordere(type(annahmen.zahlung) is int and annahmen.zahlung > 0, "Zahlbetrag")
    basis, kinder = zellen(), lesen("kinder")
    kapital = vermoegen(basis, annahmen.zuordnung)
    quoten = eigentum(basis, annahmen.zuordnung)
    for k, z in basis.items():
        typ, ab = k
        def euro(feld):
            return wert(z[feld])
        mittel = euro("ALGII")
        betrag = min(annahmen.zahlung, euro("Oeffentlich")-(euro("Kindergeld") or 0))
        fordere(mittel is None or 0 <= mittel <= betrag, "Unmögliche Bezugsquote")
        for anzahl, n in familien(k, euro("Tausend"), kinder).items():
            if not n:
                continue
            teile_hh = profile(n*1000, quoten[k], kapital[k], annahmen.streuung)
            massen = [x[0] for x in teile_hh]
            bezug = (teile(n*1000, {1: mittel, 0: betrag-mittel})[1] if mittel else 0)
            if annahmen.niedrige_zuerst:
                anteile = [0]*len(massen)
                for j in sorted(range(len(massen)), key=lambda i:
                                teile_hh[i][1]+teile_hh[i][2]-teile_hh[i][3]):
                    anteile[j] = min(massen[j], bezug)
                    bezug -= anteile[j]
            else:
                anteile = list(teile(bezug, dict(enumerate(massen))).values())
            for j, (_, geld, immobilien, schulden) in enumerate(teile_hh):
                for b, gewicht in [(1, anteile[j]), (0, massen[j]-anteile[j])]:
                    if gewicht:
                        status = "x" if mittel is None else str(b)
                        yield Haushalt(f"{typ}-{ab}-{anzahl}-{j}-{status}", typ, ab, anzahl, gewicht,
                                       euro("Brutto"), euro("Netto"), euro("Erwerb"),
                                       euro("Vermoegenseinkommen"), euro("Oeffentlich"),
                                       euro("Kindergeld"), None if mittel is None else b*betrag,
                                       geld, immobilien, schulden, euro("Konsum"), euro("Wohnen"),
                                       euro("Nahrung"))


def dezile(daten, klassenweise=False):
    """Haushaltsnetto ohne Bedarfsgewichtung, Haushaltsgewichte als Häufigkeiten."""
    gruppen = defaultdict(dict)
    ids = set()
    for h in daten:
        fordere(h.id not in ids, "Doppelte Kennung")
        gruppen[h.ab if klassenweise else h.netto][h.id] = h
        ids.add(h.id)
    gesamt = sum(h.gewicht for g in gruppen.values() for h in g.values())
    fordere(gesamt >= 10, "Zu wenig Gewicht")
    start = 0
    for netto, g in sorted(gruppen.items()):
        rest = {i: h.gewicht for i, h in g.items()}
        for d in range(1, 11):
            n = min(sum(rest.values()), max(0, gesamt*d//10-start))
            if n:
                for i, w in teile(n, rest).items():
                    if w:
                        yield d, replace(g[i], gewicht=w)
                        rest[i] -= w
                start += n
    fordere(start == gesamt, "Rangmasse")


def fallstudie(daten, anteil_bp=None):
    """Adapter für machbarkeit.studie aus #93. Ohne Annahme bleibt der Teilkorb unbekannt."""
    from machbarkeit.studie import Haushalt as Warenkorb
    from programmauftrag.r1.konten import anteil
    fordere(anteil_bp is None or type(anteil_bp) is int and 0 <= anteil_bp <= 10000, "Korbanteil")
    for d, h in dezile(daten):
        korb = h.teilkorb_cent
        if korb is None and anteil_bp is not None:
            korb = anteil(h.nahrung*100, anteil_bp)
        yield Warenkorb(f"{h.id}-D{d}", d, h.typ, h.gewicht, h.konsum*100, korb)


def warenpositionen(h, positionen, weit=False):
    """Prüft eine bereits fachlich codierte Aufstellung innerhalb des Nahrungsaggregats.

    Je Position (Kennung, Status, Cent). Fehlende Beträge verhindern die Zuordnung.
    Eine vollständige Liste ohne begünstigte Käufe ergibt dagegen null.
    """
    ids = set()
    summen = dict(erfasst=0, ausgeschlossen=0, unklar=0)
    fehlt = False
    for nr, status, cent in positionen:
        fordere(nr and nr not in ids and status in summen, "Warenzuordnung")
        ids.add(nr)
        if cent is None:
            fehlt = True
        else:
            fordere(type(cent) is int and cent >= 0, "Warenausgaben")
            summen[status] += cent
    rest = 100*h.nahrung-sum(summen.values())
    fordere(rest >= 0, "Positionen übersteigen Nahrungsbudget")
    teil = summen["erfasst"]+(summen["unklar"] if weit else 0)
    zugeordnet = None if rest or fehlt or not ids else teil
    return replace(h, teilkorb_cent=zugeordnet), dict(**summen, rest=rest, fehlt=fehlt)
