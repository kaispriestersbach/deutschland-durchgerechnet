"""H.1. Vollständige Lernfenster auf den Hintergrundpfaden der Rechnung G."""
import gzip
from hashlib import sha256
import json
from pathlib import Path

from . import normalpfade as g

AUS = Path("output/forschung/stundenneu")
ROH = AUS / "Lernen.json.gz"


def lernen(pfade):
    plan = json.loads(g.PLAN.read_bytes())
    if (pfade["plan"] != plan or pfade["quelle"] != sha256((g.ORT/"normalpfade.py").read_bytes()).hexdigest()
            or set(g.b.LERNEN) & set(g.b.STARTS)):
        raise ValueError("G.1-Pfade oder Zufallsstarts prüfen")
    dp, alt, daten, _ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,alt["september_cent"])
    mat = g.matrizen(plan,"niedrig")["monat"]
    out = dict(starts=list(g.b.LERNEN), quelle=pfade["quelle"])
    for y,namen in g.d.FENSTER.items():
        teil = ps if y=="2015" else g.start22(ps,cent)
        kalender = sorted({t for k in namen for t in g.d.gewichte(dp)[k]})
        out[y] = {}
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,mat,int if y=="2015" else cent)
            # False wählt die volle Beobachtungsdauer. Ausschließlich Lernstarts.
            z = g.sammeln(teil,markt,int(y),g.b.LERNEN,kalender,False)
            markt.angebot.cache_clear()
            ref = pfade["niedrig"][y][profil]["lernen"]
            ende = 6 if y=="2015" else 3
            if (z["n"] != ref["n"] or z["ziel"] != ref["ziel"] or
                    [[x,k[:ende]] for x,k in z["kandidaten"]] != ref["kandidaten"]):
                raise ValueError("Lernpfade weichen von G ab")
            out[y][profil] = {k:z[k] for k in ("studie","kandidaten","n")}
            print(y,profil,flush=True)
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    raw = g.ROH.read_bytes()
    out = lernen(json.loads(gzip.decompress(raw)))
    out["g"] = sha256(raw).hexdigest()
    ROH.write_bytes(gzip.compress(json.dumps(out,separators=(",",":")).encode(),
                                  compresslevel=4,mtime=0))
