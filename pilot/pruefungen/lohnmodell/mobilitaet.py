"""M.1. Prognosevergleich und Dauer niedriger Stundenlöhne ohne Reform."""
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

from . import wachstum as a, mobilpfade as p

ZIEL = p.AUS/"Ergebnisse.json"


def anteile(rows):
    return [[100*x/sum(r[1:]) for x in r[1:]] for r in rows]


def vergleich(profile,t,ziel=None):
    tab = [v["mobil"] for v in profile.values()]
    rows = [anteile(v[t]) for v in tab]
    mittel = [[mean(z[i][j] for z in rows) for j in range(3)] for i in range(2)]
    dauer = {k:mean(100*v["dauer"][t].get(k,0)/sum(v[t][0]) for v in tab)
             for k in ("aus","durch","luecke","zurueck","auf")}
    fehler = None if ziel is None else mean(abs(w-100*s) for z in rows for r,q in zip(z,ziel)
                                            for w,s in zip(r,q))
    return dict(bedingt=mittel,dauer=dauer,mae=fehler)


def rechnen():
    dateien = dict(pfade=p.AUS/"Pfade.json",referenz=a.h.ZIEL,vorher=p.VORHER,
                   basis=p.l.alt.ZIEL,auswertung=Path(a.__file__),mobilitaet=Path(__file__))
    hashes = {k:sha256(f.read_bytes()).hexdigest() for k,f in dateien.items()}
    raw,ref,alt,basis = [json.loads(dateien[k].read_bytes()) for k in ("pfade","referenz","vorher","basis")]
    plan = json.loads(p.PLAN.read_bytes())
    if (p.signatur()!=raw["signatur"] or alt["signatur"]!=p.l.signatur()
            or hashes["basis"]!=alt["sha256"]["vorher"] or hashes["referenz"]!=alt["sha256"]["referenz"]
            or raw["ziele"]!=p.b.ziele(a.g.w.eingaben()[2])):
        raise ValueError("Stand der Eingaben")
    out = dict(plan=plan,signatur=raw["signatur"],ziele=ref["ziele"],freigabe=False,
               empirisch_t12=None,kontrolle=[],zielverteilung=alt["zielverteilung"],
               zielmatrix=raw["ziele"],anpassung=raw["anpassung"],zweijahr=raw["zweijahr"],sha256=hashes)
    a.auswerten(raw,ref,alt,out,p.pfad,"L","M",basis["param"])
    for y in a.d.FENSTER:
        z = out[y]
        z["mobilitaet"] = {}
        for k,profile in z["normal"].items():
            if y=="2015":
                z["mobilitaet"][k] = {t:vergleich(profile,t,raw["ziele"][name])
                                      for t,name in (("12","ein_jahr"),("24","vorher"))}
            else:
                z["mobilitaet"][k] = {"12":vergleich(profile,"12")}
    return out


if __name__=="__main__":
    out = rechnen()
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae"])
