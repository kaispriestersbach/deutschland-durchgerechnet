"""Empirische Anpassung und getrennte Gegenproben für Q.2."""
from collections import Counter, defaultdict
import json
from math import log
from statistics import mean
from time import sleep

from .basis import B, FORMEN, PLAN, Basis, Verlauf, anteile, kalibrieren, q
from .kern import Zustand, verlauf

ZIEL = q.ZIEL.parent / "Basis.json"


def referenz(m, start, band):
    p = m.politik
    for z in verlauf(Zustand(start), p, ((e, p) for e in band), q.BEISPIEL):
        yield Verlauf(z, m.status(z.stelle) if z.stelle else 3)


def erfasse(r, m, start, weg):
    i, j = m.status(start), m.band(start.lohn)
    d = weg[2].job.stelle
    gleich = bool(d and d.betrieb == start.betrieb)
    r["betrieb", j].append(100*gleich)
    if gleich:
        r["loglohn", j].append(100*log(d.lohn/start.lohn))
    if len(weg) < 12:
        return
    ende = weg[11]
    r["form", i].append(min(3, ende.status))
    for t in (12, 24):
        z = weg[t-1].job
        if z.stelle:
            r[t, j].append(m.band(z.stelle.lohn))
        if j == 0:
            r["euro", t].append(z.brutto/100)
    if i == 2 and ende.status < 2:
        r["zeit", ende.status].append(ende.job.stelle.stunden/PLAN["wochen"])
        r["mini"].append((ende.job.brutto-start.brutto)/100)
    if i < 2 and all(x.status < 2 for x in weg[:12]):
        s = ende.job.stelle
        wechsel = s.betrieb != start.betrieb
        r["wechsel"].append(100*wechsel)
        r["anstieg", wechsel].append(100*(s.lohn/start.lohn-1))
    for x in weg[:12]:
        if x.job.stelle:
            r["diagnose"]["jobmonate"] += 1
            r["diagnose"]["konflikt"] += x.formkonflikt
            if abs(x.stundenkorrektur) > 1e-8:
                r["diagnose"]["korrigiert"] += 1
                r["diagnose"]["stunden_abs"] += abs(x.stundenkorrektur)


def tabelle(zeilen, ziel, grenze):
    werte = []
    for werte_i, z in zip(zeilen, ziel):
        n = len(werte_i)
        haeufigkeit = Counter(werte_i)
        ist = [100*haeufigkeit[k]/n for k in range(len(z))]
        if abs(sum(ist)-100) > 1e-7:
            raise ValueError("Unvollständige Zielzustände")
        werte.append(dict(n=n, ist=ist, ziel=[100*x for x in z]))
    fehler = mean(abs(x-y) for a in werte for x,y in zip(a["ist"], a["ziel"]))
    return dict(zeilen=werte, mae_pp=fehler, grenze_pp=grenze, innerhalb=fehler <= grenze)


def vergleich(liste, ziel):
    return dict(n=len(liste), ist=mean(liste) if liste else None, ziel=ziel)


def diagnose(p):
    # Submatrix ohne die drei Zieljobs. Deren Zeilensummen nach t Schritten
    # zählen genau die Wege, die bis dahin keinen einzigen Einstieg hatten.
    ohne = [row[3:] for row in p["form_monat"][3:]]
    rueckkehr = {}
    for t in (1, 3, 6, 12):
        rueckkehr[t] = {name: 100*(1-sum(row)) for name, row in
                        zip(FORMEN[3:], B.potenz(ohne, t))}
    return dict(erste_rueckkehr_prozent=rueckkehr,
                lohn24_ohne_unterbrechung=B.potenz(p["lohn"], 2))


def alle_unten(r):
    n = len(r["euro", 24])
    loehne = r[24, 0]
    daten = json.loads(B.DATEN.read_bytes())["burauel"]["vorher"][1]
    return dict(n=n, ohne=vergleich([100*(x == 0) for x in r["euro", 24]], daten[0]),
                unter=100*loehne.count(0)/n, unter_ziel=daten[1],
                ab_schwelle=100*(len(loehne)-loehne.count(0))/n, ab_ziel=sum(daten[2:]))


def auswerten(r, p, jahr):
    if jahr == 2022:
        werte = {}
        for merkmal in ("betrieb", "loglohn"):
            unten, nah = r[merkmal, 0], r[merkmal, 1]
            werte[merkmal] = dict(n=[len(unten), len(nah)], unten=mean(unten), nah=mean(nah),
                                  differenz=mean(unten)-mean(nah),
                                  vergleich=100*mean(PLAN["transfer"][merkmal]))
        return werte
    pruefung = json.loads(B.DATEN.read_bytes())["bonin"]["vorher"]
    z = [row[:3] + [sum(row[3:])] for row in p["form"][:3]]
    f, w = PLAN["form"], PLAN["wechsel"]
    jahr1 = PLAN["jahresfehler_pp"]
    return dict(
        formen=tabelle([r["form", i] for i in range(3)], z, jahr1),
        lohn12=tabelle([r[12, j] for j in range(2)], p["lohn"][:2], jahr1),
        lohn24=tabelle([r[24, j] for j in range(2)], [anteile(a[1:]) for a in pruefung[1:3]],
                       PLAN["zweijahresfehler_pp"]),
        alle_unten24=alle_unten(r),
        mini_stunden=[vergleich(r["zeit", i], v) for i,v in enumerate(f["minijob_stunden"])],
        mini_brutto=vergleich(r["mini"], f["mini_brutto_pruefung"]),
        wechsel_prozent=vergleich(r["wechsel"], 100*w["wechsel"]/w["gesamt"]),
        wachstum_prozent=[vergleich(r["anstieg", i], v) for i,v in enumerate(w["wachstum_pruefung"])],
        euro_unter=[mean(r["euro", t]) for t in (12, 24)], diagnose=dict(r["diagnose"]))


def rechnen(jahr, p, starts):
    stellen, _ = q.ausgang(jahr)
    pool = tuple(stellen.values())
    m = Basis(jahr, stellen, p)
    varianten = {"Q.1": lambda s,b: referenz(m,s,b), "Q.2": m.pfad}
    monate = 3 if jahr == 2022 else 24
    if jahr == 2015:
        varianten["breit"] = Basis(jahr, stellen, p, breite=500).pfad
    gesamt = {name: defaultdict(list, diagnose=Counter()) for name in varianten}
    einzeln = defaultdict(list)
    for seed in starts:
        daten = {name: defaultdict(list, diagnose=Counter()) for name in varianten}
        for pid, start in stellen.items():
            band = q.lose(jahr, seed, pid, pool, ende=monate-q.VORLAUF[jahr]-1)
            for name, simulation in varianten.items():
                weg = list(simulation(start, band))
                erfasse(daten[name], m, start, weg)
        for name, r in daten.items():
            einzeln[name].append(auswerten(r, p, jahr))
            for k, v in r.items():
                if k == "diagnose":
                    gesamt[name][k].update(v)
                else:
                    gesamt[name][k].extend(v)
        sleep(.05)
    return {name: dict(gesamt=auswerten(r, p, jahr), starts=einzeln[name])
            for name,r in gesamt.items()}


def main():
    p = kalibrieren()
    daten = dict(fassung=PLAN["fassung"], starts=PLAN["starts"], parameter=p,
                 diagnose=diagnose(p),
                 vor2015=rechnen(2015, p, PLAN["starts"]),
                 transfer2022=rechnen(2022, p, PLAN["starts"]))
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(json.dumps(daten, indent=2, ensure_ascii=False, allow_nan=False)+"\n",
                    encoding="utf-8")
    print(ZIEL)


if __name__ == "__main__":
    main()
