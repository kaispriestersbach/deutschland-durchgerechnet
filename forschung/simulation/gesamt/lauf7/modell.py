"""Zwei Spalten je Programm. Die Zuordnung steht vollständig in zuordnung.csv."""
import csv
from collections import defaultdict
from dataclasses import replace
from functools import lru_cache
from pathlib import Path

from ...finanzierung.rechnung import STANDARD
from ...modell import KANAELE
from ...steuer.lesarten.modell import paket
from ...steuer.regeln import BLOECKE, PROGRAMM, Paket, fordere
from ...steuer.vergleich import PARTEIEN
from ...steuer.versicherung.beitraege import PaketSV
from ..lauf6.proben import KST_BASIS, RENTEN, ZAHLBETRAG

ORT = Path(__file__).resolve().parent
SPALTEN = ("kern", "ziele")

# Steuerschätzung Mai 2025, Finanzministerium Baden-Württemberg, S. 1.
# Einnahmen in Mrd. Euro und Steuerquote ergeben das unterstellte nominale BIP.
BIP_2025, BIP_2028 = 979.749/.2230, 1078.843/.2248
KST_2025 = KST_BASIS*BIP_2025/BIP_2028
KORREKTUR = replace(STANDARD, kst_basis=KST_2025, renten=RENTEN, zahlbetrag=ZAHLBETRAG)


@lru_cache(None)
def zuordnung():
    aus = defaultdict(dict)
    with open(ORT/"zuordnung.csv", encoding="utf-8") as f:
        for z in csv.DictReader(f, delimiter=";"):
            key = z["partei"], z["bereich"], z["posten"]
            fordere(z["partei"] in PARTEIEN and z["bereich"] in ("steuer", "jahr", "ausgabe", "deckung")
                    and z["spalte"] in ("kern", "annahme") and z["spalte"] not in aus[key]
                    and z["regeln"] and z["grund"], "Zuordnung "+" ".join(key))
            aus[key][z["spalte"]] = float(z["anteil"])
    for key, teile in aus.items():
        fordere(key[1] == "steuer" or sum(teile.values()) == 1, "Anteile "+" ".join(key))
        fordere(key[1] != "steuer" or key[2] in BLOECKE, "Steuerblock "+" ".join(key))
        fordere(key[1] != "jahr" or key[2] in KANAELE, "Kanal "+" ".join(key))
    return dict(aus)


def teile(p, bereich):
    return {name: t for (partei, b, name), t in zuordnung().items() if (partei, b) == (p, bereich)}


def kernpaket(p, haupt, ohne=(), dazu=()):
    """Nur Steuerblöcke, deren Höhe das Programm nennt oder eindeutig festlegt."""
    aktiv = tuple(b for b in BLOECKE if b not in ohne
                  and (b in dazu or "kern" in teile(p, "steuer").get(b, ())))
    modell = haupt.modell
    if p == "bsw":
        modell = Paket(p, PROGRAMM)      # ohne den angenommenen Kindergeldbetrag
    if p == "afd":
        modell = paket(p, probe="bestand")   # Splitting neben bisherigem Kinderfreibetrag
    if p == "gruene":
        modell = replace(modell, kapital_sv_frei=-1)
    return PaketSV(replace(modell, aktiv=aktiv, kern=True),
                   replace(haupt.regel, ziel=False, kern=True))


def jahresmodell(p, spalte, m=KORREKTUR, ohne=()):
    if spalte == "ziele":
        return m
    aus = {k for k, t in teile(p, "jahr").items() if "kern" not in t} | set(ohne)
    return replace(m, kanaele=tuple(k for k in m.kanaele if k not in aus))


def ausgabenwahl(p, spalte, ohne=()):
    """Filter für Ausgabenposten. Jeder gebuchte Posten braucht eine Zuordnung."""
    anteile = teile(p, "ausgabe")

    def wahl(posten):
        for z in posten:
            fordere(z["posten"] in anteile, "Ausgabe ohne Zuordnung "+p+" "+z["posten"])
            q = 1. if spalte == "ziele" else anteile[z["posten"]].get("kern", 0.)
            if q and z["posten"] not in ohne:
                yield z if q == 1 else dict(z, **{k: q*z[k] for k in ("brutto", "rueckfluss", "mehr")})
    return wahl


def deckungsfall(p, spalte):
    posten = teile(p, "deckung")
    fordere(len(posten) == 1 or p == "afd", "Deckung "+p)
    kern = ["kern" in t for t in posten.values()]
    fordere(all(kern) or not any(kern), "Gemischte Deckung "+p)
    return "teil" if spalte == "ziele" or all(kern) else "null"
