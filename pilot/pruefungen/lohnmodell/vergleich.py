"""Vergleich der Regel C mit B und einfachen Referenzen. Aufruf im Projektstamm."""
from dataclasses import asdict, replace
from hashlib import sha256
import json
from math import expm1
from pathlib import Path
from statistics import mean

from .pfade import ALTER, PROFILE, abbildung, b, m, r, sammlung, t
from .regel import Regel, anpassen, antwort

AUSGABE = Path("output/forschung/regel-c")
PLAN = "4f34041e22b90f36b57e044f9992cd7c8adee86f6cb6d320405d2944458bf71f"


def lernzeilen(p15, p22, lohn, zeit, oktober):
    # Pro Reform und Profil eine Zeile. Nicht erst die beiden Pfade mitteln.
    a, b22 = [], []
    for profil in PROFILE:
        x = p15[profil][0]
        a.append((x["juni16"].linear(), lohn,
                  [(x["juni16_"+k].komponenten(), h, se)
                   for k, (h, se) in zip(("sv", "mini"), zeit)]))
        y = p22[profil][0]["okt"]
        b22.append((y.linear(), oktober[0], [(y.komponenten(), oktober[1], 1.)]))
    return a, b22


def regeln(a, b22):
    c = anpassen(a+b22)
    return dict(C=c, nur15=anpassen(a), nur22=anpassen(b22), null=Regel(0, 0),
                boden=Regel(1, 0, False), ohne_deckel=replace(c, deckel=False),
                anlauf=replace(c, anlauf=6), grenze450=c)


def werte(w, h):
    return dict(lohn=w, zeit=h, monat=w+h)


def logwerte(z, reg, paar):
    out = {}
    for key, kontrast in z.items():
        name = key.split("_")[0]
        if key.endswith("_450"):
            continue
        teile = kontrast.komponenten()
        v = dict(B=werte(*kontrast.vorher(paar)))
        for k, regel in reg.items():
            basis = teile
            if k == "grenze450":
                if key+"_450" not in z:
                    continue
                basis = z[key+"_450"].komponenten()
            v[k] = werte(*antwort(basis, regel, ALTER[name]))
        out[key] = dict(n=kontrast.n, werte=v)
    return out


def spaeter(ziel, reg, paar):
    if ziel is None:
        return None
    euro = {k: [] for k in ["B", *reg] if k != "grenze450"}
    for gruppe in ziel.values():
        if len(gruppe) != 720:
            raise ValueError("Ausgangsgruppe geändert")
        euro["B"].append(mean(j.brutto/100*expm1(sum(paar[int(vor.form=="kurz")]))
                              if j and vor and r.unter(vor) else 0. for vor, j in gruppe))
        for k in euro:
            if k != "B":
                euro[k].append(mean(reg[k].effekt(j, 13)[0] for _, j in gruppe))
    return {k: r.zusammen(v) for k, v in euro.items()}


def auswerten(pfade, reg, paar):
    return {profil: dict(fenster=logwerte(z, reg, paar), t12=spaeter(ziel, reg, paar),
                         september=sep) for profil, (z, ziel, sep) in pfade.items()}


def pruefwerte(plan, alt, q35):
    l, h = alt["lohn"], alt["zeit"]
    z = dict(juni15=dict(lohn=plan["einjahr_lohn"][0], monat=plan["einjahr_monat"][0]),
             juni16=dict(lohn=l["stunde"][0], monat=l["monat"][0]))
    for i, form in enumerate(("sv", "mini")):
        z["juni15_"+form] = dict(zeit=h["vertrag_2015"][i][0])
        z["juni16_"+form] = dict(lohn=l["stunde_gruppen"][i][0], zeit=h["vertrag_2016"][i][0],
                                 monat=l["monat_gruppen"][i][0])
    for key, name in zip(("okt", "nov", "dez"), ("oktober", "november", "dezember")):
        w, y, t0, _ = q35[name]
        z[key] = dict(lohn=w, monat=y, zeit=t0)
    return z


def fehler(wege, ziele):
    out = {}
    for name, ziel in ziele.items():
        jahr = "2015" if name.startswith("juni") else "2022"
        profile = [wege[jahr][p]["fenster"][name]["werte"] for p in PROFILE]
        out[name] = {k: {g: mean(abs(v[k][g]-soll) for v in profile)
                         for g, soll in ziel.items()} for k in profile[0]}
        out[name]["andere_reform"] = out[name]["nur22" if jahr == "2015" else "nur15"]
    return out


def bericht():
    plan = t.l.lesen(Path(__file__).with_name("plan.json"), PLAN)
    if sha256(Path(t.__file__).read_bytes()).hexdigest() != plan["transfer_sha256"]:
        raise ValueError("Übertragung B geändert")
    _, daten, paar = t.eingaben()
    alt = json.loads(r.DATEN.read_bytes())
    q35 = t.studie()
    ps = b.aufbau(list(m.panel(2015, 24)), daten)
    a, cent = abbildung(ps, plan["september_cent"])
    lern = lernzeilen(sammlung(ps, daten, b.LERNEN, int, 2015),
                      sammlung(ps, daten, b.LERNEN, cent, 2022),
                      alt["lohn"]["stunde"][0], alt["zeit"]["vertrag_2016"],
                      (q35["oktober"][0], q35["oktober"][2]))
    reg = regeln(*lern)
    print("Parameter", reg, flush=True)
    wege = {}
    for key, jahr, skala in [("2015", 2015, int), ("2022", 2022, cent),
                             ("band", 2022, lambda w: t.cent(w, "band")),
                             ("proportional", 2022, lambda w: t.cent(w, "proportional"))]:
        pfad = sammlung(ps, daten, b.STARTS, skala, jahr, key.isdigit())
        wege[key] = auswerten(pfad, reg, paar)
        print(key, "fertig", flush=True)
    ziele = pruefwerte(plan, alt, q35)
    return dict(plan=plan, starts=list(b.STARTS), lernstarts=list(b.LERNEN),
                parameter={k: asdict(v) for k, v in reg.items()}, exponent=a,
                ziel=ziele, pfade=wege, absolut=fehler(wege, ziele),
                freigabe=False, empirisch_t12=None)


if __name__ == "__main__":
    AUSGABE.mkdir(exist_ok=True, parents=True)
    (AUSGABE/"Ergebnisse.json").write_text(json.dumps(bericht(), indent=2, allow_nan=False,
                                          ensure_ascii=False)+"\n", encoding="utf-8")
