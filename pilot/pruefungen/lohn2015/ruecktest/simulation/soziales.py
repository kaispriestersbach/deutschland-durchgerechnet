"""Gepaarte Kunstverläufe für Geld und Zeit. Keine Befragungswerte oder Gewichtung."""
import argparse
import json
from collections import Counter
from dataclasses import replace
from functools import lru_cache
from itertools import groupby
from math import sqrt
from pathlib import Path
from statistics import stdev
from typing import NamedTuple

from . import gruppen, haushalte, modell, recht, transfers


MONATE = modell.NACH[modell.NACH.index(modell.T):]
PFADE = {"ohne": modell.OHNE, **{k: gruppen.PFADE[k] for k in ("anhebung", "beides")}}
VARIANTEN = ("basis", "kein_bezug", "guenstig", "stunden", "pauschale")
RICHTUNG = ("weniger", "gleich", "mehr")


class Verlauf(NamedTuple):
    monate_ohne_job: int
    laengste_pause_monate: int
    abgaenge: int
    wiederaufnahmen: int
    groesster_bruttoeinbruch_cent: int
    monate_unter_bedarf: int
    monate_unter_bedarf_ohne_bezug: int
    tiefstes_budget_cent: int
    groesster_budgeteinbruch_cent: int


class Ziel(NamedTuple):
    budget_cent: int
    arbeit_min: int
    weg_min: int
    sorge_min: int
    extern_min: int
    rest_min: int


@lru_cache(maxsize=None)
def abrechnung(typ, monat, loehne, miete="basis"):
    jahr, nr = map(int, monat.split("-"))
    rabatt = recht.MIETEN[miete]
    h = haushalte.TYPEN[typ]
    return transfers.haushalt(jahr, nr, loehne, replace(h, warm_cent=h.warm_cent-rabatt),
                              recht.KALT[typ]-rabatt, recht.STUFE)


def ohne_bezug(k):
    return k.verfuegbar-k.alg2-k.wohngeld-k.kinderzuschlag


def einbruch(werte):
    return max(0, max(a-b for a, b in zip(werte, werte[1:])))


def sicherheit(loehne, konten):
    """13 vollständige Monatsstände, daher zwölf Übergänge. Kein Rückschluss aus Nullbeträgen."""
    if len(loehne) != len(MONATE) or len(konten) != len(MONATE) or any(
            not isinstance(j, tuple) or k is None for j, k in zip(loehne, konten)):
        raise ValueError("Unvollständige Monatsreihe")
    pause = [not jobs for jobs in loehne]
    laengste = max((sum(g) for leer, g in groupby(pause) if leer), default=0)
    budget = [k.budget for k in konten]
    return Verlauf(sum(pause), laengste,
                   sum(not a and b for a, b in zip(pause, pause[1:])),
                   sum(a and not b for a, b in zip(pause, pause[1:])),
                   einbruch(list(map(sum, loehne))),
                   sum(k.verfuegbar < k.bedarf for k in konten),
                   sum(ohne_bezug(k) < k.bedarf for k in konten),
                   min(budget), einbruch(budget))


@lru_cache(maxsize=None)
def zeitkonto(typ, stunden):
    # Nur Zeit und Eigenkosten verwenden. Der Lohn spielt für diese Felder keine Rolle.
    return haushalte.konto((0, stunden), typ, "kein", "stunden")


def ziel(typ, loehne, stunden, variante):
    if variante not in VARIANTEN:
        raise ValueError("Unbekannte Annahme")
    k = abrechnung(typ, modell.ZIEL, loehne, "guenstig" if variante == "guenstig" else "basis")
    t = zeitkonto(typ, stunden)
    budget = k.budget
    if variante == "kein_bezug":
        budget = ohne_bezug(k)-haushalte.TYPEN[typ].warm_cent
    if variante in ("stunden", "pauschale"):
        pauschale = haushalte.REGELN["pauschale_cent"] if haushalte.TYPEN[typ].kind else 0
        budget -= t.wege_cent + (t.betreuung_cent if variante == "stunden" else pauschale)
    return Ziel(budget, t.arbeit_min, t.weg_min, t.sorge_min, t.extern_min, t.rest_min)


def biografie(profil, seed, umfeld, regel):
    jobs = tuple(modell.verlauf(profil.person, seed, regel, umfeld, paar=profil.paar))
    if len(jobs) != len(modell.NACH):
        raise ValueError("Monat fehlt")
    fenster = jobs[-len(MONATE):]
    for monat in fenster:
        haushalte.zustand(monat)  # prüft auch doppelte Jobkennungen
    return tuple(tuple(j.brutto for j in monat) for monat in fenster), sum(j.zeit for j in jobs[-1])


def statistik(a, b, laeufe):
    """Empirische Quantile der Paardifferenz und Simulationsfehler über Laufmittel."""
    n = len(a)
    if n != len(b) or laeufe < 2 or not n or n % laeufe:
        raise ValueError("Gleich große vollständige Läufe erforderlich")
    m = n//laeufe
    diff = [y-x for x, y in zip(a, b)]
    mittel = [sum(diff[i:i+m])/m for i in range(0, n, m)]
    sortiert = sorted(diff)
    zaehler = Counter((x > 0)-(x < 0) for x in diff)
    return dict(ohne=sum(a)/n, mit=sum(b)/n, delta=sum(diff)/n,
                mcse=stdev(mittel)/sqrt(laeufe),
                dezile_delta=[sortiert[(q*n-1)//10] for q in range(1, 10)],
                anzahl={name: zaehler[i] for i, name in enumerate(RICHTUNG, -1)})


def bilanz(paare, laeufe):
    a, b = zip(*paare)
    return {f: statistik(x, y, laeufe)
            for f, x, y in zip(a[0]._fields, zip(*a), zip(*b))}


def richtung(x):
    return RICHTUNG[1+(x > 0)-(x < 0)]


def gemeinsam(paare):
    """Haushaltsbudget und Rest der ersten erwachsenen Person, immer innerhalb eines Paares."""
    z = Counter((richtung(b.budget_cent-a.budget_cent), richtung(b.rest_min-a.rest_min))
                for a, b in paare)
    return {i: {j: z[i, j] for j in RICHTUNG} for i in RICHTUNG}


def jobstatus(paare):
    """Zerlegung der gemeinsamen Bilanz, keine Schätzung für nachträglich gebildete Gruppen."""
    zerlegt = {}
    for a, b in paare:
        status = "_".join("job" if t[2] else "leer" for t in (a, b))
        zerlegt.setdefault(status, []).append((a[1]["basis"], b[1]["basis"]))
    return {k: gemeinsam(zerlegt.get(k, ()))
            for k in ("job_job", "job_leer", "leer_job", "leer_leer")}


def haushaltsbericht(typ, panel, laeufe):
    daten = []
    for form, jobs, pfade in panel:
        zeilen = {}
        for pfad, (reihe, stunden) in pfade.items():
            konten = [abrechnung(typ, m, l) for m, l in zip(MONATE, reihe)]
            zeilen[pfad] = (sicherheit(reihe, konten),
                            {v: ziel(typ, reihe[-1], stunden, v) for v in VARIANTEN},
                            bool(reihe[-1]))
        daten.append((form, jobs, zeilen))
    abrechnung.cache_clear()
    ergebnis = {}
    for pfad in PFADE:
        if pfad == "ohne":
            continue
        paare = [(z["ohne"], z[pfad]) for _, _, z in daten]
        lang = [(a[0], b[0]) for a, b in paare]
        szenarien = {}
        for v in VARIANTEN:
            kurz = [(a[1][v], b[1][v]) for a, b in paare]
            szenarien[v] = dict(budget_cent=statistik([a.budget_cent for a, _ in kurz],
                                                       [b.budget_cent for _, b in kurz], laeufe),
                                budget_nach_restzeit=gemeinsam(kurz),
                                negativ_ohne=sum(a.budget_cent < 0 for a, b in kurz),
                                negativ_mit=sum(b.budget_cent < 0 for a, b in kurz))
        basis = [(a[1]["basis"], b[1]["basis"]) for a, b in paare]
        zellen = {}
        for form in modell.FORMEN:
            for jobs in (1, 2):
                teil = [p for p, (f, j, _) in zip(basis, daten) if (f, j) == (form, jobs)]
                zellen[f"{form}_{jobs}"] = dict(n=len(teil), ziel=bilanz(teil, laeufe),
                                                budget_nach_restzeit=gemeinsam(teil))
        ergebnis[pfad] = dict(verlauf=bilanz(lang, laeufe), ziel=bilanz(basis, laeufe),
                              varianten=szenarien, ausgangsgruppen=zellen,
                              basis_nach_jobstatus=jobstatus(paare))
    return ergebnis


def versuch(seed=2015, regionen=24, laeufe=32):
    if any(type(x) is not int or x < 2 for x in (regionen, laeufe)):
        raise ValueError("Je zwei Läufe und Regionen erforderlich")
    profile = tuple(gruppen.profile(regionen))
    panel = []
    for nr in range(laeufe):
        umfeld = modell.schocks(seed+nr, regionen)
        for p in profile:
            panel.append((p.form, p.jobs,
                          {k: biografie(p, seed+nr, umfeld, r) for k, r in PFADE.items()}))
    # Bei einer offenen Abrechnung den ganzen Versuch abbrechen. Keine stillen Ausschlüsse.
    return dict(status="Künstliche Erwerbsverläufe und Haushalte", empirisch=None, freigabe=False,
                seed=seed, regionen=regionen, laeufe=laeufe, profile=len(profile), n=len(panel),
                gruppierung=modell.B, monate=MONATE, ziel=modell.ZIEL,
                lebenszufriedenheit=None, tagebuch=None, armutsrisiko=None,
                haushalte={typ: haushaltsbericht(typ, panel, laeufe) for typ in haushalte.TYPEN})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true", help="nur zwei Regionen und zwei Läufe")
    args = parser.parse_args()
    daten = versuch(regionen=2, laeufe=2) if args.kurz else versuch()
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    (args.ausgabe/"ergebnis.json").write_text(
        json.dumps(daten, indent=2, ensure_ascii=False, allow_nan=False)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
