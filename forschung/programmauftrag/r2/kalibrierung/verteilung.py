"""Diskrete PHF-Ränder und entropieminimierende Verknüpfung in Euro."""
import csv
from dataclasses import dataclass
from math import exp, fsum
from pathlib import Path

from ...r1.konten import fordere

ORT = Path(__file__).resolve().parent


def lesen(name):
    with (ORT / (name+".csv")).open(encoding="utf-8") as f:
        return [{k: int(v) for k, v in z.items()} for z in csv.DictReader(f, delimiter=";")]


PHF, EVS = lesen("phf"), lesen("evs")
GRENZEN = [0]+[z["Bis"] for z in PHF]
ANTEILE = [(b-a)/100 for a, b in zip(GRENZEN, GRENZEN[1:])]
SCHWELLEN = lesen("schwellen")
# Mittel innerhalb 99–99,9 / 99,9–99,99 / 99,99–100. Keine Beobachtungen.
SPITZEN = {"flach": (3500000, 5000000, 8000000),
           "mittel": (4000000, 12000000, 50000000),
           "konzentriert": (3000000, 35000000, 200000000)}


@dataclass(frozen=True)
class Punkt:
    von: float
    bis: float
    gruppe: int
    euro: float

    @property
    def masse(self):
        return (self.bis-self.von)/100


def rand(feld, spitze="mittel"):
    """Intervallrepräsentanten innerhalb der veröffentlichten Quantilgrenzen."""
    fordere(feld in ("Brutto", "Nettovermögen") and spitze in SPITZEN, "Rand")
    grenzen = {z["Rang"]: z[feld] for z in SCHWELLEN}
    werte = []
    for g, ziel in enumerate(PHF):
        a, b = GRENZEN[g:g+2]
        punkte = [a]+[q for q in grenzen if a < q < b]+[b]
        if a == 0:
            rest = [(grenzen[k]+grenzen[l])/2 for k, l in [(5, 10), (10, 20)]]
            x = [4*ziel[feld]-rest[0]-2*rest[1]]+rest
        elif b == 100:
            punkte = [90, 95, 99, 99.9, 99.99, 100]
            oben = SPITZEN[spitze] if feld == "Nettovermögen" else (350000, 800000, 2000000)
            p = (grenzen[90]+grenzen[95])/2
            q = (10*ziel[feld]-5*p-.9*oben[0]-.09*oben[1]-.01*oben[2])/4
            x = [p, q, *oben]
        else:
            paare = list(zip(punkte, punkte[1:]))
            tief = sum((l-k)*grenzen[k] for k, l in paare)/(b-a)
            hoch = sum((l-k)*grenzen[l] for k, l in paare)/(b-a)
            anteil = (ziel[feld]-tief)/(hoch-tief)
            x = [grenzen[k]+anteil*(grenzen[l]-grenzen[k]) for k, l in paare]
        for lo, hi, wert in zip(punkte, punkte[1:], x):
            fordere(grenzen.get(lo, -float("inf")) <= wert <= grenzen.get(hi, float("inf"))
                    and (not werte or wert > werte[-1].euro), "Unplausibler Rang "+feld)
            werte.append(Punkt(lo, hi, g, wert))
    return werte


def zielwerte(eigen, quer):
    # Die veröffentlichten Mittel liefern leicht verschiedene Gesamtwerte.
    def mittel(k):
        return fsum(w*z[k] for w, z in zip(ANTEILE, PHF))
    faktor = mittel(eigen)/mittel(quer)
    return [z[quer]*faktor for z in PHF]


def kippen(zeilen, gewichte, x, ziel):
    """Gemeinsamer exponentieller Faktor für das Gruppenmittel, feste Zeilensummen."""
    def versuch(beta):
        log = [beta*(v-ziel) for v in x]
        maximum = max(log)
        faktor = [exp(t-maximum) for t in log]
        neu, mittel, varianz = [], 0., 0.
        for zeile, w in zip(zeilen, gewichte):
            roh = [a*b for a, b in zip(zeile, faktor)]
            summe = fsum(roh)
            fordere(summe > 0, "Leere Stützmenge")
            p = [a/summe for a in roh]
            mu = fsum(a*b for a, b in zip(p, x))
            mittel += w*mu
            varianz += w*fsum(a*(b-mu)**2 for a, b in zip(p, x))
            neu.append([a*w for a in p])
        return neu, mittel-ziel*sum(gewichte), varianz

    beta = 0.
    for _ in range(80):
        neu, fehler, ableitung = versuch(beta)
        if abs(fehler) < 1e-6:
            return neu
        fordere(ableitung > 0, "Unerreichbares Mittel")
        schritt = fehler/ableitung
        # Schritt im Exponenten begrenzen, besonders bei hohen Betriebswerten.
        beta -= max(-4/max(x), min(4/max(x), schritt))
    raise ValueError("Keine Konvergenz der Mittelwertanpassung")


def projektion(matrix, randpunkte, andere, ziel):
    neu = []
    for g, mu in enumerate(ziel):
        ids = [i for i, z in enumerate(randpunkte) if z.gruppe == g]
        neu += kippen([matrix[i] for i in ids], [randpunkte[i].masse for i in ids],
                      [z.euro for z in andere], mu)
    return neu


def transponiere(matrix):
    return list(zip(*matrix))


def nachprobe(v, e, matrix, grenze):
    """Ex-post-Stress mit 60,4 % für das oberste Zehntel (DWA 2021, April 2025).

    Nur hier bleibt das Vermögen der unteren 90 % fest und der Gesamtwert
    steigt. Einkommen und bedingte Häufigkeiten werden nicht neu geschätzt.
    """
    fordere(grenze in (99.9, 99.999), "Grenze der Nachprobe")
    unten = fsum(x.masse*x.euro for x in v if x.bis <= 90)
    gesamt = fsum(x.masse*x.euro for x in v)
    zusatz = (unten/(1-.604)-gesamt)/((100-grenze)/100)
    neu, zeilen = [], []
    for x, row in zip(v, matrix):
        kanten = [x.von, grenze, x.bis] if x.von < grenze < x.bis else [x.von, x.bis]
        for a, b in zip(kanten, kanten[1:]):
            punkt = Punkt(a, b, x.gruppe, x.euro+(zusatz if a >= grenze else 0))
            neu.append(punkt)
            zeilen.append([w*punkt.masse/x.masse for w in row])
    return neu, e, zeilen


def pruefwerte(matrix, randpunkte, andere):
    for g, anteil in enumerate(ANTEILE):
        werte = [fsum(row[j] for row, z in zip(matrix, randpunkte) if z.gruppe == g)
                 for j in range(len(andere))]
        mittel = fsum(w*p.euro for w, p in zip(werte, andere))/anteil
        median = next(p.euro for j, p in enumerate(andere) if fsum(werte[:j+1]) >= anteil/2)
        yield mittel, median


def rechnen(spitze="mittel", bindung="beidseitig"):
    """Zeilen nach Vermögen, Spalten nach Brutto. Keine Zufallsziehung."""
    v, e = rand("Nettovermögen", spitze), rand("Brutto")
    mz = zielwerte("Brutto", "Brutto_nach_Vermögen")
    ms = zielwerte("Nettovermögen", "Vermögen_nach_Brutto")
    matrix = [[z.masse*s.masse for s in e] for z in v]
    if bindung == "unabhängig":
        return v, e, matrix
    fordere(bindung in ("beidseitig", "einseitig"), "Unbekannte Verknüpfung")
    for _ in range(500):
        matrix = projektion(matrix, v, e, mz)
        if bindung == "beidseitig":
            matrix = transponiere(projektion(transponiere(matrix), e, v, ms))
        else:
            summen = list(map(fsum, transponiere(matrix)))
            matrix = [[w*p.masse/s for w, p, s in zip(row, e, summen)] for row in matrix]
        fehler = max(abs(fsum(row)-p.masse) for row, p in zip(matrix, v))
        abstand = max(abs(a-b) for (a, _), b in zip(pruefwerte(matrix, v, e), mz))
        if fehler < 1e-11 and abstand < .01:
            return v, e, matrix
    raise ValueError("Keine gemeinsame Verteilung gefunden")
