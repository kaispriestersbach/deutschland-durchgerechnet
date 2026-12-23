"""Messdiagnose des Beispiels aus der Zwischenbilanz, ohne Regeländerung."""
from dataclasses import replace
import json

import numpy as np

from .robustpfade import BASIS, Lauf, Panel, Probe, q

ZIEL = q.ZIEL.with_name("Wiederholung.json")


def zaehlen(ereignisse, auswahl):
    n = ereignisse[:, auswahl].sum(axis=0)
    eins = int((n >= 1).sum())
    zwei = int((n >= 2).sum())
    return dict(n=len(n), mindestens_eins=eins, mindestens_zwei=zwei,
                prozent=100*zwei/len(n) if len(n) else None,
                bedingt_prozent=100*zwei/eins if eins else None)


def messen(lauf, probe):
    # Nur die Varianten unten. Kein Ausfall oder Umbau, alle eta positiv.
    a = lauf.panel
    z = lauf.basis[a.vor-1]
    selbe_stelle = z.status < 3
    auswahl = selbe_stelle & (z.satz < a.boden)
    gruppen = {"alle": np.ones(auswahl.shape, bool), "unter": auswahl}
    for i, name in enumerate(("voll", "teil", "mini")):
        gruppen[name] = auswahl & (z.status == i)
    pfad = []
    schon = np.zeros_like(auswahl)
    for t, (_, neu) in enumerate(lauf.paar([probe]), a.vor):
        grenze = probe.grenze if probe.neue_grenze else 45000
        _, angebot, _, extern = lauf.normal(z, t, grenze)
        selbe_stelle = selbe_stelle & ~extern & (neu.status[0] < 3)
        rueckgang = (z.bezahlt-neu.bezahlt[0]) > 1e-8
        # Eine Anhebung relativ zum regulären Angebot kann den bisherigen Satz
        # unverändert lassen. Bei Einmalregel ist danach nur der Deckel wirksam.
        regel = (neu.satz[0] > angebot) & ~(z.gekuerzt & probe.einmal)
        pfad.append([selbe_stelle & ereignis for ereignis in (
            regel, rueckgang, regel & rueckgang, regel & (neu.satz[0] > z.satz),
            regel & schon & (neu.satz[0] > z.satz),
            regel & rueckgang & (z.bezahlt-neu.bezahlt[0] >= 1-1e-8),
            rueckgang & (z.bezahlt-neu.bezahlt[0] >= 1-1e-8))])
        schon |= selbe_stelle & regel
        z = replace(neu, **{k: v[0] for k, v in vars(neu).items()})
    gruppen["durchgehend"] = auswahl & selbe_stelle
    namen = ("regel", "rueckgang", "beides", "regel_mit_lohnplus",
             "spaetere_regel_mit_lohnplus", "beides_eine_stunde", "mindestens_eine_stunde")
    werte = np.array(pfad)
    tab = {name: {art: zaehlen(daten, maske) for art, daten in zip(namen, werte.swapaxes(0, 1))}
           for name, maske in gruppen.items()}
    tab["bisher_alle_betriebsphasen"] = int(z.wiederholt.sum())
    return tab


def jahr(y):
    a = Panel(y, BASIS["starts"])
    lauf = Lauf(a, "Q.3")
    ref = Probe(grenze=q.WELTEN[y]["paket"].grenze)
    proben = dict(referenz=ref, einmal=replace(ref, einmal=True), basis=Probe(lohn=False))
    if y == 2022:
        proben["angebot520"] = replace(ref, neue_grenze=True)
        proben["einmal520"] = replace(ref, einmal=True, neue_grenze=True)
    return {name: messen(lauf, p) for name, p in proben.items()}


if __name__ == "__main__":
    daten = {y: jahr(y) for y in (2015, 2022)}
    ZIEL.parent.mkdir(parents=True, exist_ok=True)
    ZIEL.write_text(json.dumps(daten, ensure_ascii=False, indent=2, allow_nan=False)+"\n",
                    encoding="utf-8")
    print(ZIEL)
