"""Gegenproben zu offenen Annahmen, einzeln und in allen Kombinationen je Partei."""
import gc
import multiprocessing
from dataclasses import dataclass, replace
from itertools import product
from math import fsum

from ....programmauftrag.r2.abgleich.tarife import ecken, zonentarif
from ...deckung import modell as deckung
from ...finanzierung.rechnung import STANDARD
from ...modell import JAHRE
from ...nutzen import modell as nutzen
from ...steuer.bandbreiten.linke import Linke
from ...steuer.regeln import PROGRAMM, fordere
from ...steuer.versicherung.beitraege import PaketSV
from .auswertung import gruppe
from .faelle import gemeinsam, konten, pruefe_steuer, versicherungskonto
from .rechnung import VOLL, finanzieren, jahrespaket, kassen, verteilschluessel

# Quellen mit Seite in Methode.md.
KST_BASIS = 429.5      # BT-Drs. 21/323, S. 14. Ein Punkt entspricht 4,295 Mrd. Euro
RENTEN = 26.207756     # DRV, Statistik Band 236, S. 23. Alle Renten nach SGB VI in Mio.
ZAHLBETRAG = 1095.     # ebenda, mittlerer Zahlbetrag aller Renten in Euro

# Nur Änderungen, die im jeweiligen Paket etwas bewirken. Leer bedeutet Hauptrechnung.
ACHSEN = {
    "bsw": (("rente",),),
    "union": (("kst",), ("beitrag",), ("stellen", "stellen_voll")),
    "fdp": (("kst",), ("beitrag",)),
    "gruene": (("ziel_kapital",),),
    "linke": (("kst",), ("tarif",), ("rente",), ("stellen", "stellen_voll")),
    "spd": (("ziel_tarif",),),
}
PAKET = ("beitrag", "tarif", "ziel_tarif")   # verändert Veranlagung und Leistungsbezug
BERICHT = (JAHRE[0], JAHRE[-1])
PROZESSE = min(6, multiprocessing.cpu_count())


@dataclass(frozen=True)
class Fraktionstarif(Linke):
    """Tarif der Bundestagsfraktion vom Juni 2026. Kein Programmtext."""
    def steuer(self, x):
        (start, _), ende = ecken("linke", PROGRAMM)[0]
        return zonentarif(max(0, x//100), ((start, 2300), ende), ecken("linke", PROGRAMM)[1])


def kombinationen(p):
    for wahl in product(*(("", *namen) for namen in ACHSEN[p])):
        yield tuple(k for k in wahl if k)


def zusatzpakete(pakete):
    neu = {(p, "beitrag"): PaketSV(pakete[p].modell, replace(pakete[p].regel, ziel=False))
           for p in ("union", "fdp")}
    alt = pakete["linke"]
    fordere(alt.modell == Linke(), "Haupttarif der Linken")
    neu["linke", "tarif"] = PaketSV(Fraktionstarif(), alt.regel)
    spd = pakete["spd"]
    ohne = tuple(b for b in spd.modell.aktiv if b != "tarif")
    neu["spd", "ziel_tarif"] = PaketSV(replace(spd.modell, aktiv=ohne), spd.regel)
    return neu


def annahmen(wahl):
    m = STANDARD
    if "kst" in wahl:
        m = replace(m, kst_basis=KST_BASIS)
    if "rente" in wahl:
        m = replace(m, renten=RENTEN, zahlbetrag=ZAHLBETRAG)
    return m, next((k for k in wahl if k.startswith("stellen")), "")


STAND = {}      # gemeinsamer Bestand, wird an die Rechenprozesse vererbt


def rechne(auftrag):
    """Eine Kombination über vier Jahre. Ohne Änderung nur gegen die Hauptrechnung prüfen."""
    p, wahl = auftrag
    hh, ids, w, schluessel = (STAND[k] for k in ("hh", "ids", "w", "schluessel"))
    key = next(((p, k) for k in wahl if k in PAKET), p)
    netto = {**STAND["netto"], p: STAND["netto"][key]}
    if "ziel_kapital" in wahl:
        netto["angleichung"] = netto[p]
    m, stellen = annahmen(wahl)
    schuld = dict.fromkeys(VOLL, 0.)
    zeilen = []
    for jahr in JAHRE:
        e, k = jahrespaket(hh, p, jahr, netto, STAND["konten"][key], STAND["last"][p],
                           *STAND["deckung"], m, stellen)
        bilanz = kassen(e, k)
        if jahr not in BERICHT:
            # Volle Umlage lässt nur Überschüsse stehen. Verteilung hier nicht nötig.
            schuld = {weg: s-max(0., bilanz["direkt"]-s*STANDARD.zins) for weg, s in schuld.items()}
            continue
        for weg in VOLL:
            ende, _, r = finanzieren(hh, e, bilanz, weg, schuld[weg], schluessel)
            schuld[weg] = r["schuld"]
            for g, ix in ids.items():
                if g != "Gesamt" and jahr != BERICHT[0]:
                    continue
                z = gruppe(w, ix, e["budget"], ende)
                if not wahl:
                    soll = STAND["haupt"][p, str(jahr), weg, g]
                    for feld in ("vor", "nach", "median", "gewinn", "verlust"):
                        # Bei gleichen Beträgen an der Mitte kann der Median um Rundung abweichen.
                        fordere(abs(z[feld]-float(soll[feld])) < 1e-5, " ".join((p, weg, g, feld)))
                    continue
                zeilen.append(dict(partei=p, jahr=jahr, probe="+".join(wahl), weg=weg, gruppe=g,
                                   luecke=r["luecke"], saldo=r["saldo"], betriebe=r["betriebe"],
                                   **{f: z[f] for f in ("nach", "median", "gewinn", "verlust")}))
    return zeilen


def gegenproben(teil, q, pakete, haupt):
    """Alle Fälle auf einer gemeinsamen Aufteilung. `haupt` sind die Gruppen der Hauptrechnung."""
    neu = zusatzpakete(pakete)
    alle = {**pakete, **neu}
    hh, ids, netto = gemeinsam(teil, q, alle)
    ziel = pruefe_steuer(hh, ids, netto)
    print("Zusätzliche Gegenproben", len(hh), "Teilfälle", flush=True)
    buch = {p: (k, last) for p, k, last in konten(teil, hh, pakete, netto, ziel)}
    STAND.update(hh=hh, ids=ids, netto=netto, w=[h["w"] for h in hh],
                 schluessel=verteilschluessel(hh), last={p: v for p, (_, v) in buch.items()},
                 konten={**{p: k for p, (k, _) in buch.items()},
                         **{key: versicherungskonto(teil, hh, m, netto[key]) for key, m in neu.items()}},
                 deckung=(deckung.mittel(), deckung.register(), nutzen.essen(hh)),
                 haupt={(r["partei"], r["jahr"], r["weg"], r["gruppe"]): r for r in haupt})
    auftraege = [(p, wahl) for p in ACHSEN for wahl in kombinationen(p)]
    try:
        if "fork" not in multiprocessing.get_all_start_methods():
            for a in auftraege:
                yield from rechne(a)
            return
        # Reihenfolge und Zahlen hängen nicht von der Zahl der Prozesse ab.
        gc.collect()
        gc.freeze()
        with multiprocessing.get_context("fork").Pool(PROZESSE) as pool:
            for zeilen in pool.imap(rechne, auftraege):
                yield from zeilen
    finally:
        gc.unfreeze()
        STAND.clear()
