"""P.1. Lohnbeträge, Mobilität, Verdienst- und Arbeitszeitwirkungen."""
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

from . import hoehenpfade as p
from .trend import a, vergleich

ZIEL = p.AUS/"Ergebnisse.json"


def richtung(profile,key):
    v = [r["mobil"][key] for r in profile.values()]
    z = {name:mean(b[name] for b in v) for name in ("minus","null","nahe","mittel","sd","plus20")}
    z["plus"] = 100-z["minus"]-z["null"]
    z["n"] = [b["n"] for b in v]
    return z


def rechnen():
    dateien = dict(pfade=p.AUS/"Pfade.json",referenz=a.h.ZIEL,vorher=p.prev.ZIEL,
                   basis=p.l.alt.ZIEL,auswertung=Path(a.__file__),hoehe=Path(__file__))
    hashes = {k:sha256(f.read_bytes()).hexdigest() for k,f in dateien.items()}
    raw,ref,alt,basis = [json.loads(dateien[k].read_bytes()) for k in ("pfade","referenz","vorher","basis")]
    if (p.signatur()!=raw["signatur"] or alt["signatur"]!=p.prev.p.signatur()
            or any(hashes[k]!=alt["sha256"][k] for k in ("referenz","basis","auswertung"))):
        raise ValueError("Stand der Eingaben")
    out = dict(lernen=raw["lernen"],plan=raw["plan"],anteile=raw["anteile"],signatur=raw["signatur"],ziele=ref["ziele"],
               freigabe=False,empirisch_t12=None,kontrolle=[],sha256=hashes)
    a.auswerten(raw,ref,alt,out,p.pfad,"O","P",basis["param"])
    ziele = p.b.ziele(p.g.w.eingaben()[2])
    for y in ("2015","2022"):
        z = out[y]
        z["vergleich"] = {}
        for k,profile in z["normal"].items():
            v = {typ+i:richtung(profile,typ+i) for typ in ("verbleib","wechsel") for i in ("0","1")}
            v["jahr"] = vergleich(profile,"12",ziele["ein_jahr"] if y=="2015" else None)
            if y=="2015":
                v["zwei"] = vergleich(profile,"24",ziele["vorher"])
            v["luecke"] = {name:mean(b["t12"][name] for b in profile.values())
                           for name in ("unten","ohne","luecke")}
            z["vergleich"][k] = v
    return out


if __name__=="__main__":
    out = rechnen()
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae"])
