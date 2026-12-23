"""Synthetische Steuer- und Familiengemeinschaften. Kein Zugriff auf Mikrodaten."""
import csv
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ORT = Path(__file__).resolve().parent
TYPEN = ("Single", "Eineltern12", "Eineltern3", "Paar", "Familie12", "Familie3")
DEZILE = tuple(f"D{i}" for i in range(1, 11))


def lesen(pfad):
    with (ORT / pfad).open(encoding="utf-8-sig", newline="") as datei:
        return list(csv.DictReader(datei, delimiter=";"))


def pruefe(ok, text):
    if not ok:
        raise ValueError(text)


PAKETE = {r["Partei"]: r for r in lesen("impulse.csv")}
QUELLE = {(r["Partei"], r["Gruppe"]): tuple(int(r[k]) for k in ("Netto", "statisch", "angepasst"))
          for r in lesen("gruppen.csv")}
pruefe(len(PAKETE) == 7 and len(QUELLE) == 119 and
       set(QUELLE) == {(p, t) for p in PAKETE for t in (*TYPEN, *DEZILE, "Gesamt")} and
       all(QUELLE[p, t][0] == QUELLE["afd", t][0] for p, t in QUELLE), "Eingaben")
RENTEN = 19.087911  # Mio. Altersrenten, 31.12.2025


def gewichte():
    # Summenbedingung durch Einsetzen der letzten Gruppe. Anpassung an acht
    # gerundete Momente ohne Verhalten. Die zweite Spalte mit Verhalten bleibt frei.
    zeilen = [[QUELLE[p, t][k] for t in (*TYPEN, "Gesamt")]
              for k, parteien in ((0, ["afd"]), (1, PAKETE)) for p in parteien]
    x = [[v-r[-2] for v in r[:-2]+r[-1:]] for r in zeilen]
    a = [[sum(r[i]*r[j] for r in x) for j in range(6)] for i in range(5)]
    for i in range(5):
        h = max(range(i, 5), key=lambda j: abs(a[j][i]))
        a[h], a[i] = a[i], a[h]
        pruefe(abs(a[i][i]) > 1e-8, "Singuläre Kalibrierung")
        a[i] = [z/a[i][i] for z in a[i]]
        for j in range(5):
            if j != i:
                a[j] = [v-a[j][i]*b for v, b in zip(a[j], a[i])]
    w = [r[-1] for r in a]
    w.append(1-sum(w))
    pruefe(min(w) > 0, "Negative Gruppengewichte")
    # Aus den großen Budgetimpulsen / Erwachsenenpauschalen (ifo Tab. 1).
    erwachsene = sum(betrag*1000/kopf for betrag, kopf in
                     ((96.7, 1426), (141.7, 2090), (154.6, 2279), (198.7, 2931))) / 4
    anzahl = erwachsene / (1 + sum(w[3:]))
    return dict(zip(TYPEN, (v*anzahl for v in w)))  # Mio. Einheiten


def typ(r):
    if r["Typ"] in ("Allein", "Paar"):
        return "Single" if r["Typ"] == "Allein" else "Paar"
    return "Eineltern" if r["Typ"] == "Alleinerziehend" else "Familie"


def struktur():
    # EVS-Gruppen einmal nutzen. Keine Vervielfachung nach Vermögensannahmen.
    zellen = [r for r in lesen("../bevoelkerung/zellen.csv")
              if r["Tausend"] != "/" and r["Typ"] != "Sonstige"]
    kinder = defaultdict(dict)
    for r in lesen("../bevoelkerung/kinder.csv"):
        n = r["Tausend"].strip("()")
        if n.isdigit() and int(n):
            kinder[r["Typ"], r["Ab"]][int(r["Kinder"][0])] = int(n)
    for r in zellen:
        t = typ(r)
        if t in TYPEN:
            yield r, t, 0, int(r["Tausend"].strip("()"))
            continue
        k = kinder[r["Typ"], r["Ab"]]
        if not k:
            # Bei vollständig fehlenden Kinderzahlen die nächste besetzte Zelle.
            k = min(((abs(int(a)-int(r["Ab"])), z) for (f, a), z in kinder.items()
                     if f == r["Typ"] and z), key=lambda v: v[0])[1]
        for n, anteil in k.items():
            yield r, t+("12" if n < 3 else "3"), n, int(r["Tausend"].strip("()"))*anteil/sum(k.values())


def faktoren(r, stufen, breite):
    # Symmetrische Klassen mit identischem Mittel. Die offene Oberklasse
    # hat eine rechtssteile Verteilung, deren diskrete Werte auf das Mittel normiert sind.
    start = int(r["Ab"])
    m = int(r["Netto"].strip("()"))
    u = [(j+0.5)/stufen for j in range(stufen)]
    if start == 5000:
        q = [(1-z)**(-0.5) for z in u]
        basis = [start+(m-start)*(x-1)/(sum(q)/stufen-1) for x in q]
    else:
        ende = next(g for g in (900, 1300, 1500, 2000, 2600, 3600, 5000) if g > start)
        basis = [m+(2*z-1)*min(m-start, ende-m) for z in u]
    return [1+breite*(x/m-1) for x in basis]


def mittel(hh, feld, person=False):
    return sum(h[feld]*h["w"]*(h["personen"] if person else 1) for h in hh) / sum(
        h["w"]*(h["personen"] if person else 1) for h in hh)


def quantil(werte, q):
    # Paare (Wert, Gewicht)
    ziel = sum(w for _, w in werte)*q
    for v, w in sorted(werte):
        ziel -= w
        if ziel <= 1e-9:
            return v
    raise ValueError("Leere Verteilung")


def dezile(hh):
    # Zehntel der Personen nach ursprünglichem Äquivalenzeinkommen.
    # An der Grenze teilen sich identische Einkommen alle Ranganteile.
    block = defaultdict(list)
    for h in hh:
        block[round(h["netto"]/h["skala"], 6)].append(h)
    zehntel = sum(h["w"]*h["personen"] for h in hh)/10
    a = 0
    for x, gruppe in sorted(block.items()):
        b = a + sum(h["w"]*h["personen"] for h in gruppe)/zehntel
        for h in gruppe:
            for j, d in enumerate(DEZILE):
                teil = min(b, j+1)-max(a, j)
                if teil > 1e-10:
                    yield dict(h, d=d, w=h["w"]*teil/(b-a))
        a = b


@lru_cache(None)
def population(stufen=15, breite=1.0, kind=0.3):
    pruefe(stufen >= 1 and 0 <= breite <= 1 and 0.3 <= kind <= 0.5, "Verteilung")
    hh = []
    ziel = gewichte()
    for r, t, n, masse in struktur():
        erw = 1 if t in TYPEN[:3] else 2
        for f in faktoren(r, stufen, breite):
            def monat(k):
                return float(r[k].strip("()"))
            hh.append(dict(typ=t, erw=erw, kinder=n, personen=erw+n, skala=1+(erw-1)*0.5+n*kind,
                           w=masse/stufen, netto=12*monat("Netto")*f, brutto=12*monat("Brutto")*f,
                           transfer=monat("Oeffentlich")/monat("Brutto"),
                           essen=12*monat("Nahrung")*(f**0.4), konsum=12*monat("Konsum")*(f**0.7),
                           wohnen=12*monat("Wohnen")*(f**0.4), gruppe=r["Ab"]))
    for t in TYPEN:
        g = [h for h in hh if h["typ"] == t]
        norm = ziel[t]/sum(h["w"] for h in g)
        faktor = QUELLE["afd", t][0]/mittel(g, "netto")
        for h in g:
            h["w"] *= norm
            h["netto"] *= faktor
    # EVS 2023 Feinanschreibung, Mittel für Nahrungsmittel. Gemeinsame Skala
    # im Modell, keine Behauptung über die tatsächliche Kreuzverteilung.
    preis = 12*333.77/mittel(hh, "essen")
    for h in hh:
        for k in ("essen", "konsum", "wohnen"):
            h[k] *= preis
    # Altersrenten nur unter Einheiten ohne Kinder. Den Anteil der Fälle
    # mit Rente per Bisektion bestimmen. Ein Paar bezieht hier zwei Renten.
    links, rechts = 0., 10.
    for _ in range(50):
        x = (links+rechts)/2
        n = sum(h["w"]*h["erw"]*min(1., x*h["transfer"]) for h in hh if not h["kinder"])
        if n < RENTEN:
            links = x
        else:
            rechts = x
    faelle = []
    for h in hh:
        anteil = min(1., x*h["transfer"]) if not h["kinder"] else 0.
        for w, zahl in ((anteil, h["erw"]), (1-anteil, 0)):
            if w > 0:
                faelle.append(dict(h, w=h["w"]*w, renten=zahl))
    hh = list(dezile(faelle))
    pruefe(abs(sum(h["renten"]*h["w"] for h in hh)-RENTEN) < 1e-8, "Rentenbestand")
    for h in hh:
        h["rang"] = int(h["d"][1:])
        h["lohngewicht"] = (0. if h["renten"] else min(1, h["netto"]/20000)
                            * max(.10, 1.1-h["rang"]/10)*(1-min(1, h["transfer"])))
        h["rentenwert"] = h["renten"]*min(2., h["netto"]/h["erw"]/20000)
        h["energie"] = 0.5*h["wohnen"] + 0.5*h["konsum"]
        h["sozial"] = h["personen"]*(2 if h["rang"] <= 4 else 1 if h["rang"] <= 8 else 0)
    return hh


@lru_cache(None)
def steuerimpuls(p, spalte, breite=1., kind=.3, strukturmodell="beide"):
    # Typen als bindende Ränder. Die ursprünglichen Dezile ergeben in
    # unserer Bevölkerung eine andere Gesamtsumme.
    pruefe(p in PAKETE and spalte in (1, 2) and strukturmodell in ("beide", "gradient", "typ"),
           "Steuerprofil")
    hh = population(15, breite, kind)
    w, netto = ([h[k] for h in hh] for k in ("w", "netto"))
    y = [QUELLE[p, h["d"]][spalte] if strukturmodell != "typ" else 0. for h in hh]
    r = defaultdict(list)
    for i, h in enumerate(hh):
        r[h["typ"]].append(i)
        r[h["d"]].append(i)
    ziele = {t: QUELLE[p, t][spalte] for t in TYPEN}
    masse = {t: sum(w[i] for i in ids) for t, ids in r.items()}
    if strukturmodell == "beide":
        differenz = sum(w[i]*(ziele[h["typ"]]-y[i]) for i, h in enumerate(hh))
        satz = differenz/sum(v*g for v, g in zip(netto, w))
        for d in DEZILE:
            ziele[d] = QUELLE[p, d][spalte]+satz*sum(netto[i]*w[i] for i in r[d])/masse[d]
    for _ in range(120):
        fehler = 0.
        for t, ziel in ziele.items():
            ids = r[t]
            korrektur = ziel-sum(w[i]*y[i] for i in ids)/masse[t]
            fehler = max(fehler, abs(korrektur))
            for i in ids:
                y[i] = max(-netto[i], y[i]+korrektur)
        if fehler < 1e-8:
            return tuple(y)
    raise ValueError("Keine gemeinsame Verteilung der Steuerimpulse")
