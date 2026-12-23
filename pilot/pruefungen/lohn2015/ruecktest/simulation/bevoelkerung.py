"""Veröffentlichte Randverteilungen und Übergangsmatrizen auf Kunstpersonen übertragen."""
import argparse
import csv
from bisect import bisect_right
from dataclasses import asdict, replace
from itertools import accumulate
import json
from math import exp, fsum
from pathlib import Path
from random import Random
from statistics import mean, pstdev

from . import reaktionen as r
from .modell import FORMEN, Mobilitaet, panel, zuteilung

DATEN = Path(__file__).with_name("bevoelkerung.json")
LERNEN = range(3001, 3009)
STARTS = range(2015, 2031)


def loese(a, b):
    """Gauss-Jordan mit Zeilentausch für das kleine Momentensystem."""
    m = [list(row) + [v] for row, v in zip(a, b)]
    for i in range(len(b)):
        k = max(range(i, len(b)), key=lambda t: abs(m[t][i]))
        m[i], m[k] = m[k], m[i]
        if abs(m[i][i]) < 1e-12:
            raise ValueError("Momente nicht unabhängig")
        m[i] = [v / m[i][i] for v in m[i]]
        for k in range(len(b)):
            if k != i:
                m[k] = [x - m[k][i]*y for x, y in zip(m[k], m[i])]
    return [row[-1] for row in m]


def verteilung(ziele, mini, unten, wochen, grenze=300):
    """Maximale Entropie auf einem Gitter aus Cent und Monatsstunden."""
    ziel = ziele["mini" if mini else "sv"]
    voll, teil, _ = ziele["anteile"]
    def merkmale(w, h):
        x = (w/100 - ziel["lohn"][0])/ziel["lohn"][1]
        y = (h/wochen - ziel["stunden"][0])/ziel["stunden"][1]
        return (x, x*x-1, y, y*y-1) + (() if mini else (int(h/wochen < 30)-teil/(voll+teil),))
    saetze = range(grenze, 850, 5) if unten else range(850, 1000, 5)
    paare = [(w, h) for w in saetze for h in range(12, 211, 2)
             if (w*h <= 45000) == mini and (not mini or h < 130)]
    zeilen = [merkmale(*p) for p in paare]
    spalten = list(zip(*zeilen))
    lam = [0.] * len(spalten)
    for _ in range(45):
        eta = [sum(a*b for a, b in zip(lam, z)) for z in zeilen]
        top = max(eta)
        roh = [exp(x-top) for x in eta]
        norm = fsum(roh)
        p = [v/norm for v in roh]
        mom = [sum(x*y for x, y in zip(c, p)) for c in spalten]
        if max(map(abs, mom)) < 1e-8:
            return paare, list(accumulate(p))
        kov = [[sum(x*y*t for x, y, t in zip(a, b, p)) - u*v
                for a, u in zip(spalten, mom)] for b, v in zip(spalten, mom)]
        schritt = loese(kov, mom)
        faktor = max(1., max(map(abs, schritt)))
        lam = [x-y/faktor for x, y in zip(lam, schritt)]
    raise ValueError("Gitter passt nicht zu den Randwerten")


def ziehe(n, ziele, mini, unten, wochen, grenze):
    paare, cdf = verteilung(ziele, mini, unten, wochen, grenze)
    # Geschichtete Ziehungen. Auswahl nur nach den vorgegebenen Momenten.
    rng = Random(f"ziehe/{mini}/{unten}/{n}")
    ziel = ziele["mini" if mini else "sv"]
    def fehler(jobs):
        w, h = zip(*jobs)
        voll, teil, _ = ziele["anteile"]
        s = 0 if mini else (sum(x < 30*wochen for x in h)-n*teil/(voll+teil))**2
        for werte, k, f in [(w, "lohn", 100), (h, "stunden", wochen)]:
            mu, sd = ziel[k]
            m = sum(werte)/n
            streuung = (sum(x*x for x in werte)/n-m*m)**.5
            s += ((m/f-mu)/sd)**2*1000 + ((streuung/f-sd)/sd)**2*1000
        return s
    def stichprobe():
        return [paare[bisect_right(cdf, (i+rng.random())/n)] for i in range(n)]
    return min((stichprobe() for _ in range(256)), key=fehler)


def aufbau(personen, daten, grenze=300):
    """IDs und Nebenjobs behalten. Feste Vergleichsgruppe, keine Bevölkerungsgewichte."""
    neu = {}
    for unten, name in [(True, "unter"), (False, "nah")]:
        gruppe = [p for p in personen if (zuteilung(p)[0] == "betroffen") == unten]
        z = daten[name]
        n = len(gruppe)
        kurz = round(n*z["anteile"][2]/sum(z["anteile"]))
        paare = []
        for mini, anzahl in [(True, kurz), (False, n-kurz)]:
            for w, h in ziehe(anzahl, z, mini, unten, daten["wochen"], grenze):
                form = "kurz" if mini else ("teil" if h < 30*daten["wochen"] else "voll")
                paare.append((w, h, form))
        Random("bev/"+name).shuffle(paare)
        for p, (w, h, form) in zip(gruppe, paare):
            # Wiederholte Vorwerte dienen nur der Schnittstelle. Kein Vortrendtest.
            vor = tuple((replace(a, satz=w, zeit=h, form=form, zulage=0), *rest)
                        for a, *rest in p.vor)
            neu[p.id] = replace(p, vor=vor)
    return [neu[p.id] for p in personen]


def groessen(jobs, wochen):
    def kennzahl(werte):
        x = list(werte)
        return [mean(x), pstdev(x)]
    return dict(n=len(jobs), lohn=kennzahl(j.brutto/j.zeit/100 for j in jobs),
                stunden=kennzahl(j.zeit/wochen for j in jobs),
                monat=kennzahl(j.brutto/100 for j in jobs),
                anteile=[100*mean(j.form == f for j in jobs) for f in ("voll", "teil", "kurz")])


def pruefe_panel(personen, wochen):
    out = {}
    for unten, name in [(True, "unter"), (False, "nah")]:
        jobs = [p.vor[-1][0] for p in personen if (zuteilung(p)[0] == "betroffen") == unten]
        out[name] = dict(alle=groessen(jobs, wochen),
                         sv=groessen([j for j in jobs if j.form != "kurz"], wochen),
                         mini=groessen([j for j in jobs if j.form == "kurz"], wochen))
    return out


def potenz(m, n):
    def mal(a, b):
        spalten = list(zip(*b))
        return [[sum(x*y for x, y in zip(row, col)) for col in spalten] for row in a]
    if n == 1:
        return m
    halb = potenz(m, n//2)
    voll = mal(halb, halb)
    return mal(voll, m) if n % 2 else voll


def monatlich(werte, dauer=24):
    """Mehrschritt-Anpassung mit nichtnegativen Übergängen und Rest auf der Diagonale."""
    if dauer not in (12, 24) or not werte or any(len(z) != len(werte) or min(z) < 0 or abs(sum(z)-100) > .15 for z in werte):
        raise ValueError("Ungültige Übergangsmatrix")
    ziel = [[x/sum(z) for x in z] for z in werte]
    m = [[float(i == j) for j in range(len(ziel))] for i in range(len(ziel))]
    for _ in range(500):
        stand = potenz(m, dauer)
        vor = [z[:] for z in m]
        for i, z in enumerate(m):
            for j in range(len(z)):
                if i != j:
                    z[j] = max(0., z[j]+(ziel[i][j]-stand[i][j])/dauer)
            z[i] = 1 - sum(x for j, x in enumerate(z) if j != i)
            if z[i] < 0:
                raise ValueError("Unzulässige Übergänge")
        if max(abs(x-y) for a, b in zip(vor, m) for x, y in zip(a, b)) < 1e-12:
            return m
    raise ValueError("Keine Konvergenz")


class Markt:
    """Angebote nach Klasse. Rohlohn vor Sockeln, keine doppelte Anwendung der Lohnsprünge."""

    def __init__(self, daten, personen, oben=1500):
        self.grenzen = daten["grenzen"]
        self.matrix = monatlich(daten["vorher"], daten.get("dauer", 24))
        # Abbildung auf die 10.000 gleichwahrscheinlichen Lose des Grundmodells.
        self.cdf = [[round(10000*x) for x in accumulate(z)] for z in self.matrix]
        self.oben = oben
        jobs = [p.vor[-1][0] for p in personen]
        self.pool = {i: [(j.form, j.satz, j.zeit) for j in jobs if self.klasse(j) == i]
                     for i in (1, 2)}

    def klasse(self, job):
        return 0 if job is None else 1 + bisect_right(self.grenzen, job.satz)

    def ziel(self, job, los):
        return bisect_right(self.cdf[self.klasse(job)], los)

    def abgang(self, job):
        return self.cdf[self.klasse(job)][0]

    def angebot(self, z, form, angebot):
        u = ((angebot-775)*3 + list(FORMEN).index(form) + .5)/828
        if z in self.pool:
            # Bei 10,50 als Grenze die letzten 50 Cent gleichmäßig ergänzen.
            if z == 2 and self.grenzen[1] == 1050:
                if u >= .75:
                    return ("voll", 1000+int((u-.75)*200), 160)
                u /= .75
            pool = self.pool[z]
            return pool[int(len(pool)*u)]
        if z == len(self.grenzen)+1:
            return ("voll", self.oben, 160)
        if z == 3 and self.grenzen[1] == 1050:
            return ("voll", 1050+int(150*u), 160)
        raise ValueError("Keine Lohnklasse")


def lauf(ps, daten, reaktion, profil, alt, starts=STARTS, oben=1500):
    markt = Markt(daten[profil], ps, oben) if profil else None
    lern = r.gruppen(r.lerndaten(ps, LERNEN, 24, markt))
    eingabe = reaktion
    if markt:
        # Für A stets denselben Nenner wie in der jeweiligen Übergangstabelle verwenden.
        aus, tief = daten[profil]["nachher"][:2]
        eingabe = dict(reaktion, lohn=dict(reaktion["lohn"], ohne_job=aus/100, unter_grenze=tief/100))
    varianten = r.anpassen(lern, eingabe)
    varianten["fest"] = alt
    wege = dict(gruppe=r.gruppenpfad(reaktion), gruppe_lohn=r.gruppenpfad(reaktion, stunden=False),
                gruppe_tief=r.gruppenpfad(reaktion, se=-1), gruppe_hoch=r.gruppenpfad(reaktion, se=1),
                gruppe_einheitlich=r.gruppenpfad(reaktion, einheitlich=True))
    out = r.auswerten(ps, starts, 24, Mobilitaet(), varianten, wege, markt)
    out.update(lernbasis=r.anteile(lern), regel=asdict(varianten["vertrag"]),
               anpassung=r.pruefen(lern, varianten["vertrag"]))
    if markt:
        los = [[(b-a)/10000 for a, b in zip([0]+z, z)] for z in markt.cdf]
        out.update(monat=los, nach_12=potenz(los, 12), nach_24=potenz(los, 24))
    return out


def jahresprobe(daten):
    return dict(daten["bonin"], vorher=daten["bonin"]["ein_jahr"], dauer=12)


def export(ziel):
    """Eine Zeile pro Kunstperson. Die Tabellenziele gelten nur für den Hauptjob."""
    daten = json.loads(DATEN.read_text(encoding="utf-8"))
    ps = aufbau(list(panel(2015, 24)), daten)
    with ziel.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["Kunst-ID", "Gruppe", "Jobform", "Stundenlohn Cent",
                         "Monatsstunden", "Monatsbrutto Cent", "Zusatzjob Cent",
                         "Kunstregion", "Kunstbranche"])
        for i, p in enumerate(ps, 1):
            h, *rest = p.vor[-1]
            writer.writerow([f"S{i:04}", "unter 8,50" if r.unter(h) else "Vergleich",
                             h.form, h.satz, h.zeit, h.brutto, sum(j.brutto for j in rest),
                             p.region, p.branche])


def bericht():
    daten = json.loads(DATEN.read_text(encoding="utf-8"))
    reaktion = json.loads(r.DATEN.read_text(encoding="utf-8"))
    daten["jahr"] = jahresprobe(daten)
    frueher = list(panel(2015, 24))
    ps = aufbau(frueher, daten)
    erg = dict(status="Retrospektive Kalibrierung synthetischer Erwerbsverläufe",
               freigabe=False, reformbeitrag=None, personenbezogener_januarverdienst=None,
               lernstarts=list(LERNEN), starts=list(STARTS),
               vorher=pruefe_panel(frueher, daten["wochen"]), nachher=pruefe_panel(ps, daten["wochen"]),
               profile={})
    alt = r.anpassen(r.gruppen(r.lerndaten(frueher, LERNEN, 24)), reaktion)["vertrag"]
    for name, personen, profil, oben in [
            ("vorher", frueher, None, 1500), ("querschnitt", ps, None, 1500),
            ("bonin", ps, "bonin", 1500), ("burauel", ps, "burauel", 1500),
            ("jahr", ps, "jahr", 1500), ("bonin_12", ps, "bonin", 1200),
            ("bonin_gitter", aufbau(frueher, daten, 400), "bonin", 1500)]:
        out = lauf(personen, daten, reaktion, profil, alt, oben=oben)
        erg["profile"][name] = out
        print(name, {k: round(v["euro"]["mittel"], 2) for k, v in out["januar"].items()}, flush=True)
    return erg


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, default=Path("output/forschung/bevoelkerung"))
    args = parser.parse_args()
    args.ausgabe.mkdir(exist_ok=True, parents=True)
    export(args.ausgabe / "Kunstpersonen.csv")
    (args.ausgabe / "Ergebnisse.json").write_text(
        json.dumps(bericht(), indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
