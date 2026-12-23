"""Einmalige Vektorauslesung für O.1. PDF-Dateien und PyMuPDF nur hier erforderlich."""
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

ORT = Path(__file__).parent
PLAN = ORT/"lohnstarrheit.json"
WERTE = ORT/"lohnanteile.json"


def lesen(datei,quelle,seite):
    import fitz
    if sha256(datei.read_bytes()).hexdigest()!=quelle["sha256"]:
        raise ValueError(datei)
    with fitz.open(str(datei)) as doc:
        return doc[seite-1].get_drawings()


def deutsch(zeichnungen):
    rahmen = [a["rect"] for a in zeichnungen if a["type"]=="f"]
    if len(rahmen)!=22:
        raise ValueError("Jahresgrafiken")
    jahre = {}
    for jahr,box in enumerate(rahmen[9:],1985):
        werte = [0.]*101
        for a in zeichnungen:
            b = a["rect"]
            if a["type"]!="fs" or abs(b.y1-box.y1)>.05 or not box.x0-.01<b.x0<box.x1:
                continue
            j = round((b.x0+b.x1-box.x0-box.x1)*50.5/box.width)+50
            if not 0<=j<=100 or werte[j]:
                raise ValueError("Klasse")
            werte[j] = round(16*b.height/box.height,5)
        if not 99<sum(werte)<101 or not 1<werte[50]<12:
            raise ValueError(jahr)
        jahre[str(jahr)] = werte
    return jahre


def usa(zeichnungen):
    rauten = [a["rect"] for a in zeichnungen if a["type"]=="f"]
    linien = [a["rect"].y0 for a in zeichnungen if a["type"]=="s" and a["color"][0]>.9]
    if len(rauten)!=42 or len(linien)!=10:
        raise ValueError("Panel")
    def lesen(j,lo,hi):
        a,b = linien[5*j:5*j+5:4]
        return [round(lo+(a-(r.y0+r.y1)/2)*(hi-lo)/(a-b),4) for r in rauten[j*21:j*21+4]]
    return dict(plus=lesen(0,40,80),minus=lesen(1,.5,2.5))


if __name__=="__main__":
    plan = json.loads(PLAN.read_bytes())
    root = Path("output/forschung/lohnstarrheit/quellen")
    d = deutsch(lesen(root/"bauer.pdf",plan["de"],36))
    us = usa(lesen(root/"adp.pdf",plan["us"],68))
    WERTE.write_text(json.dumps(dict(de=d,us=us))+"\n")
    for x in (list(d.values()),list(d.values())[5:8]):
        print([mean(sum(r[s])/sum(r)*100 for r in x) for s in (slice(50),slice(50,51),slice(51,None))])
    print(us,mean(us["minus"]),mean(us["plus"]))
