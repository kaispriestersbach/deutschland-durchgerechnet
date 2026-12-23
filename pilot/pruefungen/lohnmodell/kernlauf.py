"""Reproduzierbare synthetische Strukturproben Q.1. Keine Parameterschätzung."""
from collections import Counter
from dataclasses import asdict
import json
from pathlib import Path
from random import Random

from . import pfade
from .kern import Ereignis, Politik, Regeln, Stelle, Zustand, verlauf

ZIEL = Path(__file__).resolve().parents[3] / "output/forschung/lohnkern/Ergebnisse.json"
VORLAUF = {2015: 14, 2022: 2}
WELTEN = {
    2015: {"basis": Politik(0, 45000), "paket": Politik(850, 45000)},
    2022: {"basis": Politik(1045, 45000), "lohn": Politik(1200, 45000),
           "grenze": Politik(1045, 52000), "paket": Politik(1200, 52000)},
}
STARTS = (11, 23, 37, 53)
BEISPIEL = Regeln(eta=.3, abgang_kurz=.025, abgang_teil=.015, abgang_voll=.01,
                  trennung=.3, einstieg=.22, suchdauer=.1, einstellung=.3,
                  wechsel=.03, erhoehung=.08, mini_halten=.5)


def ausgang(jahr):
    b = pfade.b
    personen = b.aufbau(list(pfade.m.panel(2015, 24)), json.loads(b.DATEN.read_bytes()))
    stellen = {}
    for p in sorted(personen, key=lambda x: x.id):
        j = p.vor[-1][0]
        lohn = j.satz if jahr == 2015 else pfade.t.cent(j.satz, "band")
        zeit = min(j.zeit, 45000 // lohn) if j.form == "kurz" else j.zeit
        stellen[p.id] = Stelle(j.betrieb, lohn, zeit)
    gruppe = [pid for pid, s in stellen.items() if s.lohn < WELTEN[jahr]["paket"].boden]
    if (len(stellen), len(gruppe)) != (1584, 720):
        raise ValueError("Ausgangspanel prüfen")
    return stellen, gruppe


def lose(jahr, start, pid, pool, ende=12):
    # Feste Zahl von Ziehungen pro Monat, ohne Zugriff auf Politik oder Pfad.
    rng = Random(f"Q.1/{jahr}/{start}/{pid}")
    return tuple(Ereignis(rng.choice(pool), *(rng.random() for _ in range(6)))
                 for _ in range(-VORLAUF[jahr], ende + 1))


def pfadpaar(jahr, stelle, ereignisse, regeln, welten):
    alt = WELTEN[jahr]["basis"]
    vor = VORLAUF[jahr]
    wege = {}
    for name, neu in welten.items():
        folge = ((e, alt if t < 0 else neu) for t, e in enumerate(ereignisse, -vor))
        wege[name] = list(verlauf(Zustand(stelle), alt, folge, regeln))
    if any(w[:vor] != wege["basis"][:vor] for w in wege.values()):
        raise ValueError("Unterschied vor Reform")
    return wege


def zaehle(z, a, b, vorher_a, vorher_b, seit_verlust):
    d = b.brutto - a.brutto
    z["n"] += 1
    z["basis_cent"] += a.brutto
    z["differenz_cent"] += d
    z["plus" if d > 0 else "minus" if d < 0 else "gleich"] += 1
    if a.stelle and b.stelle:
        z["beide_job"] += 1
        z["anderer_betrieb"] += a.stelle.betrieb != b.stelle.betrieb
    elif a.stelle:
        z["nur_basis_job"] += 1
    elif b.stelle:
        z["nur_variante_job"] += 1
    else:
        z["beide_ohne"] += 1
    for name, alt, neu in (("basis", vorher_a, a), ("variante", vorher_b, b)):
        z[name + "_aus"] += bool(alt.stelle and not neu.stelle)
        z[name + "_ein"] += bool(not alt.stelle and neu.stelle)
        z[name + "_wechsel"] += bool(alt.stelle and neu.stelle
                                     and alt.stelle.betrieb != neu.stelle.betrieb)
    # Nur eine in diesem Monat einseitig verlorene Stelle bei zwei Vorjobs.
    if vorher_a.stelle and vorher_b.stelle and a.stelle and not b.stelle:
        seit_verlust = True
        z["einseitiger_abgang"] += 1
    if seit_verlust:
        if b.stelle:
            z["rueckkehr"] += 1
            seit_verlust = False
        else:
            z["noch_ohne"] += 1
            z["monate_ohne_summe"] += b.dauer
    return seit_verlust


def bilanz(z):
    n = z["n"]
    werte = {key: z[key] for key in (
        "n", "plus", "gleich", "minus", "beide_job", "beide_ohne", "nur_basis_job",
        "nur_variante_job", "anderer_betrieb", "einseitiger_abgang", "rueckkehr",
        "noch_ohne", "monate_ohne_summe", "basis_aus", "basis_ein", "basis_wechsel",
        "variante_aus", "variante_ein", "variante_wechsel")}
    return dict(werte, basis_euro=z["basis_cent"] / (100*n),
                variante_euro=(z["basis_cent"] + z["differenz_cent"]) / (100*n),
                delta_euro=z["differenz_cent"] / (100*n),
                interaktion_euro=z["interaktion_cent"] / (100*n)
                if "interaktion_cent" in z else None)


def rechnen(jahr, stellen, gruppe, regeln, starts, welten):
    pool = tuple(stellen.values())
    vor = VORLAUF[jahr]
    ergebnis = {name: [Counter() for _ in range(13)] for name in welten if name != "basis"}
    for start in starts:
        for pid in gruppe:
            band = lose(jahr, start, pid, pool)
            wege = pfadpaar(jahr, stellen[pid], band, regeln, welten)
            basis = wege["basis"]
            for name, monate in ergebnis.items():
                weg = wege[name]
                offen = False
                for i, z in enumerate(monate, vor):
                    offen = zaehle(z, basis[i], weg[i], basis[i-1], weg[i-1], offen)
                    if name == "paket" and "lohn" in wege and "grenze" in wege:
                        z["interaktion_cent"] += (weg[i].brutto + basis[i].brutto
                                                  - wege["lohn"][i].brutto
                                                  - wege["grenze"][i].brutto)
    return {name: [bilanz(z) for z in monate] for name, monate in ergebnis.items()}


def pruefen(jahr):
    stellen, gruppe = ausgang(jahr)
    welten = WELTEN[jahr]
    kontrolle = {}
    for eta in (0, 1, 1.5):
        werte = rechnen(jahr, stellen, gruppe, Regeln(eta=eta), STARTS[:1],
                        {k: welten[k] for k in ("basis", "paket")})["paket"]
        kontrolle[str(eta)] = werte[12]
    lauf = rechnen(jahr, stellen, gruppe, BEISPIEL, STARTS, welten)
    return dict(vorlauf=VORLAUF[jahr], gruppe=len(gruppe), pool=len(stellen),
                politik={k: asdict(p) for k, p in welten.items()},
                feste_jobs_t12=kontrolle, beweglich=lauf)


def main():
    daten = dict(fassung="Q.1", status="synthetische Strukturprüfung",
                 starts_beweglich=STARTS, regeln_beweglich=asdict(BEISPIEL),
                 reformen={jahr: pruefen(jahr) for jahr in WELTEN})
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(json.dumps(daten, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(ZIEL)


if __name__ == "__main__":
    main()
