"""Künstliche Leistungsmonate, Antragsfolgen und Zahlungszeitpunkte, alle Beträge in Cent."""
import argparse
from collections import Counter
import json
from pathlib import Path
from random import Random
from typing import NamedTuple

from . import bezug, gruppen, modell, soziales

MONATE = soziales.MONATE
DAUER = dict(alg2=6, wohngeld=12, kinderzuschlag=6)


class Regel(NamedTuple):
    zugang: str
    warten: int      # Monate bis Antrag bei Beginn und nach Fristablauf
    bescheid: int    # Monate bis erster Zahlung
    korrektur: int   # Monate bis Ausgleich eines vorläufigen Monatsbetrags
    bestand: bool = False


REGELN = dict(sofort=Regel("voll", 0, 0, 0), verzoegert=Regel("voll", 0, 2, 1),
              spaet=Regel("voll", 1, 2, 1), kein=Regel("kein", 0, 0, 0),
              bestand=Regel("voll", 0, 2, 1, True), quoten=Regel("konstant", 0, 2, 1))


def datum(i):
    return f"{2015+i//12:04d}-{i%12+1:02d}"


def buchungen(werte, art, regel, schwelle, phase=0):
    """Erzeugt für jeden Leistungsmonat den Zustand und höchstens zwei Buchungen."""
    ende = bereit = warten = 0
    if regel.bestand:
        ende = DAUER[art]-phase % DAUER[art]
    vorwert = 0
    for i, anspruch in enumerate(werte):
        antrag = None
        if not anspruch or schwelle >= bezug.quote(regel.zugang, art, anspruch):
            ende = bereit = warten = vorwert = 0
            yield ("ohne" if not anspruch else "kein_antrag"), None, 0, ()
            continue
        if i >= ende:
            if warten < regel.warten:
                warten += 1
                vorwert = 0
                yield "wartet", None, 0, ()
                continue
            antrag = "folge" if ende else "erst"
            ende, bereit, warten = i+DAUER[art], i+regel.bescheid, 0
        if i < bereit:
            zahlungen = ((bereit, anspruch),)
            status = "ausstehend"
        elif i == bereit or not regel.korrektur or vorwert == anspruch:
            zahlungen = ((i, anspruch),)
            status = "laufend"
        else:
            zahlungen = ((i, vorwert), (i+regel.korrektur, anspruch-vorwert))
            status = "aenderung"
        yield status, antrag, anspruch, zahlungen
        vorwert = anspruch


def verlauf(konten, variante, schwelle=0, phase=0):
    """Monatskonten, Einzelbuchungen und terminale Posten, ohne Vorgriff auf künftige Löhne."""
    if (len(konten) != len(MONATE) or type(schwelle) is not int or not 0 <= schwelle < 1000
            or type(phase) is not int or not 0 <= phase < 12 or variante not in REGELN):
        raise ValueError("Panel, Regel, Schwelle 0 bis 999 und Phase 0 bis 11 erforderlich")
    monate = []
    for m, k in zip(MONATE, konten):
        if k is None or any(type(getattr(k, a)) is not int or getattr(k, a) < 0 for a in DAUER):
            raise ValueError("Anspruch fehlt oder ist ungültig")
        anspruch = sum(getattr(k, a) for a in DAUER)
        if ((k.alg2 and (k.wohngeld or k.kinderzuschlag))
                or k.verfuegbar != k.netto+k.kindergeld+anspruch):
            raise ValueError("Unvereinbare Leistungswege oder inkonsistentes Ausgangskonto")
        monate.append(dict(monat=m, bedarf_cent=k.bedarf, warm_cent=k.verfuegbar-k.budget,
                           brutto_cent=k.brutto, netto_cent=k.netto, kindergeld_cent=k.kindergeld,
                           anspruch_cent=anspruch, bewilligt_cent=0, laufend_cent=0,
                           nachzahlung_cent=0, rueckzahlung_cent=0, offen_cent=0, schuld_cent=0,
                           leistungen={}))
    journal = []
    for art in DAUER:
        werte = [getattr(k, art) for k in konten]
        for i, (status, antrag, soll, posten) in enumerate(
                buchungen(werte, art, REGELN[variante], schwelle, phase)):
            z = monate[i]
            z["leistungen"][art] = dict(status=status, antrag=antrag, anspruch_cent=werte[i],
                                        bewilligt_cent=soll)
            z["bewilligt_cent"] += soll
            if sum(x for _, x in posten) != soll:
                raise ArithmeticError("Ungedeckter Leistungsmonat")
            for j, x in posten:
                journal.append(dict(leistung=art, leistungsmonat=MONATE[i], zahlmonat=datum(j),
                                    betrag_cent=x))
                if j < len(monate):
                    feld = ("laufend_cent" if i == j else
                            "nachzahlung_cent" if x > 0 else "rueckzahlung_cent")
                    monate[j][feld] += abs(x)
                for t in range(i, min(j, len(monate))):
                    monate[t]["offen_cent" if x > 0 else "schuld_cent"] += abs(x)
    saldo = 0
    for z in monate:
        z["nicht_beantragt_cent"] = z["anspruch_cent"]-z["bewilligt_cent"]
        fluss = z["laufend_cent"]+z["nachzahlung_cent"]-z["rueckzahlung_cent"]
        saldo += z["bewilligt_cent"]-fluss
        if saldo != z["offen_cent"]-z["schuld_cent"]:
            raise ArithmeticError("Monatssaldo nicht geschlossen")
        z["verfuegbar_cent"] = z["netto_cent"]+z["kindergeld_cent"]+fluss
        z["budget_cent"] = z["verfuegbar_cent"]-z["warm_cent"]
        z["luecke_cent"] = max(0, z["bedarf_cent"]-z["verfuegbar_cent"])
    return dict(monate=monate, journal=journal)


def bilanz(v):
    monate = v["monate"]
    stand = reserve = 0
    for z in monate:
        stand += z["bedarf_cent"]-z["verfuegbar_cent"]
        reserve = max(reserve, stand)
    return dict(monate_unter_bedarf=sum(z["luecke_cent"] > 0 for z in monate),
                reserve_cent=reserve, reserve_500_fehlt=int(reserve > 50000),
                ziel_budget_cent=monate[-1]["budget_cent"],
                offen_cent=monate[-1]["offen_cent"], schuld_cent=monate[-1]["schuld_cent"],
                **{k: sum(z[k] for z in monate) for k in
                   ("budget_cent", "luecke_cent", "anspruch_cent", "nicht_beantragt_cent",
                    "nachzahlung_cent", "rueckzahlung_cent", "laufend_cent")})


def beispiele():
    ergebnis = {}
    for name, typ, miete, brutto in (
            ("alleinerziehend", "ein_elternteil", "guenstig", [900]*3+[1500]*2+[0]*3+[900]*4+[1600]),
            ("allein", "allein", "basis", [1000]*4+[0]*2+[850]*3+[1200]*4)):
        konten = [soziales.abrechnung(typ, m, (x*100,) if x else (), miete)
                  for m, x in zip(MONATE, brutto)]
        ergebnis[name] = {r: verlauf(konten, r) for r in ("sofort", "verzoegert", "spaet", "kein")}
    return ergebnis


def versuch(regionen=24, laeufe=4):
    if any(type(x) is not int or x < 2 for x in (regionen, laeufe)):
        raise ValueError("Mindestens zwei Regionen und Läufe nötig")
    profile = tuple(gruppen.profile(regionen))
    n = len(profile)*laeufe
    summen = {r: {p: Counter() for p in soziales.PFADE} for r in REGELN}
    for nr in range(laeufe):
        umfeld = modell.schocks(2015+nr, regionen)
        zufall = Random(f"leistungsverlauf/{nr}")
        phasen = Random(f"bestand/{nr}")
        for profil in profile:
            phase = phasen.randrange(12)
            schwelle = zufall.randrange(1000)
            for pfad, regel in soziales.PFADE.items():
                loehne, _ = soziales.biografie(profil, 2015+nr, umfeld, regel)
                konten = [soziales.abrechnung("ein_elternteil", m, l, "guenstig")
                          for m, l in zip(MONATE, loehne)]
                for r in REGELN:
                    v = verlauf(konten, r, schwelle, phase)
                    summen[r][pfad].update(bilanz(v))
    soziales.abrechnung.cache_clear()
    mittel = {r: {p: {k: x/n for k, x in z.items()} for p, z in pfade.items()}
              for r, pfade in summen.items()}
    return dict(freigabe=False, empirisch=None, monate=MONATE, leistungsdauer=DAUER,
                regeln={k: v._asdict() for k, v in REGELN.items()}, beispiele=beispiele(),
                panel=dict(n=n, regionen=regionen, laeufe=laeufe, startwert=2015,
                           typ="ein_elternteil", miete="guenstig", mittel=mittel))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true")
    args = parser.parse_args()
    daten = versuch(2, 2) if args.kurz else versuch()
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    (args.ausgabe/"ergebnis.json").write_text(json.dumps(
        daten, indent=2, allow_nan=False, ensure_ascii=False)+"\n", encoding="utf-8")
