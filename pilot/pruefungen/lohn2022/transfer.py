"""Eingefrorene Gruppenregel von 2015. Erst simulieren, dann öffentliche Prüfwerte lesen."""
from dataclasses import replace
from hashlib import sha256
import json
from math import exp, log
from pathlib import Path
from statistics import mean

from ..lohn2015.ruecktest.simulation import bevoelkerung as b, modell as m, reaktionen as r
from . import pruefen as l

ORT = Path(__file__).resolve().parent
PILOT = ORT.parents[1]
AUSGABE = Path("output/forschung/transfer2022")
PLAN = "098b03676ebe7795b56741b6b5046524bfe43add94c10ae3854adc2be0e7ed39"
Q35 = "3bc435f6d8c0bc7340b78dfc86e81e2f522234f25294f7b1d185af82239b69ca"
F1 = "cad5ecb5d0428a0f0df9d8a4cb555e51d15f621ee4f784d6a4611b669dbd7356"
ZIELE = ("lohn", "monat", "zeit", "verbleib")
# Relative Modellzeit. T ist hier Oktober 2022, T+12 Oktober 2023.
MONATE = m.NACH[m.NACH.index(m.T)-2:]


def eingaben():
    plan = l.lesen(ORT / "transferplan.json", PLAN)
    for name, soll in plan["sha256"].items():
        if sha256((b.DATEN.parent / name).read_bytes()).hexdigest() != soll:
            raise ValueError("2015er Modell geändert: " + name)
    l.lesen(PILOT / "f1/plan.json", F1)
    f6 = l.lesen(PILOT / "f6/plan.json", l.PLAN)
    if list(b.STARTS) != plan["starts"] or len(MONATE) != 15 or MONATE[2] != m.T:
        raise ValueError("Zeit oder Zufallsstarts geändert")
    if [f6["stufen"][k]["cent"] for k in ("juli", "oktober")] != [1045, 1200]:
        raise ValueError("Falsche Lohnstufe")
    return (plan, json.loads(b.DATEN.read_bytes()),
            r.gruppenpfad(json.loads(r.DATEN.read_bytes())))


def cent(w, skala):
    """Nur die Auswertung in 2022er Cent. Übergänge bleiben im originalen Zustandsraum."""
    if skala == "proportional":
        return max(1045, round(w * 1200 / 850))
    if skala != "band":
        raise ValueError("Unbekannte Skala")
    if w < 850:
        return 1045 + (w - 300) * 155 // 550
    if w < 1000:
        return 1200 + (w - 850) * 100 // 150
    return 1300 + round((w - 1000) * 1200 / 850)


def basis(ps, skala):
    # Die Grenze für Minijobs gilt für die regelmäßigen Basisstunden im Juli.
    def start(j):
        if j.form == "kurz":
            return replace(j, zeit=min(j.zeit, 45000 // cent(j.satz, skala)))
        return j
    return [replace(p, vor=p.vor[:-1] + (tuple(map(start, p.vor[-1])),)) for p in ps]


def vergleich(vor, jobs, paar, skala):
    """Gleicher Betrieb und gleicher Zufallspfad. Wachstumsdifferenz B minus ohne Oktober."""
    if not jobs or vor.betrieb != jobs[0].betrieb:
        return None
    h = jobs[0]
    w, t = paar[int(vor.form == "kurz")] if r.unter(vor) else (0., 0.)
    boden = max(0., log(1200 / cent(h.satz, skala)))
    return (100*w, 100*(w+t), 100*t, 100*boden, int(vor.form == "kurz"),
            int(cent(h.satz, skala)*exp(w) < 1200))


def person(vor, jobs, paar, skala):
    neu = tuple(replace(j, satz=cent(j.satz, skala)) for j in jobs)
    euro, zeit = r.uebertragen(vor, neu, paar)
    return (euro, zeit, int(not neu), m.brutto(neu)/100)


def lauf(ps, markt, paar, start, skala):
    u = m.schocks(start, 24)
    gruppen = [[], []]
    nenner = [0, 0]
    spaeter, september = [], []
    for p in ps:
        h = p.vor[-1][0]
        if cent(h.satz, skala) >= 1300:
            continue
        i = int(not r.unter(h))
        nenner[i] += 1
        pfad = m.verlauf(p, start, m.OHNE, u, monate=MONATE, markt=markt)
        for k, jobs in enumerate(pfad, 1):
            if k == 2 and jobs:
                w = cent(jobs[0].satz, skala)
                if 1045 <= w < 1200:
                    september.append(w/100)
            if k == 3:
                fall = vergleich(h, jobs, paar, skala)
                if fall is not None:
                    gruppen[i].append(fall)
                if i == 1:
                    break
            if k == 15:
                spaeter.append(person(h, jobs, paar, skala))
    if not all(gruppen) or len(spaeter) != nenner[0]:
        raise ValueError("Leere Zelle oder unvollständiges Panel")
    # Beide Gruppen jeweils mit demselben Pfad ohne Oktober vergleichen.
    # B ändert weder Betrieb noch Austritte. Der Netto-Verbleibskontrast ist daher null.
    unten, oben = [[mean(x) for x in zip(*gruppe)] for gruppe in gruppen]
    w, y, t, boden = [a-c for a, c in zip(unten[:4], oben[:4])]
    euro, zeit, ohne, brutto = map(mean, zip(*spaeter))
    return dict(start=start, september_euro=mean(september), n=nenner, geblieben=list(map(len, gruppen)),
                mini=unten[4], unter_12=unten[5],
                regeln=dict(B=[w, y, t, 0.], null=[0.]*4, nur_lohn=[w, w, 0., 0.],
                            boden=[boden, boden, 0., 0.]),
                oktober_2023=dict(euro=euro, zeit=zeit, ohne=ohne, brutto_ohne=brutto))


def simulation():
    plan, daten, paar = eingaben()
    ps = b.aufbau(list(m.panel(2015, 24)), daten)
    modelle = {}
    for skala in ("band", "proportional"):
        gruppe = basis(ps, skala)
        for profil in ("bonin", "burauel"):
            markt = b.Markt(daten[profil], gruppe)
            laeufe = [lauf(gruppe, markt, paar, s, skala) for s in plan["starts"]]
            regeln = {key: list(map(mean, zip(*(x["regeln"][key] for x in laeufe))))
                      for key in laeufe[0]["regeln"]}
            modelle[skala+"_"+profil] = dict(
                regeln=regeln, mini=mean(x["mini"] for x in laeufe),
                september_euro=mean(x["september_euro"] for x in laeufe),
                unter_12=mean(x["unter_12"] for x in laeufe),
                oktober_2023={k: mean(x["oktober_2023"][k] for x in laeufe)
                              for k in laeufe[0]["oktober_2023"]},
                laeufe=laeufe)
    return dict(plan=plan, paar=paar, reihenfolge=ZIELE, modelle=modelle,
                logpunkte_nach_form=[[100*w, 100*(w+t), 100*t] for w, t in paar],
                freigabe=False, empirisch_t12=None)


def studie():
    q = l.lesen(PILOT / "f6/pruefwerte.json", Q35)["Q35"]
    # IZA DP 17575, Tab. B1 Fortsetzung (PDF-Seite 39). Gleiche Referenz für alle drei.
    zeilen = dict(oktober=q["oktober_juli"],
                  november=[.0589, .0448, -.0141, -.0112],
                  dezember=[.0617, .0503, -.0114, -.0235])
    return {k: [round(100*(a-c), 8) for a, c in zip(z, q["september_juni"])]
            for k, z in zeilen.items()}


def bandprobe(paar):
    z = l.lesen(ORT / "tabellen.json", l.TABELLE)["destatis"]["zeilen"]
    reihen = {}
    for form, daten in z.items():
        juli, okt = daten["monat_euro"][1:]
        konstant = juli * 1200 / 1045
        zeit = paar[int(form == "Minijob")][1]
        reihen[form] = dict(ist=okt, konstant=konstant, stunden_B=konstant*exp(zeit),
                           stunden_juli=daten["woche_zehntelstunden"][1]/10,
                           stunden_okt=daten["woche_zehntelstunden"][2]/10,
                           stunden_modell=daten["woche_zehntelstunden"][1]/10*exp(zeit))
    mae = {k: mean(abs(x[k]-x["ist"]) for x in reihen.values())
           for k in ("konstant", "stunden_B")}
    return dict(jobs=reihen, mae=mae)


def pruefen(sim):
    ziel = studie()
    fehler = {}
    for name, modell in sim["modelle"].items():
        fehler[name] = {}
        for regel, werte in modell["regeln"].items():
            diff = {k: [x-y for x, y in zip(werte, z)] for k, z in ziel.items()}
            fehler[name][regel] = dict(delta=diff,
                mae_je_ziel=[mean(map(abs, spalte)) for spalte in zip(*diff.values())])
    return dict(q35=ziel, abweichung=fehler, destatis=bandprobe(sim["paar"]))


def speichern(name, daten):
    (AUSGABE / name).write_text(json.dumps(daten, indent=2, ensure_ascii=False,
                                             allow_nan=False)+"\n", encoding="utf-8")


if __name__ == "__main__":
    AUSGABE.mkdir(exist_ok=True, parents=True)
    sim = simulation()
    speichern("Modell.json", sim)
    speichern("Vergleich.json", pruefen(sim))
