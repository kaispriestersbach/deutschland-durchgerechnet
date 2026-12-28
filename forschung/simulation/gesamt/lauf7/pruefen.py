"""Lauf 7. Kern und Kern mit Zielen und Annahmen auf denselben Familien."""
import argparse
import gc
import multiprocessing
from dataclasses import replace
from pathlib import Path

from ...deckung import modell as deckung
from ...finanzierung.pruefen import lesen
from ...finanzierung.rechnung import STANDARD, nahe
from ...modell import JAHRE
from ...nutzen import modell as nutzen
from ...steuer.pruefen import tabelle
from ...steuer.regeln import fordere
from ...steuer.vergleich import PARTEIEN
from ...steuer.versicherung.beitraege import PaketSV
from ..lauf6.auswertung import gruppe
from ..lauf6.faelle import gemeinsam, konten, pruefe_steuer, regeln, versicherungskonto
from ..lauf6.proben import KST_BASIS, Fraktionstarif
from ..lauf6.pruefen import ausgang
from ..lauf6.rechnung import VOLL, finanzieren, jahrespaket, kassen, verteilschluessel
from .modell import (KORREKTUR, SPALTEN, ausgabenwahl, deckungsfall, jahresmodell, kernpaket,
                     zuordnung)

ORT = Path(__file__).resolve().parent
BERICHT = (JAHRE[0], JAHRE[-1])
PROZESSE = min(6, multiprocessing.cpu_count())
FELDER = ("vor", "nach", "median", "gewinn", "verlust")
STAND = {}      # gemeinsamer Bestand, wird an die Rechenprozesse vererbt

# Je Probe eine Änderung gegenüber der jeweiligen Spalte.
PROBEN = {
    "afd": {"kern": ("ohne_splitting",)},
    "bsw": {"kern": ("rente_alt", "gebunden", "ohne_mini"), "ziele": ("rente_alt", "gebunden")},
    "union": {"kern": ("kst_alt", "kst_2028", "ohne_betrieb"), "ziele": ("kst_alt", "kst_2028", "stellen", "stellen_voll")},
    "fdp": {"kern": ("kst_alt", "kst_2028", "ohne_betrieb"), "ziele": ("kst_alt", "kst_2028")},
    "gruene": {"kern": ("ohne_netz", "ohne_mini", "mit_rente"), "ziele": ("gebunden",)},
    "linke": {s: ("kst_alt", "kst_2028", "rente_alt", "stellen", "stellen_voll", "tarif", "gebunden")
              for s in SPALTEN},
    "spd": {"kern": ("mit_rente",), "ziele": ("gebunden",)},
}
# Grenzfälle der Zuordnung. Ein Steuerblock kommt hinzu oder entfällt im Kern.
BLOCK = {"ohne_splitting": dict(ohne=("familie",)), "ohne_mini": dict(ohne=("mini",)),
         "mit_rente": dict(dazu=("sv",))}


def pakete(haupt):
    """Hauptpakete für „ziele“, dazu Kernpakete und abweichende Steuerproben."""
    fordere({p for p, _, _ in zuordnung()} == PARTEIEN.keys(), "Parteien")
    neu = {(p, "kern"): kernpaket(p, haupt[p]) for p in PARTEIEN}
    for p, spalten in PROBEN.items():
        for probe in sorted(BLOCK.keys() & set(spalten["kern"])):
            neu[p, "kern", probe] = kernpaket(p, haupt[p], **BLOCK[probe])
    neu["linke", "ziele", "tarif"] = PaketSV(Fraktionstarif(), haupt["linke"].regel)
    linke = neu["linke", "kern"]
    neu["linke", "kern", "tarif"] = PaketSV(
        Fraktionstarif(aktiv=linke.modell.aktiv, kern=True), linke.regel)
    return neu


def veranlagung(p, spalte, probe):
    if probe == "tarif" or probe in BLOCK:
        return p, spalte, probe
    return p if spalte == "ziele" else (p, spalte)


def parameter(probe):
    return {"lauf6": STANDARD,
            "kst_alt": replace(KORREKTUR, kst_basis=STANDARD.kst_basis),
            "kst_2028": replace(KORREKTUR, kst_basis=KST_BASIS),
            "rente_alt": replace(KORREKTUR, renten=STANDARD.renten,
                                 zahlbetrag=STANDARD.zahlbetrag)}.get(probe, KORREKTUR)


def rechne(auftrag):
    p, spalte, probe = auftrag
    hh, ids, w, schluessel = (STAND[k] for k in ("hh", "ids", "w", "schluessel"))
    key = veranlagung(p, spalte, probe)
    netto = {p: STAND["netto"][key], "angleichung": STAND["netto"][key]}
    if p == "gruene" and spalte == "ziele":
        netto["angleichung"] = STAND["netto"]["angleichung"]
    m = jahresmodell(p, spalte, parameter(probe), ("betrieb",) if probe == "ohne_betrieb" else ())
    wahl = ausgabenwahl(p, spalte, ("netz",) if probe == "ohne_netz" else ())
    schuld = dict.fromkeys(VOLL, 0.)
    aus = {"bausteine": [], "jahre": [], "gruppen": [], "proben": []}
    for jahr in JAHRE:
        e, k = jahrespaket(hh, p, jahr, netto, STAND["konten"][key], STAND["last"][p], *STAND["deckung"],
                           m, probe if probe.startswith("stellen") else "",
                           wahl, deckungsfall(p, spalte))
        bilanz = kassen(e, k, binden=probe == "gebunden")
        info = dict(partei=p, spalte=spalte, jahr=jahr)
        if not probe:
            aus["bausteine"].append(dict(**info, **k, direkt=bilanz["direkt"]))
        elif jahr not in BERICHT:
            schuld = {weg: s-max(0., bilanz["direkt"]-s*STANDARD.zins) for weg, s in schuld.items()}
            continue
        for weg in VOLL:
            ende, _, r = finanzieren(hh, e, bilanz, weg, schuld[weg], schluessel)
            schuld[weg] = r["schuld"]
            z = gruppe(w, ids["Gesamt"], e["budget"], ende)
            nahe(z["nach"]*z["mio"]/1000, r["haushalte"], "Familienbudget")
            werte = {f: z[f] for f in FELDER}
            if probe == "lauf6":
                for g, ix in ids.items():
                    soll = STAND["haupt"][p, str(jahr), weg, g]
                    ist = gruppe(w, ix, e["budget"], ende)
                    for f in FELDER:
                        fordere(abs(ist[f]-float(soll[f])) < 1e-5, " ".join(("Lauf 6", p, weg, g, f)))
                continue
            if probe:
                aus["proben"].append(dict(**info, probe=probe, weg=weg, luecke=r["luecke"],
                                          saldo=r["saldo"], betriebe=r["betriebe"], **werte))
                continue
            aus["jahre"].append(dict(**info, weg=weg, **r, **werte, gleich=z["gleich"], kippt=z["kippt"]))
            if jahr in BERICHT:
                for g, ix in ids.items():
                    aus["gruppen"].append(dict(**info, weg=weg, gruppe=g,
                                               **gruppe(w, ix, e["budget"], ende)))
    return aus


def auftraege():
    for p in PARTEIEN:
        # Mit den Eingaben von Lauf 6 muss die zweite Spalte dessen Werte treffen.
        yield p, "ziele", "lauf6"
        for s in SPALTEN:
            yield p, s, ""
    for p, spalten in PROBEN.items():
        for s, namen in spalten.items():
            for name in namen:
                yield p, s, name


def berechnen():
    daten, _, _, teil, q = ausgang()
    haupt = regeln(daten)
    neu = pakete(haupt)
    hh, ids, netto = gemeinsam(teil, q, {**haupt, **neu})
    ziel = pruefe_steuer(hh, ids, netto)
    print("Lauf 7", len(hh), "Teilfälle", flush=True)
    buch = {p: (k, last) for p, k, last in konten(teil, hh, haupt, netto, ziel)}
    STAND.update(hh=hh, ids=ids, netto=netto, w=[h["w"] for h in hh],
                 schluessel=verteilschluessel(hh), last={p: v for p, (_, v) in buch.items()},
                 konten={**{p: k for p, (k, _) in buch.items()},
                         **{key: versicherungskonto(teil, hh, m, netto[key]) for key, m in neu.items()}},
                 deckung=(deckung.mittel(), deckung.register(), nutzen.essen(hh)),
                 haupt={(r["partei"], r["jahr"], r["weg"], r["gruppe"]): r
                        for r in lesen(ORT.parent/"lauf6/ergebnisse/gruppen.csv")})
    aus = {"bausteine": [], "jahre": [], "gruppen": [], "proben": []}
    liste = list(auftraege())
    try:
        if "fork" in multiprocessing.get_all_start_methods():
            # Reihenfolge und Zahlen hängen nicht von der Zahl der Prozesse ab.
            gc.collect()
            gc.freeze()
            with multiprocessing.get_context("fork").Pool(PROZESSE) as pool:
                ergebnis = list(pool.imap(rechne, liste))
        else:
            ergebnis = list(map(rechne, liste))
    finally:
        gc.unfreeze()
        STAND.clear()
    for r in ergebnis:
        for name, zeilen in r.items():
            aus[name].extend(zeilen)
    return aus


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, rows in berechnen().items():
        pfad = ORT/"ergebnisse"/(name+".csv")
        daten = tabelle(rows).encode("utf-8")
        if args.schreiben:
            pfad.parent.mkdir(exist_ok=True, parents=True)
            pfad.write_bytes(daten)
        fordere(pfad.read_bytes() == daten, str(pfad))
        print(name, len(rows))


if __name__ == "__main__":
    main()
