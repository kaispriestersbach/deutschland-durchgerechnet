"""Vollständiger Szenarienvergleich, ohne Schätzung von Reformparametern."""
from dataclasses import asdict, replace
from itertools import combinations, product
import csv
import json
from time import sleep

import numpy as np

from .robustpfade import BASIS, PLAN, Lauf, Panel, Probe, q

ZIEL = q.ZIEL.parent / "Robustheit.json"
FORMEN = ("voll", "teil", "mini")


def raster(grenze):
    f = PLAN["faktoren"]
    return [Probe(grenze=grenze, **dict(zip(f, row))) for row in product(*f.values())]


def zerlegung(werte, namen):
    """Y in Produktbasis auf dem vollständigen, gleich gewichteten Würfel."""
    x = np.array(list(product((-1, 1), repeat=len(namen))))
    y = np.asarray(werte, dtype=float)
    if y.shape != (len(x),):
        raise ValueError("Unvollständiges Raster")
    v = y.var()
    anteil = {}
    paare = {}
    effekte = {}
    for k in range(1, x.shape[1]+1):
        for ind in combinations(range(x.shape[1]), k):
            beta = float(np.mean(y*x[:, ind].prod(axis=1)))
            anteil[ind] = float(100*beta**2/v) if v else 0.
            if k == 1:
                j = ind[0]
                d = y[x[:, j] > 0] - y[x[:, j] < 0]
                effekte[namen[j]] = dict(euro=2*beta, min=float(min(d)), max=float(max(d)),
                                          direkt=anteil[ind])
            if k == 2:
                paare[" × ".join(namen[i] for i in ind)] = 4*beta
    if v and not np.isclose(sum(anteil.values()), 100):
        raise ArithmeticError("Varianzzerlegung")
    for j, name in enumerate(namen):
        effekte[name]["gesamt"] = sum(a for ind, a in anteil.items() if j in ind)
    return dict(faktoren=effekte, paare=paare,
                nach_ordnungen=[sum(a for ind,a in anteil.items() if len(ind) == k)
                                for k in range(1, len(namen)+1)])


def auswerten(lauf, proben):
    a = lauf.panel
    for i in range(0, len(proben), 12):
        batch = proben[i:i+12]
        reihen = [dict(probe=asdict(s), verlauf={}) for s in batch]
        for t, (b, z) in enumerate(lauf.paar(batch)):
            if np.any((z.status < 3) != (z.brutto > 0)):
                raise ArithmeticError("Status und Brutto")
            for j, s in enumerate(batch):
                if not s.lohn and s.grenze == 45000:
                    for key in vars(b):
                        if not np.array_equal(getattr(z,key)[j],getattr(b,key)):
                            raise ArithmeticError("Placebo")
            if t not in PLAN["zeitpunkte"]:
                continue
            d = (z.brutto-b.brutto)/100
            for j, r in enumerate(reihen):
                r["verlauf"][t] = float(d[j].mean())
            if t != 12:
                continue
            gruppen = {"alle": np.ones(a.n, bool)}
            gruppen.update({name:a.start.status[:a.n] == k for k,name in enumerate(FORMEN)})
            for name, maske in gruppen.items():
                mittel = d.reshape(len(batch), -1, a.n)[:,:,maske].mean(axis=-1)
                for r, x in zip(reihen, mittel):
                    r[name] = dict(mittel=float(x.mean()), starts=x.tolist())
            for j, r in enumerate(reihen):
                beide = (b.status < 3) & (z.status[j] < 3)
                neu = (b.status >= 3) & (z.status[j] < 3)
                weg = (b.status < 3) & (z.status[j] >= 3)
                r.update(wiederholt=float(100*z.wiederholt[j].mean()),
                         basis=float(b.brutto.mean()/100), reform=float(z.brutto[j].mean()/100),
                         stunden=float((z.bezahlt[j]-b.bezahlt).mean()),
                         job_pp=float(100*(neu.mean()-weg.mean())),
                         minus=float(100*(d[j] < 0).mean()), plus=float(100*(d[j] > 0).mean()),
                         beitraege=[float((d[j]*m).mean()) for m in (beide,neu,weg)])
                if not np.isclose(sum(r["beitraege"]), r["alle"]["mittel"]):
                    raise ArithmeticError("Jobbeiträge")
        yield from reihen
        sleep(.03)


def bilanz(zellen):
    def spanne(name):
        x = np.array([r[name]["starts"] for r in zellen])
        y = x.mean(axis=1)
        return dict(mittel=float(y.mean()), min=float(y.min()), max=float(y.max()),
                    zellen_neg=int(sum(y < 0)), zellen_null=int(sum(y == 0)),
                    start_min=float(x.min()), start_max=float(x.max()),
                    start_neg=int((x < 0).sum()), start_null=int((x == 0).sum()),
                    richtungswechsel=int(((x.min(axis=1)<0) & (x.max(axis=1)>0)).sum()),
                    start_sd_max=float(x.std(axis=1, ddof=1).max()))
    return dict(spannen={n:spanne(n) for n in ("alle",)+FORMEN},
                analyse=zerlegung([r["alle"]["mittel"] for r in zellen], list(PLAN["faktoren"])),
                zellen=zellen)


def sonderfaelle(ref):
    faelle = {"referenz":ref, "nur_lohn_fort":replace(ref, fortschreiben=False, nur_lohn_fort=True),
              "nur_zeit_fort":replace(ref, fortschreiben=False, nur_zeit_fort=True),
              "ohne_fort":replace(ref, fortschreiben=False),
              "mini":replace(ref, wechsel=True, nur_mini=True, ausfall=.032),
              "nur_einstieg":replace(ref, nur_eintritt=True, ausfall=.30)}
    if ref.grenze == 52000:
        faelle["angebot520"] = replace(ref, neue_grenze=True)
        faelle["einzeln"] = replace(ref, grenze=45000)
    for fort, eta, risk in product((False,True), [None]+PLAN["stress_eta"], PLAN["stress_ausfall"]):
        faelle[f"{int(fort)}/{eta}/{risk}"] = replace(
            ref, fortschreiben=fort, ausfall=risk, einheitlich=eta is not None,
            stunden=1. if eta is None else eta)
    return faelle


def jahr(y):
    a = Panel(y, BASIS["starts"])
    ref = Probe(grenze=q.WELTEN[y]["paket"].grenze)
    grenzen = [45000] if y == 2015 else [45000,52000]
    felder = {g:[] for g in grenzen}
    kontrolle, zusatz = {}, {}
    folgen = {"einmal": []}
    if y == 2022:
        folgen["neue_grenze"] = []
    for name in ("Q.2","Q.3","anfang","eintritt","termin"):
        lauf = Lauf(a, name)
        for g in grenzen:
            if name in PLAN["faktoren"]["basis"]:
                felder[g].extend(auswerten(lauf,[r for r in raster(g) if r.basis == name]))
        if name in PLAN["faktoren"]["basis"]:
            for key, feld in folgen.items():
                varianten = [replace(s, **{key:True}) for s in raster(ref.grenze) if s.basis == name]
                feld.extend(auswerten(lauf,varianten))
        proben = {str(g):Probe(basis=name, grenze=g, lohn=False) for g in grenzen}
        proben.update(sonderfaelle(ref) if name == "Q.3" else {"referenz":replace(ref,basis=name)})
        if name == "Q.3":
            proben["einmal"] = replace(ref, einmal=True)
        kontrolle[name] = dict(zip(proben, auswerten(lauf,list(proben.values()))))
    for g, feld in felder.items():
        if [r["probe"] for r in feld] != list(map(asdict, raster(g))):
            raise ArithmeticError("Rasterreihenfolge")
    if y == 2022:
        alt = Panel(y, BASIS["starts"], alternativ=True)
        zusatz["lohnskala"] = {}
        for name in PLAN["faktoren"]["basis"]:
            zusatz["lohnskala"][name] = next(auswerten(Lauf(alt,name),[replace(ref, basis=name)]))
        for lohn, paket in zip(*felder.values()):
            grenze = kontrolle[lohn["probe"]["basis"]]["52000"]
            def starts(r):
                return np.array(r["alle"]["starts"])
            paket["interaktion_starts"] = (starts(paket)-starts(lohn)-starts(grenze)).tolist()
    return dict(startlohn=float(a.start.lohn.mean()/100), kontrolle=kontrolle,
                folge={k:bilanz(v) for k,v in folgen.items()},
                raster={str(k):bilanz(v) for k,v in felder.items()}, **zusatz)


def tabelle(daten):
    def zahl(x):
        return f"{x:.6f}".replace(".", ",")

    with ZIEL.with_suffix(".csv").open("w", encoding="utf-8-sig", newline="") as datei:
        writer = csv.writer(datei, delimiter=";")
        writer.writerow(["Jahr", "Variante", "Grenze Euro", *PLAN["faktoren"],
                         "ohne Euro", "mit Euro", *[f"T+{t} Euro" for t in PLAN["zeitpunkte"]],
                         "Vollzeit Euro", "Teilzeit Euro", "Minijob Euro", "Stunden", "Job pp",
                         "Verlust %", "Gewinn %", *[f"Start {i} Euro" for i in daten["starts"]]])
        for jahr, d in daten["jahre"].items():
            for n, b in {**d["raster"], **d["folge"]}.items():
                for z in b["zellen"]:
                    a = z["probe"]
                    werte = [z["basis"], z["reform"], *z["verlauf"].values(),
                             *[z[k]["mittel"] for k in FORMEN], z["stunden"], z["job_pp"],
                             z["minus"], z["plus"], *z["alle"]["starts"]]
                    writer.writerow([jahr, "Hauptraster" if n.isdigit() else n, a["grenze"]//100,
                                     a["basis"], int(a["sofort"]), zahl(a["stunden"]),
                                     int(a["deckel"]), int(a["wechsel"]), zahl(a["ausfall"]),
                                     int(a["fortschreiben"]), *map(zahl, werte)])


def main():
    daten = dict(plan=PLAN, starts=BASIS["starts"], jahre={str(y):jahr(y) for y in (2015,2022)})
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(json.dumps(daten, ensure_ascii=False, allow_nan=False, indent=2)+"\n")
    tabelle(daten)
    print(ZIEL)


if __name__ == "__main__":
    main()
