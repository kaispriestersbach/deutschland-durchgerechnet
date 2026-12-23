"""Synthetische Kernfamilien. Alle Ziele betreffen den Zustand vor einer Reform."""
import csv
from collections import defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from math import exp, fsum
from pathlib import Path

from ...programmauftrag.r2.abgleich.transfers import KDU
from ...programmauftrag.r2.kalibrierung.verteilung import PHF, rechnen as phf
from .regeln import Fall, Person, Paket, auszahlen, rechnen, sozial, fordere

ORT = Path(__file__).resolve().parent
# Millionen, Mikrozensus 2025. Drei und mehr nach Kindergeldstatistik geteilt. Paare nach Ehestatus.
MIT_KIND = {1: (1.048, 2.466, .583), 2: (.453, 2.456, .315), 3: (.122, .846, .083)}
PAARE, EHEN, MENSCHEN = 20.389, 17.124, 83.513
# Jahreszahlen Familienkasse, Tabellen 1.1 und 1.3. Differenz der Quellen als
# zusätzliche vierte Kinder, keine beobachtete Kreuztabelle.
KG = 17.565810
VOLL = sum((664220, 612826, 548386, 475466, 397707, 335684, 282990, 10926, 10553, 9765, 201508))/1e6
KINDER = KG-VOLL
# Stabile Summen über alle Python-Versionen. Selbst sehr kleine Änderungen
# der Startgewichte verschieben die Ranggrenzen bei extremen Einkommen.
VIER = KINDER-fsum(k*fsum(z) for k, z in MIT_KIND.items())
MIT_KIND[4] = tuple(x*VIER/fsum(MIT_KIND[3]) for x in MIT_KIND[3])
MIT_KIND[3] = tuple(x-y for x, y in zip(MIT_KIND[3], MIT_KIND[4]))
ALLEIN_VOLL = 10.422283-fsum(fsum(z) for z in MIT_KIND.values())
FAMILIEN = {(1, 0, False): MENSCHEN-KINDER-2*PAARE-fsum(v[0] for v in MIT_KIND.values()),
            (2, 0, True): EHEN-fsum(v[1] for v in MIT_KIND.values()),
            (2, 0, False): PAARE-EHEN-fsum(v[2] for v in MIT_KIND.values())}
for anzahl, werte in MIT_KIND.items():
    for (n, ehe), masse in zip(((1, False), (2, True), (2, False)), werte):
        FAMILIEN[n, anzahl, ehe] = masse
TYP = {(1, 0): "Allein", (2, 0): "Paar", (1, 1): "Alleinerziehend", (2, 1): "PaarMitKind"}
ZIELE = {"Arbeitnehmer Mio.": 42.061, "Selbständige Mio.": 3.664, "Minijobs Mio.": 4.19,
         "Lohnsumme Mrd. €": 2032.072, "Altersrenten Mio.": 19.087911,
         "Zahlbeträge Mrd. €": 19.087911*1195*12/1000, "BG Mio.": 2.825108,
         "davon mit Kindern Mio.": .909224, "Grundsicherung Alter Personen Mio.": .764,
         "Wohngeld Mio.": 1.3, "Kinderzuschlag Mrd. €": 3.27906,
         "Kindergeld nur Volljährige Mio.": ALLEIN_VOLL,
         "Kindergeld zusätzlich Volljährige Mio.": VOLL-ALLEIN_VOLL}


# EU-SILC 2025, Endergebnisse. Einkommen des Vorjahres. Näherung für Kernfamilien.
GRENZE = 17334
SILC = {"Personen unter 17.334 € Mio.": MENSCHEN*.161,
        "davon Minderjährige Mio.": KINDER*.160,
        "Personen unter 28.890 € Mio.": MENSCHEN*.5}


def lesen(datei):
    with (ORT.parents[1]/datei).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=";"))


def wert(s):
    x = s.strip("()")
    return 0 if x in ("/", "–") else int(x)


def reihe(i, b):
    """Deterministische, versetzt laufende Brüche im offenen Einheitsintervall."""
    z, v = 0., 1.
    while i:
        i, r = divmod(i, b)
        v /= b
        z += r*v
    return z


@dataclass(frozen=True)
class Profil:
    id: str
    fall: Fall
    w: float
    zelle: str
    einkommen: int
    essen: float
    konsum: float
    rang: int = -1
    spitze: bool = False

    @property
    def gruppe(self):
        return len(self.fall.erw), len(self.fall.alter), self.fall.ehe


def rahmen(n, k, ehe, i):
    # Mietstreuung um BA-Beispiele. Weder Wohnausgabe noch Strom pauschal als KdU.
    miete = KDU.get((n, k), 820+max(0, k-3)*145+(193 if k == 4 and n == 2 else 0))
    stufe = 1+int(7*reihe(i, 13))
    warm = round(miete*(.83+.60*reihe(i, 13))*100)
    alter = tuple(sorted(int(18*((reihe(i, 17)+.21*j) % 1)) for j in range(k)))
    betreuung = (780000 if reihe(i, 19) < .08 else 180000) if reihe(i, 23) < .55 else 0
    return Fall((Person(),)*n, alter, ehe, warm, betreuung=betreuung, stufe=stufe,
                vorschuss=n == 1 and k > 0 and reihe(i, 29) < .38,
                wohnung=n == 2 or k > 0 or reihe(i, 31) > .27, karenz=reihe(i, 37) < .3)


def rollen(f, i, netto, zeile):
    """EVS-Mittel als Ausgangspunkt für unterschiedliche Erwerbskonstellationen."""
    n, k = len(f.erw), len(f.alter)
    q = reihe(i, 3)
    # Jährliche Bruttobeträge. Vermögenseinnahmen enthalten u.a. Mietwerte.
    kap = 0
    if reihe(i, 41) < .32:
        kap = round(max(0, wert(zeile["Vermoegenseinkommen"]))*12*1.25*.24/.32)
    rest = max(0, netto-3060*k-kap)
    rentenquote = 0 if k else min(.82, 1.25*wert(zeile["Oeffentlich"])/wert(zeile["Brutto"]))
    arbeit = wert(zeile["Erwerb"])/max(1, wert(zeile["Brutto"]))
    u, v = reihe(i, 5), reihe(i, 7)
    a = [Person(kapital=round(100*kap/n)) for _ in range(n)]
    if q < rentenquote:
        rentner = n if n == 1 or u < .79 else 1
        betrag = min(30500*rentner, rest*(.70+.39*v))
        anteile = [1] if rentner == 1 else [.5+.33*reihe(i, 11), .5-.33*reihe(i, 11)]
        for j, anteil in enumerate(anteile):
            a[j] = replace(a[j], rente=round(100*max(850, min(39000, betrag*anteil))))
        if rentner < n:
            a[1] = replace(a[1], lohn=round(100*max(4200, rest*.66)))
        elif reihe(i, 43) < .11:
            a[0] = replace(a[0], lohn=round(100*(4500 if v < .7 else 15000)))
        sonst = max(0, rest-.86*sum(t.rente/100 for t in a)-sum(t.lohn/100 for t in a)) if rest > 14500*n else 0
        return replace(f, erw=tuple(a), sonst=round(sonst*100))
    kein = max(0, (1-arbeit)*(.9-rest/(27000*n)))
    if (q-rentenquote)/(1-rentenquote) < kein:
        # Ohne Erwerb. Sonstige Einkünfte vor neu bestimmter Grundsicherung.
        return replace(f, sonst=round(100*min(rest, rest*max(0, 1.6*v-.45))))
    lohn = rest*(1.12+min(.52, rest/(100000*n)))*(.83+.34*v)
    if n == 1:
        aufteilung = [lohn]
        if u < .23 and rest < 17500:
            aufteilung = [3000+3600*v]
    elif u < (.33 if k else .19):
        aufteilung = [lohn, 0]
    elif u < (.49 if k else .35):
        mini = min(lohn/2, 3500+3100*v)
        aufteilung = [lohn-mini, mini]
    else:
        zweiter = lohn*(.19+.31*reihe(i, 11))
        aufteilung = [lohn-zweiter, zweiter]
    for j, betrag in enumerate(aufteilung):
        if j == 0 and reihe(i, 47) < .12 and betrag > 7500:
            a[j] = replace(a[j], gewinn=round(betrag*100))
        else:
            a[j] = replace(a[j], lohn=round(betrag*100),
                           ausbildung=0 < betrag < 7800 and reihe(i, 53) < .25)
    sonst = min(4000*k, 3500) if n == 1 and k and not f.vorschuss else 0
    return replace(f, erw=tuple(a), sonst=100*sonst)


def spitzen(index=1.25):
    """Ersatz am oberen Rand, nach Faktor und Klasse der Steuerstatistik 2018."""
    for r in lesen("programmauftrag/r2/kalibrierung/steuer.csv"):
        n, ab, zahl = int(r["Faktor"]), int(r["Ab"]), int(r["Fälle"])
        if ab < (125000 if n == 1 else 200000):
            continue
        ziel = round(int(r["ZVE_Tausend"])*100000*index/zahl)
        # Zurechnung der Sonderausgaben, keine zweite Hochrechnung der Fallzahlen.
        for j, (typ, anteil) in enumerate((("lohn", .44), ("gewinn", .46), ("gemischt", .10))):
            for k, anteil_k in enumerate((.95, .03, .02) if n == 1 else (.56, .20, .24)):
                f = Fall((Person(),)*n, (8, 12)[:k], n == 2, 125000)
                def besetzung(x):
                    teil = min(x//3, 7200000) if n == 2 else 0
                    a = Person(lohn=x-teil) if typ == "lohn" else Person(gewinn=x-teil)
                    if typ == "gemischt":
                        a = replace(a, kapital=x//3)
                    return (a, Person(lohn=teil)) if n == 2 else (a,)
                x = ziel
                for _ in range(8):
                    personen = besetzung(x)
                    x = ziel+sum(3600+sozial(a, k, "", "")[1]+(123000 if a.lohn else 0)
                                 for a in personen)+(426000+24000*(k-1) if n == 1 and k else 0)
                fall = replace(f, erw=besetzung(x))
                yield Profil(f"S{n}-{ab}-{j}-{k}", fall, zahl/1e6*anteil*anteil_k, "Steuerstatistik",
                             ziel, 4800*n+1200*k, 53000*n, spitze=True)


def zellen(stufen=36, *, summieren=fsum):
    kinder = defaultdict(float)
    for r in lesen("bevoelkerung/kinder.csv"):
        kinder[r["Typ"], r["Ab"], min(3, int(r["Kinder"][0]))] += wert(r["Tausend"])
    zeilen = lesen("bevoelkerung/zellen.csv")
    i = 0
    for (n, k, ehe), masse in FAMILIEN.items():
        typ = TYP[n, int(k > 0)]
        gruppe = [r for r in zeilen if r["Typ"] == typ and wert(r["Tausend"])]
        for r in gruppe:
            a = wert(r["Ab"])
            # Ein Anteil des Elterngewichts hält auch nicht ausgewiesene Kinderzellen offen.
            w = wert(r["Tausend"])
            if k:
                w = .85*kinder[typ, r["Ab"], min(3, k)]+.15*w*masse/summieren(
                    v for (nn, kk, e), v in FAMILIEN.items() if nn == n and kk and e == ehe)
            umfang = stufen*(6 if n == 1 and not k else 3 if n == 2 and not k and ehe else 1)
            for _ in range(umfang):
                i += 1
                m = wert(r["Netto"])
                if a == 5000:
                    m = 5000+(m-5000)*2*reihe(i, 2)
                else:
                    b = next(x for x in (900, 1300, 1500, 2000, 2600, 3600, 5000) if x > a)
                    m += min(m-a, b-m)*(2*reihe(i, 2)-1)
                f = rollen(rahmen(n, k, ehe, i), i, m*12*1.25, r)
                # Ein weiterer Anspruch bei Eltern außerhalb der Rentenphase.
                if (not any(a.rente for a in f.erw) and f.brutto > 1600000
                        and (not k or max(f.alter) >= 10)
                        and reihe(i, 61) < (.29 if k else .13)):
                    f = replace(f, volljaehrig=1)
                # Oberen Rand ersetzen, keine zusätzlichen Fälle darüber anfügen.
                basis = sum(t.lohn+t.gewinn-sozial(t, k, "", "")[1] for t in f.erw)
                if basis >= (25000000 if ehe else 15625000):
                    continue
                yield Profil(f"E{i}", f, w/umfang, r["Typ"]+r["Ab"], round(m*1200*1.25),
                             wert(r["Nahrung"])*12, wert(r["Konsum"])*12*1.25)


def liquide(daten):
    # PHF 2021. Finanzwerte als Näherung für einsetzbares Geld. Niedrige und
    # hohe Vermögen auch innerhalb desselben Bruttoranges zulassen.
    verm, brutto, matrix = phf("mittel")
    kum = 0
    ges = sum(h.w for h in daten)
    for i, h in enumerate(sorted(daten, key=lambda x: (x.fall.brutto, x.id)), 1):
        q = 100*(kum+h.w/2)/ges
        kum += h.w
        j = next(j for j, x in enumerate(brutto) if x.bis >= q)
        ziel = reihe(i, 59)*brutto[j].masse
        for z, row in zip(verm, matrix):
            ziel -= row[j]
            if ziel <= 0:
                break
        g = PHF[z.gruppe]
        geld = round(g["Finanzwert"]*g["Finanzquote"])
        # Bei fehlendem laufenden Einkommen und hohem Bestand ist die Entnahme
        # kein Einkommen. Existenzsicherung nur bei hinreichend niedrigem Bestand.
        yield replace(h, fall=replace(h.fall, geld=geld), rang=z.gruppe)


# Ein gemeinsamer latenter Antragsrang für alle vier Leistungen und beide Zustände.
def schwellen(ansprueche, modus="standard"):
    if modus == "voll":
        return tuple(float(x > 0) for x in ansprueche)
    bg, gs, wg, kiz = ansprueche
    def quote(x, basis, bonus):
        return basis+bonus*min(1., x/600000) if x else 0.
    gemeinsam = quote(wg+kiz, .45, .35)
    return (quote(bg, .60, .40), quote(gs, .45, .45),
            gemeinsam if wg else 0., gemeinsam if kiz else 0.)


@lru_cache(None)
def referenz(f):
    return rechnen(f, Paket())


def lage(f, tiefe=False):
    rechnung = referenz(f)
    q = schwellen(rechnung[1])
    schwelle = max(q)
    fordere(len(set(q)-{0.}) <= 1, "Getrennte Antragsränge im Ausgangsrecht")
    ergebnis = [0.]*(5 if tiefe else 3)
    k = len(f.alter)
    n = len(f.erw)+k
    for anteil, bezug in ((schwelle, tuple(bool(v) for v in q)), (1-schwelle, (False,)*4)):
        netto = f.brutto+sum(auszahlen(f, Paket(), rechnung, bezug)[0])
        if netto < round(GRENZE*100*f.skala):
            ergebnis[0] += n*anteil
            ergebnis[1] += k*anteil
        if netto < round(GRENZE*100*f.skala/.6):
            ergebnis[2] += n*anteil
        if tiefe:
            # Bedingter Median der Menschen unter der Schwelle (gesamt bzw. Kinder).
            ergebnis[3] += n*anteil*(netto < round(GRENZE*100*f.skala*.783))
            ergebnis[4] += k*anteil*(netto < round(GRENZE*100*f.skala*.808))
    return tuple(ergebnis)


def momente(h, silc=True, tiefe=False):
    f = h.fall
    lohn = sum(a.lohn for a in f.erw)
    netto = sum(a.rente-sozial(replace(a, lohn=0), 0, "", "")[0] for a in f.erw if a.rente)
    hilfen = referenz(f)[1]
    bg, gs, wg, kiz = schwellen(hilfen)
    return (sum(a.lohn > 0 for a in f.erw), sum(a.gewinn > 0 for a in f.erw),
            sum(0 < a.lohn <= 667200 for a in f.erw), lohn/1e5,
            sum(a.rente > 0 for a in f.erw), netto/1e5, bg, bg*bool(f.alter),
            gs*len(f.erw), wg, kiz*hilfen[3]/1e5,
            f.volljaehrig*int(not f.alter), f.volljaehrig*int(bool(f.alter))) + (lage(f, tiefe) if silc else ())


def normieren(daten, rest):
    summen = defaultdict(float)
    for h in daten:
        if not h.spitze:
            summen[h.gruppe] += h.w
    return [h if h.spitze else replace(h, w=h.w*rest[h.gruppe]/summen[h.gruppe]) for h in daten]


def anpassen(daten, rest, silc, tiefe, *, summieren=fsum):
    """Entropieprojektion auf feste Familienzahlen und lineare Ausgangsmomente."""
    ziele = {**ZIELE, **(SILC if silc else {})}
    if tiefe:
        fordere(silc, "Armutslücke setzt die Grenze voraus")
        ziele.update(luecke=MENSCHEN*.161/2, luecke_kind=KINDER*.160/2)
    x = [momente(h, silc, tiefe) for h in daten]
    spalten = list(zip(*x))
    w = [h.w for h in daten]
    indizes = defaultdict(list)
    for i, h in enumerate(daten):
        if not h.spitze:
            indizes[h.gruppe].append(i)
    for durchgang in range(400):
        for spalte, ziel in zip(spalten, ziele.values()):
            ist = summieren(a*b for a, b in zip(w, spalte))
            if abs(ist-ziel) < 1e-10:
                continue
            nenner = summieren(w[i]*spalte[i]**2 for ids in indizes.values() for i in ids)
            schritt = (ziel-ist)/nenner
            for ids in indizes.values():
                for i in ids:
                    w[i] *= exp(min(2, max(-2, schritt*spalte[i])))
        for key, ids in indizes.items():
            faktor = rest[key]/summieren(w[i] for i in ids)
            for i in ids:
                w[i] *= faktor
        fehler = max(abs(summieren(a*b for a, b in zip(w, g))/z-1)
                     for g, z in zip(spalten, ziele.values()))
        if fehler < 1e-8:
            return [replace(h, w=v) for h, v in zip(daten, w)]
    raise ValueError(f"Kalibrierung ohne Konvergenz {fehler:g}")


@lru_cache(None)
def bestand(stufen=36, kalibriert=True, silc=True, tiefe=False, *, summieren=fsum):
    spitze = list(spitzen())
    rest = dict(FAMILIEN)
    for h in spitze:
        rest[h.gruppe] -= h.w
    daten = list(liquide(normieren(list(zellen(stufen, summieren=summieren))+spitze, rest)))
    if kalibriert:
        daten = anpassen(daten, rest, silc, tiefe, summieren=summieren)
    fordere(len(set(h.id for h in daten)) == len(daten) and min(h.w for h in daten) > 0, "Gewichte")
    return tuple(daten)
