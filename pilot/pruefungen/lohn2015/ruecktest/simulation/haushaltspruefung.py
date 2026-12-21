"""Reproduzierbare Kunstfälle und externer Abgleich monatlicher Lohnabzüge."""
import argparse
import csv
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
from random import Random
import subprocess
from tempfile import TemporaryDirectory
from typing import NamedTuple

from .haushalte import TYPEN
from .recht import STICHTAGE
from .transfers import haushalt

# MarcelLehmann/Lohnsteuer, siehe Pruefstand.md. Nur diese vier Quelldateien kompilieren.
QUELLEN = {
    "LohnsteuerInterface.java": "51c4fc60db6df5a11569ccb6db5a141b9b568fa971b9a4e7ebad68e40572ad82",
    "Lohnsteuer2015.java": "eefd855780f61664af880bf663ce3d9921b1d0d656c5da8d2c8f8d67789858dd",
    "Lohnsteuer2015Dezember.java": "f93d65baad42306727e5964d0c1e35f37468b06e643171b1c2036ed9b5d7218f",
    "Lohnsteuer2016.java": "22d467d8aa49f3653bf7c9107c3f2d6f908030b0b2c3ee733bda525ac3ab70ae",
}


class Fall(NamedTuple):
    jahr: int
    monat: int
    typ: str
    jobs: tuple
    kalt: int
    warm: int
    stufe: int


def faelle():
    """500 Konstellationen pro Haushaltstyp und Monat. Keine Bevölkerungsgewichte."""
    for datum in STICHTAGE:
        jahr, monat = map(int, datum.split("-"))
        for typ in TYPEN:
            rng = Random(f"F1/1/{datum}/{typ}")
            grenzen = [175, 450, 600, 850, 900, 1000, 1200, 1500, 4125, 4237.5, 6050, 6200]
            jobs = [(), (20000, 25000), (20000, 25001), (42500, 42500), (42500, 42501),
                    (45000, 45000), (45001, 45000), (45000, 45001)]
            jobs.extend((int(g*100)+i,) for g in grenzen for i in (-1, 0, 1))
            for i in range(len(jobs), 500):
                lohn = rng.randint(1, 300000 if i % 3 else 750000)
                jobs.append((lohn, rng.randint(1, 45000)) if i % 5 == 0 else (lohn,))
            for i, arbeit in enumerate(jobs):
                kalt = rng.randint(20000, 95000)
                yield Fall(jahr, monat, typ, arbeit, kalt, kalt+rng.randint(4000, 18000), i % 6+1)


def loehne(fall):
    """Eingaben der externen Abrechnung, ohne Nutzung der internen Steuerfunktion."""
    typ = TYPEN[fall.typ]
    klasse = 4 if typ.zweit_cent else 2 if typ.kind else 1
    if sum(fall.jobs) > 45000:
        if max(fall.jobs) <= 45000:
            yield fall.jobs[0], klasse
            yield fall.jobs[1], 6
        else:
            yield max(fall.jobs), klasse
    if typ.zweit_cent:
        yield typ.zweit_cent, 4


def referenz(ordner, eingaben):
    with TemporaryDirectory() as tmp:
        pfad = Path(tmp)
        for datei, soll in QUELLEN.items():
            inhalt = (ordner/datei).read_bytes().replace(b"\r\n", b"\n")
            if sha256(inhalt).hexdigest() != soll:
                raise ValueError(f"{datei} · unbekannte Referenzfassung")
            (pfad/datei).write_bytes(inhalt)
        adapter = Path(__file__).with_name("PapVergleich.java").resolve()
        subprocess.run(["javac", "-proc:none", "-encoding", "UTF-8", "-d", ".", "-sourcepath", "leer", *QUELLEN,
                        str(adapter)], cwd=tmp, check=True)
        text = subprocess.check_output(["java", "-cp", ".", "PapVergleich"], cwd=tmp,
                                       input=eingaben, text=True)
    return text.splitlines()


def abrechnen(panel, rechner):
    index, zeilen = [], []
    for i, fall in enumerate(panel):
        for cent, klasse in loehne(fall):
            zeilen.append(f"{len(index)} {fall.jahr} {fall.monat} {cent} {klasse} {int(TYPEN[fall.typ].kind)}")
            index.append(i)
    antwort = rechner("\n".join(zeilen)+"\n") if index else []
    if len(antwort) != len(index):
        raise ValueError("Unvollständige Referenz")
    ausgabe = [[0, 0, 0] for _ in panel]
    for nr, (i, zeile) in enumerate(zip(index, antwort)):
        kennung, lst, soli = map(int, zeile.split())
        if kennung != nr or min(lst, soli) < 0:
            raise ValueError("Unzulässige oder vertauschte Referenzwerte")
        ausgabe[i][0] += 1
        ausgabe[i][1] += lst
        ausgabe[i][2] += soli
    return ausgabe


def pruefen(panel, rechner):
    if not panel or len(set(panel)) != len(panel):
        raise ValueError("Leere oder doppelte Prüffälle")
    referenzen = abrechnen(panel, rechner) if rechner else [None]*len(panel)
    daten = []
    for i, (f, ref) in enumerate(zip(panel, referenzen)):
        typ = replace(TYPEN[f.typ], warm_cent=f.warm)
        x = haushalt(f.jahr, f.monat, f.jobs, typ, f.kalt, f.stufe)
        if (x.brutto != sum(f.jobs)+typ.zweit_cent
                or x.netto != x.brutto-x.steuer-x.soli-x.beitraege
                or x.verfuegbar != x.netto+x.kindergeld+x.alg2+x.wohngeld+x.kinderzuschlag
                or x.budget != x.verfuegbar-f.warm
                or (x.alg2 and (x.wohngeld or x.kinderzuschlag))
                or x.verfuegbar < x.bedarf):
            raise ArithmeticError(f"Haushaltsidentität verletzt in Fall {i}")
        row = dict(id=i, **f._asdict(), **x._asdict())
        if ref:
            anzahl, lst, soli = ref
            row.update(abrufe=anzahl, pap_lst=lst if anzahl else None, pap_soli=soli if anzahl else None,
                       diff_lst=x.steuer-lst if anzahl else None, diff_soli=x.soli-soli if anzahl else None)
        daten.append(row)
    ergebnis = dict(haushalte=len(daten), extern=None, empirisch=None, freigabe=False)
    geprueft = [x for x in daten if x.get("abrufe")]
    if geprueft:
        ergebnis["extern"] = dict(
            abrechnungen=sum(x["abrufe"] for x in geprueft),
            haushalte_mit_abzugstest=len(geprueft),
            abweichende_haushalte=sum(bool(x["diff_lst"] or x["diff_soli"]) for x in geprueft),
            **{feld: dict(abweichungen=sum(x[feld] != 0 for x in geprueft),
                          max_cent=max(abs(x[feld]) for x in geprueft))
               for feld in ("diff_lst", "diff_soli")})
    return ergebnis, daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pap", type=Path, help="Quellverzeichnis der vier Java-Klassen")
    parser.add_argument("--ausgabe", type=Path, default=Path("output/forschung/pruefstand"))
    args = parser.parse_args()
    rechner = (lambda text: referenz(args.pap, text)) if args.pap else None
    bericht, daten = pruefen(list(faelle()), rechner)
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    with (args.ausgabe/"haushalte.csv").open("w", newline="", encoding="utf-8") as datei:
        writer = csv.DictWriter(datei, fieldnames=daten[0], delimiter=";")
        writer.writeheader()
        writer.writerows(daten)
    text = json.dumps(bericht, ensure_ascii=False, indent=2)
    (args.ausgabe/"haushalte.json").write_text(text+"\n", encoding="utf-8")
    print(text)
    if rechner and (not bericht["extern"] or bericht["extern"]["abweichende_haushalte"]):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
