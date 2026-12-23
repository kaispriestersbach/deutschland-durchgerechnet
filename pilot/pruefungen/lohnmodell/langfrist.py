"""G.1. Sensitivität mit dem Einjahreswert aus Sauer et al. und separatem Zweijahresvergleich."""
from copy import deepcopy
from hashlib import sha256
import json

from .normal import auswerten, bilanz, g, e, f

ZIEL = g.AUS/"Langfrist.json"


def anpassen(matrix,quote):
    mat = deepcopy(matrix)
    row = mat["jahr"][2]
    faktor = quote/sum(row[:2])
    if not 0<quote<1-row[3]:
        raise ValueError("Unmögliche Zielquote")
    row[:3] = [row[0]*faktor,row[1]*faktor,1-row[3]-quote]
    del mat["n"]
    mat["monat"] = g.b.monatlich([[100*t for t in r] for r in mat["jahr"]],12)
    mat["zwei"] = g.b.potenz(mat["monat"],24)
    return mat


def rechnen():
    pfad = g.AUS/"Ergebnisse.json"
    out = json.loads(pfad.read_bytes())
    plan = out["plan"]
    fplan = json.loads(f.PLAN.read_bytes())
    if (out["sha256"]["f"]!=sha256((g.w.AUS/"Ergebnisse.json").read_bytes()).hexdigest()
            or plan!=json.loads(g.PLAN.read_bytes()) or out["tempo"]!=json.loads(e.PLAN.read_bytes())["d"]):
        raise ValueError("G.1 neu auswerten")
    dp, alt, daten, _ = g.w.eingaben()
    gew = g.d.gewichte(dp)
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,alt["september_cent"])
    mat = anpassen(out["niedrig"]["matrizen"],fplan["sauer"]["jahr"])
    neu = dict(matrizen=mat,quelle=fplan["sauer"],sha256=sha256(pfad.read_bytes()).hexdigest())
    for y,namen in g.d.FENSTER.items():
        jahr = int(y)
        teil = ps if jahr==2015 else g.start22(ps,cent)
        kalender = sorted({t for k in namen for t in gew[k]})
        neu[y] = {}
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,mat["monat"],int if jahr==2015 else cent)
            z = {k:g.sammeln(teil,markt,jahr,seeds,kalender,k=="lernen")
                 for k,seeds in (("lernen",g.b.LERNEN),("test",g.b.STARTS))}
            markt.angebot.cache_clear()
            vorher = out["niedrig"][y][profil]["varianten"]["F"]
            neu[y][profil] = auswerten(z,y,gew,plan["eta"][y],g.d.Verlauf(**out["tempo"][y]),fplan,vorher)
            print(y,profil,flush=True)
    neu["bilanz"] = {k:bilanz(neu,out["ziele"],k) for k in ("F","G","fest","sofort","ohne_zusatz")}
    return neu


if __name__=="__main__":
    ergebnis = rechnen()
    ZIEL.write_text(json.dumps(ergebnis,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(ergebnis["bilanz"]["G"])
