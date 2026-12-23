"""Q.4. Gepaarte Reformvergleiche und Diagnose der verteilten Anpassung."""
import csv
from dataclasses import replace
import json

import numpy as np

from .robustheit import FORMEN, auswerten, raster
from .robustpfade import BASIS, PLAN, Lauf, Panel, Probe, q
from .stufen import Stufenlauf, Stufenprobe
from .wiederholung import zaehlen

ZIEL = q.ZIEL.with_name("Stufen.json")
DAUERN = (1, 3, 6, 12)


def messen(lauf, probe):
    """Ereignisse im Ausgangsbetrieb und Stundenbilanz über alle Phasen."""
    a = lauf.panel
    alt = lauf.basis[a.vor-1]
    selbe = alt.status < 3
    unter = selbe & (alt.satz < a.boden)
    mini = unter & (alt.status == 2)
    gesehen = np.zeros_like(unter)
    rest = np.zeros_like(alt.bezahlt)
    summen = dict(bedarf=0., raten=0., angerechnet=0., verworfen=0.)
    folge, ereignisse = [], []
    for t, (b,z) in enumerate(lauf.paar([probe])):
        extern = (alt.status >= 3) | (a.ereignisse[a.vor+t,1] < lauf.m.wechsel)
        selbe &= ~extern & (z.status[0] < 3)
        gesehen &= ~extern & (z.status[0] < 3)
        if np.any(gesehen & z.beginn[0]):
            raise ArithmeticError("Zweiter Bedarf in derselben Phase")
        gesehen |= z.beginn[0]
        differenz = alt.bezahlt-z.bezahlt[0]
        runter = differenz > 1e-8
        rate = z.rate[0] > 1e-8
        ereignisse.append([selbe & x for x in (
            z.beginn[0], rate, runter, rate & runter, rate & (differenz >= 1-1e-8))])
        neu = z.ziel[0]*z.beginn[0]
        offen = z.ziel[0]-z.erledigt[0]
        gutschrift = rest+neu-z.verworfen[0]-z.rate[0]-offen
        if np.min(gutschrift) < -1e-8:
            raise ArithmeticError("Überziehung des Anpassungsbedarfs")
        rest = offen
        for key, x in zip(summen, (neu,z.rate[0],gutschrift,z.verworfen[0])):
            summen[key] += float(x.sum())
        folge.append(dict(t=t, euro=float((z.brutto[0]-b.brutto).mean()/100),
                          stunden=float((z.bezahlt[0]-b.bezahlt).mean()),
                          plaene=int(z.beginn.sum()), raten=int(rate.sum()),
                          offen=int((offen > 1e-8).sum())))
        alt = replace(z, **{k:v[0] for k,v in vars(z).items()})
    summen["rest"] = float(rest.sum())
    namen = ("plan", "rate", "rueckgang", "beides", "beides_eine_stunde")
    return dict(monate=folge, stundenbilanz=summen,
                erstes_jahr=sum(r["euro"] for r in folge[:12]),
                ereignisse={name:{k:zaehlen(v, maske) for k,v in
                                  zip(namen,np.array(ereignisse).swapaxes(0,1))}
                            for name,maske in (("unter",unter), ("mini",mini))})


def varianten(g):
    ref = Stufenprobe(grenze=g, mini_grenze=g)
    proben = {str(d):replace(ref,monate=d) for d in DAUERN}
    proben["placebo"] = Stufenprobe(lohn=False)
    proben["ohne_stundenregel"] = replace(ref,stunden=0.)
    if g == 52000:
        proben["nur_grenze"] = replace(ref,lohn=False)
        for d in DAUERN:
            proben[f"nur_lohn_{d}"] = Stufenprobe(monate=d)
            proben[f"altangebot_{d}"] = replace(ref,mini_grenze=45000,monate=d)
            proben[f"symmetrisch_{d}"] = replace(ref,neue_grenze=True,monate=d)
    return proben


def belastung(zellen):
    y = np.array([z["alle"]["mittel"] for z in zellen])
    x = np.array([z["alle"]["starts"] for z in zellen])
    risiko = np.array([z["probe"]["ausfall"] > 0 for z in zellen])
    if len(y) != 64 or len({tuple(z["probe"].items()) for z in zellen}) != 64:
        raise ArithmeticError("Raster unvollständig")
    return dict(min=float(y.min()), max=float(y.max()), negativ=int((y < 0).sum()),
                null=int((y == 0).sum()), negativ_ohne=int(((y < 0) & ~risiko).sum()),
                startwechsel=int(((x.min(axis=1)<0) & (x.max(axis=1)>0)).sum()),
                start_min=float(x.min()), start_max=float(x.max()), zellen=zellen)


def jahr(y, starts):
    a = Panel(y, starts)
    g = q.WELTEN[y]["paket"].grenze
    alt = Lauf(a, "Q.3")
    ref = Probe(grenze=g)
    frueher = dict(wiederholt=ref, einmal=replace(ref,einmal=True))
    if y == 2022:
        frueher["wiederholt520"] = replace(ref,neue_grenze=True)
    beispiele = dict(zip(frueher, auswerten(alt,list(frueher.values()))))
    lauf = Stufenlauf(a, "Q.3")
    proben = varianten(g)
    for name,r in zip(proben, auswerten(lauf,list(proben.values()))):
        r.update(messen(lauf,proben[name]))
        beispiele[name] = r
    einmal = beispiele["altangebot_1" if y == 2022 else "1"]
    for k in beispiele["einmal"].keys()-{"probe"}:
        if einmal[k] != beispiele["einmal"][k]:
            raise ArithmeticError(f"Einmalprobe nicht reproduziert, {k}")
    if y == 2022:
        for d in DAUERN:
            def euro(name):
                return beispiele[name]["alle"]["mittel"]
            beispiele[str(d)]["interaktion"] = euro(str(d))-euro(f"nur_lohn_{d}")-euro("nur_grenze")
    felder = {str(d):[] for d in DAUERN}
    for l in (Stufenlauf(a,"Q.2"),lauf):
        for d in DAUERN:
            feld = [Stufenprobe(**vars(p), mini_grenze=g, monate=d) for p in raster(g)
                    if p.fortschreiben and p.basis == l.name]
            felder[str(d)].extend(auswerten(l,feld))
    return dict(n=a.n, beispiele=beispiele, raster={k:belastung(v) for k,v in felder.items()})


def tabelle(daten):
    def zahl(x):
        return f"{x:.6f}".replace(".", ",")
    with ZIEL.with_suffix(".csv").open("w",encoding="utf-8-sig",newline="") as datei:
        writer = csv.writer(datei,delimiter=";")
        writer.writerow(["Jahr","Reihe","Dauer","Minijobangebot €","Grenze €","Lohnregel",
                         *PLAN["faktoren"], "ohne €","mit €",*[f"T+{t} €" for t in PLAN["zeitpunkte"]],
                         "Vollzeit €","Teilzeit €","Minijob €","Stunden","Job pp","Minus %","Plus %",
                         *[f"Start {i} €" for i in daten["starts"]]])
        for y,j in daten["jahre"].items():
            reihen = list(j["beispiele"].items())
            reihen.extend(("Raster",z) for b in j["raster"].values() for z in b["zellen"])
            for name,r in reihen:
                p = r["probe"]
                mini = p.get("mini_grenze",p["grenze"] if p["neue_grenze"] else 45000)
                werte = [r["basis"],r["reform"],*r["verlauf"].values(),
                         *[r[k]["mittel"] for k in FORMEN],r["stunden"],r["job_pp"],
                         r["minus"],r["plus"],*r["alle"]["starts"]]
                writer.writerow([y,name,p.get("monate",""),mini//100,p["grenze"]//100,int(p["lohn"]),
                                 p["basis"],int(p["sofort"]),zahl(p["stunden"]),int(p["deckel"]),
                                 int(p["wechsel"]),zahl(p["ausfall"]),int(p["fortschreiben"]),
                                 *map(zahl,werte)])


def main():
    starts = BASIS["starts"]
    daten = dict(fassung="Q.4",starts=starts,plan=PLAN,dauern=DAUERN,
                 jahre={str(y):jahr(y,starts) for y in (2015,2022)})
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(json.dumps(daten,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
    tabelle(daten)
    print(ZIEL)


if __name__ == "__main__":
    main()
