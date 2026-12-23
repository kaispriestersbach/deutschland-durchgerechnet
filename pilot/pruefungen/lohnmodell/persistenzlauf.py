"""Vergleich identischer Personen und Ereignisse über 60 Monate ohne Reform."""
from collections import Counter, defaultdict
import json
from statistics import mean
from time import sleep

from . import basislauf as alt
from .persistenz import PLAN, Persistenz, b, kalibrieren, messlohn

ZIEL = alt.ZIEL.parent / "Persistenz.json"


def niedrig_voll(z, grenze):
    return z.status == 0 and z.job.brutto < grenze


def erfasse(r, m, start, weg):
    alt.erfasse(r, m, start, weg)
    anfang = m.band(start.lohn)
    for t in PLAN["monate"]:
        z = weg[t-1].job
        if anfang == 0:
            r[t, "brutto"].append(z.brutto/100)
            r[t, "job"].append(100*bool(z.stelle))
            if z.stelle:
                r[t, "niedrig"].append(100*(m.band(z.stelle.lohn) == 0))
    if anfang == 0:
        r["durchgehend"].append(100*all(x.job.stelle and x.job.stelle.lohn < m.grenzen[0]
                                         for x in weg))
        # Unterscheide Verbleib am Stichtag von Zwischenwechseln im selben Betrieb.
        vor = start
        spruenge = 0
        for z in weg[:12]:
            neu = z.job.stelle
            if neu and vor and neu.betrieb == vor.betrieb:
                spruenge += m.band(neu.lohn) != m.band(vor.lohn)
            vor = neu
        r["mehrfach"].append(100*(spruenge >= 2))
        if all(z.job.stelle and z.job.stelle.betrieb == start.betrieb for z in weg[:12]):
            r["mehrfach_stabil"].append(100*(spruenge >= 2))
    d = PLAN["drei"]
    if start.lohn < d["start_cent"]:
        ende = weg[35].job.stelle
        r["drei_job"].append(100*bool(ende))
        if ende:
            r["drei_lohn"].append(100*(ende.lohn < d["ende_cent"]))
            for f in (-PLAN["stundenfehler"], PLAN["stundenfehler"]):
                r["mess", f].append(100*(messlohn(ende, f) < d["ende_cent"]))
    for grenze in PLAN["fuenf"]["monatsgrenzen_cent"]:
        if m.status(start) != 0 or start.brutto >= grenze:
            continue
        if not niedrig_voll(weg[11], grenze):
            continue
        am_ende = weg[59]
        r["fuenf_job", grenze].append(100*(am_ende.status == 0))
        if am_ende.status == 0:
            r["fuenf_lohn", grenze].append(100*niedrig_voll(am_ende, grenze))


def gegenprobe(werte, ziel):
    result = alt.vergleich(werte, ziel)
    if werte:
        diff = result["ist"]-ziel
        result.update(abstand_pp=diff, orientierung=abs(diff) <= PLAN["orientierung_pp"])
    return result


def auswerten(r, p):
    a = alt.auswerten(r, p, 2015)
    d, f = PLAN["drei"], PLAN["fuenf"]
    return dict(
        basis=a,
        jahre={t: dict(n=len(r[t, "job"]), n_job=len(r[t, "niedrig"]),
                      beschaeftigt=mean(r[t, "job"]), niedrig_bedingt=mean(r[t, "niedrig"]),
                      brutto_euro=mean(r[t, "brutto"])) for t in PLAN["monate"]},
        durchgehend_niedrig=mean(r["durchgehend"]),
        mehrfacher_bandwechsel_jahr1=mean(r["mehrfach"]),
        mehrfach_stabil=dict(n=len(r["mehrfach_stabil"]), prozent=mean(r["mehrfach_stabil"])),
        drei=dict(job=gegenprobe(r["drei_job"], d["beschaeftigt"]),
                  niedrig=gegenprobe(r["drei_lohn"], d["niedrig_bedingt"]),
                  messung={str(x): mean(r["mess", x])
                           for x in (-PLAN["stundenfehler"], PLAN["stundenfehler"])}),
        fuenf={g: dict(vollzeit=gegenprobe(r["fuenf_job", g], f["vollzeit_alle"]),
                       niedrig=gegenprobe(r["fuenf_lohn", g], f["vollzeit_bedingt_niedrig"]))
               for g in f["monatsgrenzen_cent"]})


def sammler():
    return defaultdict(list, diagnose=Counter())


def rechnen(starts):
    p = kalibrieren()
    stellen, _ = b.q.ausgang(2015)
    pool = tuple(stellen.values())
    modelle = {"Q.2": b.Basis(2015, stellen, p), "Q.3": Persistenz(2015, stellen, p),
               "anfang": Persistenz(2015, stellen, p, 0),
               "eintritt": Persistenz(2015, stellen, p, 1),
               "jahrestermin": Persistenz(2015, stellen, p, jahrestermin=True)}
    gesamt = {name: sammler() for name in modelle}
    einzeln = defaultdict(list)
    for seed in starts:
        daten = {name: sammler() for name in modelle}
        for pid, start in stellen.items():
            ereignisse = b.q.lose(2015, seed, pid, pool, ende=60-b.q.VORLAUF[2015]-1)
            for name, m in modelle.items():
                erfasse(daten[name], m, start, list(m.pfad(start, ereignisse)))
        for name, r in daten.items():
            einzeln[name].append(auswerten(r, p))
            for k, v in r.items():
                if k == "diagnose":
                    gesamt[name][k].update(v)
                else:
                    gesamt[name][k].extend(v)
        sleep(.1)
    return dict(plan=PLAN, parameter=p, starts=starts,
                laeufe={name: dict(gesamt=auswerten(r, p), starts=einzeln[name])
                        for name,r in gesamt.items()})


def main():
    daten = rechnen(b.PLAN["starts"])
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(json.dumps(daten, indent=2, ensure_ascii=False, allow_nan=False)+"\n",
                    encoding="utf-8")
    print(ZIEL)


if __name__ == "__main__":
    main()
