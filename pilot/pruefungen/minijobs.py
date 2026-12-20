"""Quartalsbestände der Minijob-Zentrale. Nur nachträgliche Bestandskontrolle zu F6."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

HIER = Path(__file__).resolve().parent
STAND = "4c7de25b7fb94036b637096d4e1ac7f3c183f3c88d104774847e5a51ab45c292"
JAHRE = range(2019, 2023)
QUARTALE = (2, 3, 4)
SEKTOREN = ("gewerbe", "privat")
ZAHLEN = ("personen", "jobs", "maenner", "frauen")


def fordere(ok, text):
    if not ok:
        raise ValueError(f"Minijobs · {text}")


def quelle(j, q):
    return ("https://www.minijob-zentrale.de/SharedDocs/Downloads/DE/Quartalsbericht/"
            f"{j}/Quartalsbericht_{j}_{q}.pdf?__blob=publicationFile")


def tabelle(seite, sektor):
    ort = "im gewerblichen Bereich" if sektor == "gewerbe" else "in Privathaushalten"
    felder = ["Minijobber "+ort, "Minijobs "+ort, "davon Männer", "Frauen"]
    ergebnis = {}
    for key, name in zip(ZAHLEN, felder):
        zeilen = [" ".join(x.split()).replace("gew erblichen", "gewerblichen")
                  for x in seite.splitlines()]
        muster = re.escape(name) + r" ([\d.]+) +([\d.]+) +([+-]?[\d.]+) +[+ −\d,.-]+% +([\d.]+) +([+-]?[\d.]+) "
        treffer = [m for x in zeilen if (m := re.match(muster, x))]
        fordere(len(treffer) == 1, f"Tabellenzeile fehlt oder ist uneindeutig · {name}")
        wert, vor, delta, alt, yoy = (int(x.replace(".", "")) for x in treffer[0].groups())
        fordere(wert - vor == delta and wert - alt == yoy, f"Differenz · {name}")
        ergebnis[key] = [wert, vor, alt]
    return ergebnis


def auszug(archiv, soll):
    daten = {}
    for j in JAHRE:
        for q in QUARTALE:
            key = f"{j}-{q}"
            pfad = archiv / (key + ".pdf")
            roh = pfad.read_bytes()
            fordere(sha256(roh).hexdigest() == soll[key]["sha256"], f"Andere Fassung · {key}")
            seiten = subprocess.check_output(
                ["pdftotext", "-layout", "-enc", "UTF-8", "-", "-"], input=roh, timeout=30
            ).decode().split("\f")
            start, = [i for i,s in enumerate(seiten, 1)
                      if re.search(r"davon +Männer", s) and "im gew" in s and "Vorquartal" in s
                      and "Minijobber im gew" in s]
            beleg = {"url": quelle(j, q), "sha256": sha256(roh).hexdigest(),
                     "pdf_seiten": [start, start+1]}
            for i, sektor in enumerate(SEKTOREN):
                seite = seiten[start-1+i]
                fordere(f"{('Juni', 'September', 'Dezember')[q-2]} {j}" in seite,
                        "Falsches Quartal")
                beleg[sektor] = tabelle(seite, sektor)
            daten[key] = beleg
    return daten


def pruefe(daten):
    fordere(set(daten) == {f"{j}-{q}" for j in JAHRE for q in QUARTALE}, "Fassungen")
    for j in JAHRE:
        for q in QUARTALE:
            b = daten[f"{j}-{q}"]
            fordere(b["url"] == quelle(j,q), "Andere Quelle")
            for s in SEKTOREN:
                t = b[s]
                for k in ZAHLEN:
                    x, vor, alt = t[k]
                    fordere(all(type(v) is int and v > 0 for v in t[k]), "Ungültiger Bestand")
                    if q > 2:
                        fordere(vor == daten[f"{j}-{q-1}"][s][k][0], "Vorquartal")
                    if j > 2019:
                        fordere(alt == daten[f"{j-1}-{q}"][s][k][0], "Vorjahr")
                for n in range(3):
                    fordere(t["jobs"][n] >= t["personen"][n] ==
                            t["maenner"][n] + t["frauen"][n], "Tabellensumme")
    return daten


def wechsel(a, b):
    """Scharfe Grenzen der Bestandsbewegung ohne Verknüpfung der Stichtage."""
    fordere(all(type(x) is int and x >= 0 for x in (a,b)), "Personenzahl")
    return {"austritte": [max(0, a-b), a], "eintritte": [max(0, b-a), b],
            "an_beiden_stichtagen": [0, min(a,b)]}


def bericht(archiv=None):
    roh = (HIER / "minijobs.json").read_bytes()
    fordere(sha256(roh).hexdigest() == STAND, "Quellstand geändert")
    daten = pruefe(json.loads(roh))
    if archiv is not None:
        fordere(auszug(archiv, daten) == daten, "Andere Originaldatei oder Zahl")
    jahre = {}
    for j in JAHRE:
        jahre[str(j)] = {}
        for q in (3,4):
            abschnitt = {}
            for s in SEKTOREN:
                r = daten[f"{j}-{q}"][s]
                delta = {k: r[k][0] - r[k][1] for k in ZAHLEN}
                abschnitt[s] = {"aenderung": delta,
                                 "grenzen_personen": wechsel(r["personen"][1], r["personen"][0])}
            jahre[str(j)][f"Q{q}"] = abschnitt
    return {"jahre": jahre, "pdf_geprueft": archiv is not None, "sha256": STAND,
            "zeit": "Ende Juni bis Ende September bzw. Ende September bis Ende Dezember",
            "austritt_aus_erwerb": None, "effekt_mindestlohn": None, "freigabe": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archiv", type=Path, help="Lokales Verzeichnis mit zwölf PDF-Dateien")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = bericht(args.archiv)
    if args.json:
        print(json.dumps(d, ensure_ascii=False, indent=2))
    else:
        print("Minijobs · Veränderung der Personenzahl im jeweiligen Bereich. Keine Kausalwirkung.")
        for jahr, reihe in d["jahre"].items():
            for zeit, werte in reihe.items():
                print(jahr, zeit, {s: v["aenderung"]["personen"] for s,v in werte.items()})
