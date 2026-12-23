"""Interne Prüfung von P.1 auf gespeicherten Zellen, ohne erneute Parameterschätzung."""
from collections import Counter
from hashlib import sha256
import json
from math import isclose, log
from pathlib import Path
from statistics import mean

from . import hoehe as p
from . import interaktion as i
from .regel import Regel

AUS = p.p.AUS / "Kausalpruefung.json"


def gleich(x, y, name):
    if not isclose(x, y, abs_tol=1e-8, rel_tol=0):
        raise ValueError(f"{name} weicht ab ({x} gegenüber {y})")


def stufen(y, zeilen, q, eta, regeln, jobs):
    """Erwartete Euro je Ausgangsperson. Jede Stufe nutzt dieselben Hintergrundzellen."""
    werte = Counter()
    n = sum(row[-1] for row in zeilen)
    gleich(n, 720 * len(p.p.g.b.STARTS), "Kohorte")
    for _, form, cent, std, k, art, anzahl in zeilen:
        w = anzahl / n
        werte["hintergrund"] += w * cent / 100
        if form == "ohne":
            gleich(cent, 0, "Ohne Hauptjob")
            werte["ohne_job"] += w
            continue
        j = i.e.job(y, form, cent, std)
        g, deckel = j.luecken()
        if not (0 <= deckel <= g + 1e-12 and 0 <= eta[form] <= 1):
            raise ValueError("Voraussetzung der Vorzeichenprüfung")
        werte["unter_schwelle"] += w * (g > 0)
        werte["deckel_positiv"] += w * (deckel > 0)
        werte["volle_luecke"] += w * max(0, j.boden * std - cent) / 100
        werte["mit_tempo"] += w * Regel(q(13), 0, False).effekt(j, 13)[0]
        werte["mit_stunden"] += w * Regel(q(13), eta[form], False).effekt(j, 13)[0]
        werte["mit_deckel"] += w * Regel(q(13), eta[form]).effekt(j, 13)[0]
        # Zusätzliche Wechsel ersetzen jeweils einen Teil des Effekts bei Verbleib.
        zelle = (form, cent, std, k, art)
        optionen = list(i.optionen(zelle, y, 13, q, eta, regeln, jobs))
        gleich(sum(row[1] for row in optionen), 1, "Wahrscheinlichkeiten")
        basis = optionen[0][4]
        if basis < -1e-9:
            raise ValueError("Negativer Verbleibseffekt")
        for weg, anteil, _, _, euro, dh in optionen:
            if not 0 <= anteil <= 1:
                raise ValueError("Anteil außerhalb des Einheitsintervalls")
            werte["gesamt"] += w * anteil * euro
            werte["stunden"] += w * anteil * dh
            werte["verlustanteil"] += w * anteil * (euro < -1e-9)
            if weg in ("umwandlung", "teilzeit", "abgang"):
                werte[weg] += w * anteil * (euro - basis)
                if g == 0:
                    werte["wechsel_ohne_luecke"] += w * anteil
        neutral = list(i.optionen((form, cent, std, "", art), y, 13, lambda t: 0, eta, {}, jobs))
        gleich(sum(a * e for _, a, _, _, e, _ in neutral), 0, "Alle Reaktionen aus")
        gleich(sum(a * h for _, a, _, _, _, h in neutral), 0, "Stunden ohne Eingriff")
    gleich(werte["mit_deckel"] + sum(werte[k] for k in ("umwandlung", "teilzeit", "abgang")),
           werte["gesamt"], "Zerlegung")
    gleich(werte["volle_luecke"] * q(13), werte["mit_tempo"], "Tempo")
    for key in ("deckel_positiv", "wechsel_ohne_luecke", "umwandlung", "teilzeit", "abgang"):
        werte.setdefault(key, 0.)
    return dict(werte)


def pruefen():
    d = json.loads(p.ZIEL.read_bytes())
    datei = p.p.AUS / "Pfade.json"
    pfade = json.loads(datei.read_bytes())
    if d["signatur"] != p.p.signatur() or pfade["signatur"] != d["signatur"]:
        raise ValueError("P.1 und Pfade passen nicht zusammen")
    for key, path in (("pfade", datei), ("auswertung", Path(p.a.__file__)), ("hoehe", Path(p.__file__))):
        if sha256(path.read_bytes()).hexdigest() != d["sha256"][key]:
            raise ValueError(key)
    ep, fp = [json.loads(path.read_bytes()) for path in (i.e.PLAN, i.f.PLAN)]
    result = {"stand": sha256(p.ZIEL.read_bytes()).hexdigest(), "freigabe": False}
    for y in ("2015", "2022"):
        z = d[y]
        q = i.d.Verlauf(**ep["d"][y])
        jobs = i.f.zieljobs(fp, y)
        ziel = (sum(a*b for a,b,_ in jobs), sum(a*log(b) for a,b,_ in jobs))
        result[y] = {"q13": q(13)}
        for key in pfade["varianten"][y]:
            profile = {}
            for name, daten in p.a.lesen(pfade, y, key, p.p.pfad).items():
                v = stufen(y, daten["test"]["t12"], q, z["eta"][key], z["regeln"][key][name], ziel)
                ref = z["profile"][key][name]["t12"]["alle"]
                for k, r in (("gesamt", "euro"), ("stunden", "stunden"), ("hintergrund", "ohne_reform")):
                    gleich(v[k], ref[r], k)
                gleich(v["gesamt"] + v["hintergrund"], ref["mit_reform"], "Reformniveau")
                profile[name] = v
            mittel = {k: mean(v[k] for v in profile.values()) for k in next(iter(profile.values()))}
            gleich(mittel["gesamt"], z["mittel"][key]["t12"]["alle"]["euro"], "Profilmittel")
            result[y][key] = dict(profile=profile, mittel=mittel, fehler=z["mae"][key])
    return result


if __name__ == "__main__":
    d = pruefen()
    AUS.write_text(json.dumps(d, indent=2, allow_nan=False) + "\n")
    for jahr in ("2015", "2022"):
        print(jahr, d[jahr]["q13"], d[jahr]["P"]["mittel"])
