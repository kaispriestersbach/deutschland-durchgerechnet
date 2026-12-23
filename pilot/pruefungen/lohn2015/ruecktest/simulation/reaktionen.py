"""Explorative Anpassung an veröffentlichte Gruppenwerte. Nur synthetische Pfade."""
import argparse
from dataclasses import dataclass, replace, asdict
import json
from math import exp, log, sqrt
from pathlib import Path
from random import Random
from statistics import mean, stdev

from . import kalibrierung as k
from .modell import (FORMEN, GRENZE, NACH, OHNE, REAKTION, ZIEL, Mobilitaet, brutto,
                     panel, schocks, verlauf, zuteilung)

DATEN = Path(__file__).with_name("reaktionen.json")
PLUS = tuple(f"2016-{i:02}" for i in range(2, 7))
MONATE = NACH + PLUS
BASIS = MONATE.index("2014-06")
JAN = MONATE.index(ZIEL)
NEUTRAL = replace(REAKTION, zusatzaustritt=0)


def umgebung(start, regionen):
    # Keine Verschiebung der alten Zufallsfolge in den Regionen 2 bis 24.
    u = schocks(start, regionen)
    rng = Random(f"zusatz/{start}")
    u.update({(r, m): rng.choice((-3, 0, 0, 3)) for r in range(regionen) for m in PLUS})
    return u


def pfade(personen, start, regionen, raten, alt=False, markt=None):
    u = umgebung(start, regionen)
    for p in personen:
        basis = list(verlauf(p, start, OHNE, u, mobilitaet=raten, monate=MONATE, markt=markt))
        vorher = basis[BASIS]
        j = vorher[0] if vorher else None
        # Gruppierung der Studie über das Stundenentgelt des ersten Jobs.
        if j and j.brutto <= 1000 * j.zeit:
            yield ("studie", (j, basis[-1]))
        if alt and zuteilung(p)[0] == "betroffen":
            def ziel(regel):
                return list(verlauf(p, start, regel, u, mobilitaet=raten, markt=markt))[-1]
            yield ("januar", (p.vor[-1][0].form, basis[JAN], ziel(REAKTION), ziel(NEUTRAL), j))


def lerndaten(personen, starts, regionen, markt=None):
    return [paar for s in starts for _, paar in pfade(personen, s, regionen, Mobilitaet(), markt=markt)]


def gruppen(paare):
    # Gruppe 0 unter der Schwelle, Gruppe 1 Vergleich. Auch ohne Job weiterhin im Nenner.
    z = {(a, f): [] for a in range(2) for f in range(2)}
    for j, nach in paare:
        a = int(j.brutto >= GRENZE * j.zeit)
        z[a, int(j.form == "kurz")].append(nach[0] if nach else None)
    if any(not any(v) for v in z.values()):
        raise ValueError("Unbesetzte Vergleichsgruppe")
    return z


def unter(j):
    return j.brutto < GRENZE * j.zeit


def anteile(z):
    alle = z[0, 0] + z[0, 1]
    weiter = [j for j in alle if j]
    return dict(n=len(alle), ohne_job=1-len(weiter)/len(alle), unter_beschaeftigten=mean(map(unter, weiter)))


def reichweite(anteil, ohne_job, unter_grenze):
    if not (0 < anteil <= 1 and 0 <= ohne_job < 1 and 0 <= unter_grenze <= 1-ohne_job):
        raise ValueError("Ungültige Übergänge")
    q = 1 - unter_grenze / (1 - ohne_job) / anteil
    if not 0 < q <= 1:
        raise ValueError("Ziel im Modell mit positiver Anhebung unerreichbar")
    return q


def matrix(z, q):
    # Wie oft greift die Anhebung in jeder der beiden späteren Jobformen?
    def anteil(a, f, typ):
        jobs = [j for j in z[a, f] if j]
        return q * sum(j.satz < GRENZE and (j.form == "kurz") == typ for j in jobs) / len(jobs)
    return [[anteil(0, f, t) - anteil(1, f, t) for t in range(2)] for f in range(2)]


def loesen(m, ziel):
    (a, b), (c, d) = m
    x, y = ziel
    det = a*d - b*c
    if abs(det) < 1e-8:
        raise ValueError("Stundenreaktionen nicht trennbar")
    return ((x*d - y*b) / det, (y*a - x*c) / det)


@dataclass(frozen=True)
class Variante:
    q: float
    logstunden: tuple
    aufschlag: float = 0.

    def effekt(self, j):
        """Erwartete Euro, Stunden, Log-Monatsbrutto und Log-Stunden über das feste Joblos."""
        if j.satz >= GRENZE:
            plus = j.satz * (exp(self.aufschlag)-1) * j.zeit if j.satz < 935 else 0
            return plus / 100, 0., log(1 + plus/j.brutto), 0.
        delta = self.logstunden[int(j.form == "kurz")]
        zeit = j.zeit * exp(delta)
        neu = zeit * GRENZE + j.zulage
        return (self.q * (neu-j.brutto)/100, self.q * (zeit-j.zeit),
                self.q * log(neu/j.brutto), self.q * delta)


def anpassen(z, daten):
    alt = anteile(z)
    lohn, zeit = daten["lohn"], daten["zeit"]
    q = reichweite(alt["unter_beschaeftigten"], lohn["ohne_job"], lohn["unter_grenze"])
    def fit(art="vertrag_2016", se=0, reich=q):
        ziel = [(x + se*s)/100 for x, s in zeit[art]]
        return Variante(reich, loesen(matrix(z, reich), ziel))
    v = fit()
    return dict(boden=Variante(1., (0., 0.)), nur_lohn=Variante(q, (0., 0.)),
                vertrag=v, tatsaechlich=fit("tatsaechlich_2016"), fortdauer=fit("vertrag_2015"),
                weniger=fit(se=1), mehr=fit(se=-1), hoch=fit(reich=.9),
                ausstrahlung=replace(v, aufschlag=daten["ausstrahlung"]["logpunkte"]))


def pruefen(z, v):
    def mittel(jobs):
        eff = [v.effekt(j) for j in jobs if j]
        return [100 * mean(x[i] for x in eff) for i in (2, 3)]
    def kontrast(f):
        unten, oben = (mittel(sum((z[a, t] for t in f), [])) for a in range(2))
        return [x-y for x, y in zip(unten, oben)]
    monat, zeit = kontrast((0, 1))
    alt = anteile(z)
    return dict(monat=monat, stunde=monat-zeit, zeit=zeit,
                nach_form=[kontrast([t])[1] for t in range(2)],
                ohne_job=alt["ohne_job"], unter_beschaeftigten=alt["unter_beschaeftigten"]*(1-v.q))


def gruppenpfad(daten, stunden=True, se=0, einheitlich=False):
    """Alternative zur Jobregel. Die zwei Schätzungen ersetzen die Eingriffe vollständig."""
    lohn = daten["lohn"]
    saetze = [lohn["stunde"]] * 2 if einheitlich else lohn["stunde_gruppen"]
    zeit = daten["zeit"]["vertrag_2016"]
    return tuple(((w + se * sw)/100, (h + se * sh)/100 if stunden else 0.)
                 for (w, sw), (h, sh) in zip(saetze, zeit))


def uebertragen(vor, jobs, paar):
    # Der Hauptjob trägt die gesamte Änderung. Laufende Zulagen sind im Brutto enthalten.
    if not vor or not unter(vor) or not jobs:
        return 0., 0.
    w, h = paar[int(vor.form == "kurz")]
    return jobs[0].brutto * (exp(w+h)-1)/100, jobs[0].zeit * (exp(h)-1)


def gruppentest(z, paar):
    weiter = [(j, w, h) for f, (w, h) in enumerate(paar) for j in z[0, f] if j]
    return dict(stunde=100*mean(w for j, w, h in weiter),
                monat=100*mean(w+h for j, w, h in weiter),
                monat_gruppen=[100*(w+h) for w, h in paar],
                unter_beschaeftigten=mean(j.brutto*exp(w) < GRENZE*j.zeit for j, w, h in weiter))


def januar(faelle, varianten, gruppenwege):
    n = len(faelle)
    result = {}
    for i, key in enumerate(("bisher", "neutral"), 2):
        result[key] = dict(euro=sum(brutto(x[i])-brutto(x[1]) for x in faelle)/100/n,
                           beschaeftigung_pp=100*sum(bool(x[i])-bool(x[1]) for x in faelle)/n,
                           stunden=sum(sum(j.zeit for j in x[i])-sum(j.zeit for j in x[1])
                                       for x in faelle)/n)
    for key, v in varianten.items():
        eff = [v.effekt(j) for _, jobs, *_ in faelle for j in jobs]
        result[key] = dict(euro=sum(x[0] for x in eff)/n, beschaeftigung_pp=0.,
                           stunden=sum(x[1] for x in eff)/n)
    for key, paar in gruppenwege.items():
        eff = [uebertragen(x[4], x[1], paar) for x in faelle]
        result[key] = dict(euro=mean(x[0] for x in eff), beschaeftigung_pp=0.,
                           stunden=mean(x[1] for x in eff))
    return result


def zusammen(werte):
    return dict(mittel=mean(werte), mcse=stdev(werte)/sqrt(len(werte)), starts=werte)


def auswerten(personen, starts, regionen, raten, varianten, wege, markt=None):
    pro_start, paare, formen = [], [], {f: [] for f in FORMEN}
    for start in starts:
        faelle = []
        for art, zeile in pfade(personen, start, regionen, raten, True, markt):
            (paare if art == "studie" else faelle).append(zeile)
        pro_start.append(januar(faelle, varianten, wege))
        for f in formen:
            teil = [x for x in faelle if x[0] == f]
            formen[f].append(januar(teil, {"vertrag": varianten["vertrag"]}, {"gruppe": wege["gruppe"]}))
    z = gruppen(paare)
    return dict(n=len(faelle), basislohn_cent=mean(j.brutto/j.zeit for j, _ in paare if unter(j)),
                januar={k: {m: zusammen([r[k][m] for r in pro_start])
                for m in v} for k, v in pro_start[0].items()},
                differenz=zusammen([r["vertrag"]["euro"]-r["bisher"]["euro"] for r in pro_start]),
                nach_form={f: {k: zusammen([r[k]["euro"] for r in reihen])
                               for k in reihen[0]} for f, reihen in formen.items()},
                juni_ohne=anteile(z), juni_gruppe={k: gruppentest(z, v) for k, v in wege.items()},
                juni={k: pruefen(z, v) for k, v in varianten.items()})


def lohnniveau(personen, ziel_cent):
    """Gegenprobe mit anderer Ausgangslücke. Nur die anfänglichen Hauptjobs umsetzen."""
    def betroffen(p):
        return zuteilung(p)[0] == "betroffen"
    abstand = round(mean(p.vor[-1][0].satz for p in personen if betroffen(p)) - ziel_cent)
    def anpassen(p):
        vor = tuple((replace(h, satz=h.satz-abstand), *neben) for h, *neben in p.vor)
        return replace(p, vor=vor)
    return [anpassen(p) if betroffen(p) else p for p in personen]


def bericht(laeufe=16, regionen=24):
    if not 2 <= laeufe <= 986:
        raise ValueError("Mindestens zwei von der Anpassung getrennte Starts")
    daten = json.loads(DATEN.read_text(encoding="utf-8"))
    offen = json.loads(k.DATEN.read_text(encoding="utf-8"))
    iab = k.iab_vergleich(offen["iab"]["gruppen"])
    profile = {"kunst": Mobilitaet(), **{a: Mobilitaet(**b["raten_je_10000"]) for a, b in iab.items()}}
    personen = list(panel(2015, regionen))
    lernen, starts = range(3001, 3009), range(2015, 2015 + laeufe)
    z = gruppen(lerndaten(personen, lernen, regionen))
    varianten = anpassen(z, daten)
    wege = dict(gruppe=gruppenpfad(daten), gruppe_lohn=gruppenpfad(daten, stunden=False),
                gruppe_tief=gruppenpfad(daten, se=-1), gruppe_hoch=gruppenpfad(daten, se=1),
                gruppe_einheitlich=gruppenpfad(daten, einheitlich=True))
    erg = dict(gruppenwege=wege, status="Explorative Übertragung auf synthetische Personen",
               freigabe=False, reformbeitrag=None, personenbezogener_januarverdienst=None,
               regionen=regionen, lernstarts=list(lernen), starts=list(starts),
               lernbasis=anteile(z), matrix=matrix(z, varianten["vertrag"].q),
               varianten={a: asdict(v) for a, v in varianten.items()},
               anpassung=pruefen(z, varianten["vertrag"]), profile={})
    for name, raten in profile.items():
        out = auswerten(personen, starts, regionen, raten, varianten, wege)
        erg["profile"][name] = out
    tiefer = lohnniveau(personen, daten["lohn"]["mittel_2014_cent"])
    z2 = gruppen(lerndaten(tiefer, lernen, regionen))
    neu = anpassen(z2, daten)
    neu["unveraendert"] = varianten["vertrag"]
    erg["niveau"] = dict(lernbasis=anteile(z2), regel=asdict(neu["vertrag"]),
                         ergebnis=auswerten(tiefer, starts, regionen, Mobilitaet(), neu, wege))
    return erg


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, default=Path("output/forschung/reaktionen"))
    parser.add_argument("--laeufe", type=int, default=16)
    args = parser.parse_args()
    ergebnis = bericht(args.laeufe)
    for name, out in ergebnis["profile"].items():
        print(name, {k: round(v["euro"]["mittel"], 2) for k, v in out["januar"].items()})
    args.ausgabe.mkdir(exist_ok=True, parents=True)
    (args.ausgabe / "Ergebnisse.json").write_text(
        json.dumps(ergebnis, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
