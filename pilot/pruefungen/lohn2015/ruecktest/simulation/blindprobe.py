"""Synthetische Blindprobe für F1 mit getrennten Dateien und reproduzierbarer Öffnung."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

SCHRITTE = ("planen", "ziehen", "messen", "oeffnen")


def kodieren(daten):
    return (json.dumps(daten, sort_keys=True, allow_nan=False, ensure_ascii=False,
                       separators=(",", ":"))+"\n").encode()


def rechenstand():
    basis = Path(__file__).resolve().parent
    dateien = ("blindprobe.py", "blindverfahren.py", "modell.py", "vergleich.py",
               "unsicherheit.py", "../pruefen.py", "../../../../f1/pruefen.py",
               "../../../../f1/plan.json")
    return {name: sha256((basis/name).read_bytes()).hexdigest() for name in dateien}


def sichern(pfad, inhalt):
    try:
        with pfad.open("xb") as datei:
            datei.write(inhalt)
    except FileExistsError:
        if pfad.read_bytes() != inhalt:
            raise ValueError(f"{pfad.name} weicht ab. Für neue Versuche leeren Ordner wählen.")
    return sha256(inhalt).hexdigest()


def lesen(ordner, name, soll):
    inhalt = (ordner/name).read_bytes()
    if sha256(inhalt).hexdigest() != soll:
        raise ValueError(f"Prüfsumme für {name} weicht ab")
    return inhalt


def planen(ordner, kurz):
    from .blinddaten import basis
    from .blindverfahren import prognose, DRIFT, UEBERTRAGUNG
    daten = basis()
    pruefung = prognose(daten, 4 if kurz else 128)
    plan = dict(laeufe=4 if kurz else 2000, prognose=pruefung,
                basis=sichern(ordner/"basis.json", kodieren(daten)),
                ziel="2016-01", vorziehen="2014-12", niveau=.025,
                verfahren="F1 Kunstprobe 1.0", rechenstand=rechenstand(),
                drift_cent=DRIFT, uebertragung_cent=UEBERTRAGUNG, empirisch=None, freigabe=False)
    sichern(ordner/"abgabe.json", kodieren(plan))


def ziehen(ordner, seed):
    from . import blinddaten
    abgabe = (ordner/"abgabe.json").read_bytes()
    plan = json.loads(abgabe)
    if plan["rechenstand"] != rechenstand() or kodieren(blinddaten.basis()) != lesen(
            ordner, "basis.json", plan["basis"]):
        raise ValueError("Ausgangspunkt für die Ziehung geändert")
    ziel = bytearray()
    schluessel = bytearray(kodieren(dict(seed=seed)))
    for beobachtung, wahrheit in blinddaten.ziehen(seed, plan["laeufe"]):
        ziel.extend(kodieren(beobachtung))
        schluessel.extend(kodieren(wahrheit))
    siegel = dict(generator=sha256(Path(blinddaten.__file__).read_bytes()).hexdigest(),
                  abgabe=sha256(abgabe).hexdigest(),
                  ziel=sichern(ordner/"ziel.jsonl", ziel),
                  wahrheit=sichern(ordner/"wahrheit.jsonl", schluessel))
    sichern(ordner/"siegel.json", kodieren(siegel))


def messen(ordner):
    """Dieser Schritt benötigt keinen Schlüssel, keinen Generator und keinen Zufallsstart."""
    from .blindverfahren import Auswertung
    siegel = json.loads((ordner/"siegel.json").read_bytes())
    plan = json.loads(lesen(ordner, "abgabe.json", siegel["abgabe"]))
    if plan["rechenstand"] != rechenstand():
        raise ValueError("Rechenstand seit Abgabe geändert")
    analyse = Auswertung(json.loads(lesen(ordner, "basis.json", plan["basis"])))
    ziel = lesen(ordner, "ziel.jsonl", siegel["ziel"])
    reihen = bytearray()
    for zeile in ziel.splitlines():
        reihen.extend(kodieren(analyse.messen(json.loads(zeile))))
    protokoll = dict(siegel=siegel, messung=sichern(ordner/"messung.jsonl", reihen))
    sichern(ordner/"protokoll.json", kodieren(protokoll))


def statistik(x):
    return dict(mittel=mean(x), mcse=stdev(x)/sqrt(len(x)))


def fehler(werte, modell, referenz):
    if not werte:
        return None
    return dict(n=len(werte), mae_m_cent=statistik([abs(modell-x) for x in werte]),
                mae_r1_cent=statistik([abs(referenz-x) for x in werte]),
                vorteil_m_cent=statistik([abs(referenz-x)-abs(modell-x) for x in werte]))


def diagnose(paare, prognose):
    brutto = [x["brutto_cent"] for x, _ in paare if x["brutto_cent"] is not None]
    wirkung = [w["wirkung_cent"] for _, w in paare]
    bericht = dict(n=len(paare), fehlt=mean(x["fehlt"] for x, _ in paare),
                   null=mean(x["null"] for x, _ in paare),
                   wirkung_cent=statistik(wirkung),
                   verdienst=fehler(brutto, prognose["m_cent"], prognose["r1_cent"]),
                   modellwirkung=fehler(wirkung, prognose["m_wirkung_cent"],
                                        prognose["r1_wirkung_cent"]),
                   vorzeichen_freigegeben=sum(x["kausale_richtung"] is not None for x, _ in paare))
    for band in ("haupt", "fern", "vorlauf"):
        daten = [(x[band], w["wirkung_cent"]) for x, w in paare if x[band] is not None]
        if not daten:
            bericht[band] = None
            continue
        zeile = bericht[band] = dict(n=len(daten), c_cent=statistik([t["c"] for t, _ in daten]),
                                      null_ausserhalb=statistik([int(t["lo"] > 0 or t["hi"] < 0)
                                                                 for t, _ in daten]))
        if band != "vorlauf":
            zeile.update(bias_cent=statistik([t["c"]-w for t, w in daten]),
                         abdeckung=statistik([int(t["lo"] <= w <= t["hi"]) for t, w in daten]),
                         gegenrichtung=statistik([int((t["lo"] > 0 and w < 0)
                                                     or (t["hi"] < 0 and w > 0))
                                                  for t, w in daten]) if all(wirkung) else None)
    bericht["huelle"] = None
    if bericht["haupt"]:
        abdeckung, richtung = [], []
        for x, w in paare:
            h = x["huelle"]
            if h:
                abdeckung.append(int(h["unten_cent"] <= w["wirkung_cent"] <= h["oben_cent"]))
                richtung.append(int(h["richtung"] is not None))
        bericht["huelle"] = dict(abdeckung=statistik(abdeckung), richtung=statistik(richtung))
    return bericht


def oeffnen(ordner):
    from . import blinddaten
    protokoll = json.loads((ordner/"protokoll.json").read_bytes())
    siegel = protokoll["siegel"]
    plan = json.loads(lesen(ordner, "abgabe.json", siegel["abgabe"]))
    if (plan["rechenstand"] != rechenstand() or
            siegel["generator"] != sha256(Path(blinddaten.__file__).read_bytes()).hexdigest()):
        raise ValueError("Verfahren oder Generator geändert")
    lesen(ordner, "basis.json", plan["basis"])
    ziel = lesen(ordner, "ziel.jsonl", siegel["ziel"]).splitlines()
    messung = lesen(ordner, "messung.jsonl", protokoll["messung"]).splitlines()
    wahrheit = lesen(ordner, "wahrheit.jsonl", siegel["wahrheit"]).splitlines()
    start = json.loads(wahrheit.pop(0))
    if not (len(ziel) == len(messung) == len(wahrheit) == plan["laeufe"]*len(blinddaten.WELTEN)):
        raise ValueError("Unvollständige Probe")
    gruppen, zwillinge = defaultdict(list), {}
    erwartet = {(i, fall) for i in range(plan["laeufe"]) for fall in blinddaten.WELTEN}
    for roh, rechnung, schluessel in zip(ziel, messung, wahrheit):
        w = json.loads(schluessel)
        lauf, fall = w["lauf"], w["fall"]
        if (lauf, fall) not in erwartet:
            raise ValueError("Doppelter oder unzulässiger Fall")
        erwartet.remove((lauf, fall))
        gruppen[fall].append((json.loads(rechnung), w))
        if fall in ("untergrenze", "zwilling"):
            if lauf in zwillinge:
                alt, vorher, wirkung = zwillinge.pop(lauf)
                if (alt != roh or vorher != rechnung or wirkung*w["wirkung_cent"] >= 0):
                    raise ValueError("Gegenprobe auf identische Beobachtungen fehlgeschlagen")
            else:
                zwillinge[lauf] = (roh, rechnung, w["wirkung_cent"])
    ergebnis = dict(plan=plan, seed=start["seed"],
                    n=len(ziel), zwillingspaare=plan["laeufe"], protokoll=protokoll,
                    versuche={k: diagnose(gruppen[k], plan["prognose"]) for k in blinddaten.WELTEN},
                    empirisch=None, freigabe=False, unabhaengig_verblindet=False)
    sichern(ordner/"ergebnis.json", (json.dumps(ergebnis, indent=2, allow_nan=False,
                                                ensure_ascii=False)+"\n").encode())
    return ergebnis


def laufen(ordner, *, schritt="alle", kurz=False, seed=2015):
    ordner.mkdir(parents=True, exist_ok=True)
    schritte = {"planen": lambda: planen(ordner, kurz), "ziehen": lambda: ziehen(ordner, seed),
                "messen": lambda: messen(ordner), "oeffnen": lambda: oeffnen(ordner)}
    for name in SCHRITTE if schritt == "alle" else [schritt]:
        ergebnis = schritte[name]()
    return ergebnis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--schritt", choices=("alle", *SCHRITTE), default="alle")
    parser.add_argument("--kurz", action="store_true", help="Vier statt 2.000 Läufe im Plan")
    parser.add_argument("--seed", type=int, default=2015, help="Startwert beim Ziehen")
    args = parser.parse_args()
    laufen(args.ausgabe, schritt=args.schritt, kurz=args.kurz, seed=args.seed)
