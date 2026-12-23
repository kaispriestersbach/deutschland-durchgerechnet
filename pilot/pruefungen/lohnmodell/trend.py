"""N.1. Auswertung der regulären Löhne und der gepaarten Reformvergleiche."""
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

from . import trendpfade as p
from .mobilitaet import a, vergleich

ZIEL = p.AUS/"Ergebnisse.json"


def preise(plan):
    vpi = plan["vpi"]["werte"]
    if len(vpi)!=16 or min(vpi)<=0:
        raise ValueError("Preisindex")
    return dict(juli=100*(vpi[12]/vpi[0]-1),oktober=100*(vpi[15]/vpi[3]-1),
                gesamt=100*(vpi[15]/vpi[0]-1),deflator=vpi[3]/vpi[15])


def rechnen():
    dateien = dict(pfade=p.AUS/"Pfade.json",referenz=a.h.ZIEL,vorher=p.m.ZIEL,
                   basis=p.l.alt.ZIEL,auswertung=Path(a.__file__),trend=Path(__file__))
    hashes = {k:sha256(f.read_bytes()).hexdigest() for k,f in dateien.items()}
    raw,ref,alt,basis = [json.loads(dateien[k].read_bytes()) for k in ("pfade","referenz","vorher","basis")]
    plan = json.loads(p.PLAN.read_bytes())
    if (p.signatur()!=raw["signatur"] or alt["signatur"]!=p.m.p.signatur()
            or any(hashes[k]!=alt["sha256"][k] for k in ("referenz","basis","auswertung"))):
        raise ValueError("Stand der Eingaben")
    out = dict(plan=plan,signatur=raw["signatur"],ziele=ref["ziele"],freigabe=False,
               empirisch_t12=None,kontrolle=[],tarif=raw["tarif"],sha256=hashes,preise=preise(plan),
               trendziel={k:p.t.ziel(plan,k) for k in plan["varianten"]})
    a.auswerten(raw,ref,alt,out,p.pfad,"dauer","N",basis["param"])
    z = out["2022"]
    z["vergleich"] = {}
    for k,profile in z["normal"].items():
        v = vergleich(profile,"12")
        werte = list(profile.values())
        v["euro_okt22"] = z["mittel"][k]["t12"]["alle"]["euro"]*out["preise"]["deflator"]
        v["september"] = mean(a_["september"] for a_ in werte)
        v["luecke"] = {name:mean(b["t12"][name] for b in werte) for name in werte[0]["t12"]}
        if k!="dauer":
            v["trend"] = {name:mean(b["trend"][name]["mittel"] for b in werte) for name in werte[0]["trend"]}
        for typ in ("verbleib0","verbleib1","wechsel0","wechsel1"):
            v[typ] = {name:mean(r["mobil"][typ][name] for r in werte)
                      for name in ("mittel","sd","minus","nahe","plus20")}
        z["vergleich"][k] = v
    out["mae_beide"] = {k:mean((out["2015"]["mae"]["N"],fehler)) for k,fehler in z["mae"].items()}
    return out


if __name__=="__main__":
    out = rechnen()
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae_beide"])
