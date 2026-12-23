"""Direkt im Juni 2014 beginnen. Andere Kohorte, nur zur Kontrolle der Zeitübertragung."""
import json
from pathlib import Path
from statistics import mean

from . import bevoelkerung as b
from . import reaktionen as r
from .modell import OHNE, ZIEL, panel, verlauf

MONATE = r.MONATE[r.BASIS+1:]
AUSGABE = Path("output/forschung/bevoelkerung")


def lauf(ps, markt, paar, start):
    u = r.umgebung(start, 24)
    gewinn, abgang, vorher = [], [], []
    for p in ps:
        h = p.vor[-1][0]
        if r.unter(h):
            # Die ersten acht Monate entfallen. Die Zeitreihe der Personenlose beginnt neu.
            folge = list(verlauf(p, start, OHNE, u, monate=MONATE, markt=markt))
            gewinn.append(r.uebertragen(h, folge[MONATE.index(ZIEL)], paar)[0])
            abgang.append(not folge[-1])
        juni = list(verlauf(p, start, OHNE, u, monate=r.MONATE[:r.BASIS+1], markt=markt))[-1]
        if juni and r.unter(juni[0]):
            vorher.append(juni[0])
    return mean(gewinn), mean(abgang), vorher


def bericht():
    d = json.loads(b.DATEN.read_text(encoding="utf-8"))
    d["jahr"] = b.jahresprobe(d)
    ps = b.aufbau(list(panel(2015, 24)), d)
    paar = r.gruppenpfad(json.loads(r.DATEN.read_text(encoding="utf-8")))
    out = {}
    for key in ["bonin", "burauel", "jahr"]:
        markt = b.Markt(d[key], ps)
        werte = [lauf(ps, markt, paar, s) for s in b.STARTS]
        out[key] = dict(direkt_januar_gruppe=r.zusammen([x for x, _, _ in werte]),
                        direkt_ohne_job=mean(y for _, y, _ in werte),
                        fortgeschrieben=b.groessen([j for _, _, jobs in werte for j in jobs], d["wochen"]))
    return dict(status="Künstliche Gegenprobe, anderer Stichtag", freigabe=False, profile=out)


if __name__ == "__main__":
    AUSGABE.mkdir(exist_ok=True, parents=True)
    (AUSGABE / "Stichtag.json").write_text(json.dumps(bericht(), ensure_ascii=False,
            allow_nan=False, indent=2)+"\n", encoding="utf-8")
