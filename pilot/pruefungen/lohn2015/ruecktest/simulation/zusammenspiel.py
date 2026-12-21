"""Diagnose der Steuer- und Transferwechsel im Elternraster. Beträge in Cent."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path

from . import budgetabgleich as b, kizpruefung as kiz, steuerabgleich as st, transfers as t


def berechnen(f, steuer):
    """Erneute Bedarfsprüfung bei vorgegebenem Steuerabzug, unverändertem WoGG-Einkommen."""
    typ = b.TYPEN[f.typ]
    if not typ.kind or len(f.jobs) != 1 or type(steuer) is not int or steuer < 0:
        raise ValueError("Nur Elternraster und nichtnegative Steuerlast in Cent")
    paar = bool(typ.zweit_cent)
    loehne = f.jobs+((typ.zweit_cent,) if paar else ())
    personen = [t.person(f.jahr,f.monat,(x,),4 if paar else 2,True) for x in loehne]
    brutto = sum(loehne)
    teile = [t.rund(steuer*loehne[0],brutto)]
    if paar:
        teile.append(steuer-teile[0])
    betraege = [p.brutto-p.beitraege-last-t.freibetrag(p.brutto,True)
                for p,last in zip(personen,teile)]
    if min(betraege) < 0:
        raise ValueError("Steueraufteilung verändert die Anrechnung")
    netto = brutto-sum(p.beitraege for p in personen)-steuer
    frei = 0 if paar else (60000 if f.jahr == 2015 else 132000)
    y = t.rund(max(0,sum(p.wogg_jahr for p in personen)-frei),12)
    wg = t.wohngeld(f.jahr,len(personen)+1,f.stufe,f.kalt,y)
    k = kiz.pruefen(f.jahr,paar,f.warm,brutto,sum(betraege),wg,status="beantragt")
    rest = k["restbedarf_voll"]
    alg = 0
    if rest:
        alg = rest+wg+k["vor_deckung"]
        wg = 0
    budget = netto+t.kindergeld(f.jahr,f.monat)[1]+alg+wg+k["kiz"]-f.warm
    return dict(budget=budget, alg=alg, wg=wg, kiz=k["kiz"], grenze=k["grenze"],
                anrechnung=sum(betraege), pfad=b.pfad(alg,wg,k["kiz"]))


def zeilen(quelle, ordner):
    panel = b.panel()
    signatur = b.fingerabdruck(quelle,panel)
    if json.loads((quelle/"referenz.json").read_text(encoding="utf-8")) != signatur:
        raise ValueError("B-Referenzen verändert")
    referenz = b.einlesen(quelle,panel,"extern")
    nachweis = json.loads((ordner/"ergebnis.json").read_text(encoding="utf-8"))["tabellen"]
    result = []
    for jahr, stufe, teil in kiz.gruppen():
        pfad = ordner/f"{jahr}-{int(stufe)}-beides.tsv"
        if sha256(pfad.read_bytes()).hexdigest() != nachweis[pfad.name]:
            raise ValueError("KiZ-Gegenrechnung verändert")
        with pfad.open(encoding="utf-8") as datei:
            probe = b.summieren(teil,csv.DictReader(datei,delimiter="\t"))
        for i,f in teil.items():
            r = b.vergleich(i,"raster",f,referenz[i])
            alt = berechnen(f,-r["projekt_steuer"])
            neu = berechnen(f,-r["extern_steuer"])
            if (alt["budget"] != r["projekt_cent"] or alt["pfad"] != r["pfad_projekt"]
                    or st.rechnung(f)[0]["solibasis"] != -r["extern_steuer"]
                    or probe[i]["ils_tax"] != referenz[i]["ils_tax"]
                    or b.cent(probe[i]["temp_77_s"]) != neu["grenze"]):
                raise ValueError(f"Widersprüchliche Ausgangsrechnung {i}")
            result.append(dict(id=i, jahr=jahr, monat=f.monat, typ=f.typ, warm=f.warm,
                               kalt=f.kalt, stufe=f.stufe, brutto=r["brutto"],
                               original=r["extern_cent"], angeglichen=b.cent(probe[i]["ils_dispy"])-f.warm,
                               projekt=alt["budget"], fix=alt["budget"]+r["extern_steuer"]-r["projekt_steuer"],
                               neu=neu["budget"], pfad_alt=alt["pfad"], pfad_neu=neu["pfad"],
                               kiz_neu=neu["kiz"], wg_neu=neu["wg"], alg_neu=neu["alg"],
                               kiz_extern=b.cent(probe[i]["bchot_s"]),
                               wg_extern=b.cent(probe[i]["bho00_s"]),
                               alg_extern=b.cent(probe[i]["bunnc_s"]+probe[i]["bsaot_s"]),
                               grenze=neu["grenze"], vor=alt["anrechnung"], nach=neu["anrechnung"]))
    if len(result) != 3180 or len({z["id"] for z in result}) != len(result):
        raise ValueError("Unvollständiges Elternraster")
    return sorted(result,key=lambda z:z["id"])


def pruefen(rows, projekt, extern):
    paare = b.schritte([dict(z,projekt_cent=z[projekt],extern_cent=z[extern]) for z in rows])
    return dict(n=len(rows), schritte=len(paare), mae_cent=b.statistik(
        [z[projekt]-z[extern] for z in rows])["mae_cent"],
        gegenlaeufig=sum(p["gegenlaeufig"] for p in paare),
        davon_beide_ueber_euro=sum(p["gegenlaeufig"] and min(abs(p["projekt_cent"]),
                                      abs(p["extern_cent"])) > 100 for p in paare),
        nur_eine_null=sum((p["projekt_cent"]==0)!=(p["extern_cent"]==0) for p in paare),
        paare=[[p["von"],p["bis"]] for p in paare if p["gegenlaeufig"]])


def beitrag(rows, paare):
    """Diagnose je Rechenschritt bei festgehaltenen übrigen Posten."""
    lookup = {z["id"]: z for z in rows}
    faelle = []
    for i, j in paare:
        a, b1 = lookup[i], lookup[j]
        def delta(name):
            return b1[name]-a[name]
        p, e = delta("neu"), delta("angeglichen")
        if p*e >= 0:
            raise ValueError("Keine entgegengesetzten Vorzeichen")
        posten = {k: delta(k+"_neu")-delta(k+"_extern") for k in ("wg","kiz","alg")}
        faelle.append(dict(von=i,bis=j,projekt_cent=p,extern_cent=e,
                           beitraege_cent=posten, rest_cent=p-e-sum(posten.values()),
                           gleiches_vorzeichen_nach_tausch=[k for k,d in posten.items()
                                                          if (p-d)*e > 0]))
    return faelle


def laufen(quelle, ordner, ziel):
    rows = zeilen(quelle,ordner)
    ziel.mkdir(parents=True,exist_ok=True)
    bilanz = {}
    for typ in ("alle","ein_elternteil","paar_teil","paar_voll"):
        teil = [r for r in rows if typ=="alle" or r["typ"]==typ]
        bilanz[typ] = {e:{p:pruefen(teil,p,e) for p in ("projekt","fix","neu")}
                       for e in ("original","angeglichen")}
    bericht = dict(freigabe=False,empirisch=None,bilanz=bilanz,
                   abweichungen=beitrag(rows,bilanz["alle"]["angeglichen"]["neu"]["paare"]),
                   pfadwechsel=sum(z["pfad_alt"] != z["pfad_neu"] for z in rows))
    with (ziel/"konten.csv").open("w",newline="",encoding="utf-8") as datei:
        writer = csv.DictWriter(datei,fieldnames=rows[0],delimiter=";")
        writer.writeheader()
        writer.writerows(rows)
    (ziel/"ergebnis.json").write_text(json.dumps(bericht,indent=2)+"\n",encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("quelle","kiz","ziel"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    laufen(args.quelle,args.kiz,args.ziel)
