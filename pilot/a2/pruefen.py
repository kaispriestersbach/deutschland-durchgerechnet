"""A2 · Wahlprogrammregister prüfen, suchen und optional mit externen PDFs abgleichen."""
import argparse
from contextlib import nullcontext
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

REGISTER = Path(__file__).with_name("register.json")
PARTEIEN = {"afd", "bsw", "union", "fdp", "gruene", "linke", "spd"}
PFADE = {"arbeit": "L1", "familie": "K1", "wohnen": "S2"}
CODES = {"bestimmt", "auslegungsbedürftig", "verfahrensziel", "offen", "schweigen", "beibehaltung"}


def lade():
    return json.loads(REGISTER.read_text(encoding="utf-8"))


def fordere(ok, ort):
    if not ok:
        raise ValueError(f"A2 · {ort} prüfen")


def texte(objekt, namen, ort):
    for name in namen.split():
        fordere(isinstance(objekt.get(name), str) and objekt[name].strip(), f"{ort} / {name}")


def einstufung(feld):
    """Welche Programmangaben darf ein Folgeschritt als solche übernehmen?"""
    code = feld["status"]
    fordere(code in CODES, "Status")
    betrag = feld["betrag"]
    if betrag is not None:
        fordere(code in {"bestimmt", "auslegungsbedürftig"}
                and feld["thema"] == "arbeit" and type(betrag) in (int, float)
                and 0 < betrag < float("inf") and feld["einheit"] == "Euro je Stunde",
                "Lohnziel und Einheit")
    else:
        fordere(feld["einheit"] is None, "Einheit ohne Betrag")
    teil = feld.get("teilregel", {})
    fordere(code != "bestimmt" or betrag is not None or teil.get("status") == "bestimmt",
            "bestimmte Teilregel")
    fordere(feld["annahme"] is None and feld["freigabe"] is False, "Rechensperre")
    return code, betrag, feld["einheit"], teil.get("status"), feld["freigabe"]


def gegenprobe(feld, regel=einstufung):
    neutral = {k: v for k, v in feld.items() if k not in ("id", "programm", "fundstellen", "leermeldung")}
    if "teilregel" in feld:
        neutral["teilregel"] = {"status": feld["teilregel"]["status"]}
    soll = regel(neutral)
    for name in PARTEIEN:
        fordere(regel(dict(neutral, programm=name)) == soll, "Parteitausch")


def pruefe(daten):
    schluss = date.fromisoformat(daten["informationsschluss"])
    fordere(schluss == date(2025, 2, 22) and daten["status"] == "Vorentwurf"
            and daten["pilotbeschluss"] is False and daten["stimmen"] == [], "Prüfstand")
    programme = daten["programme"]
    fordere(set(programme) == PARTEIEN, "Programmauswahl")
    for p, q in programme.items():
        texte(q, "name titel fassung url sha256", p)
        fordere(q["url"].startswith("https://") and q["belege"]
                and all(b.startswith("https://") for b in q["belege"]), p)
        fordere(q["datei"] == p + ".pdf" and re.fullmatch("[0-9a-f]{64}", q["sha256"])
                and q["seiten"] > 0 and q["bytes"] > 0, f"{p} / Datei")
        fordere(date.fromisoformat(q["datum"]) <= schluss
                and date.fromisoformat(q["pdf_erstellt"]) <= schluss
                and schluss < date.fromisoformat(q["abruf"]) <= date.fromisoformat(daten["stand"])
                and q["erstverfuegbarkeit_datei"] is None, f"{p} / Zeitstand")
    offen = {(p, t) for p in PARTEIEN for t in PFADE}
    for f in daten["felder"]:
        p, t, ort = f["programm"], f["thema"], f["id"]
        fordere((p, t) in offen and ort == f"{p}-{t}", ort)
        offen.remove((p, t))
        texte(f, "zielgruppe instrument zeitraum finanzierung zustaendigkeit grenze wechselwirkung", ort)
        texte(f["p08"], "beschluss vollzug datenstand", ort)
        fordere(f["p08"]["pfad"] == PFADE[t], ort)
        seiten = set()
        for fund in f["fundstellen"]:
            seite = fund["seite"]
            fordere(type(seite) is int and 1 <= seite <= programme[p]["seiten"], ort)
            texte(fund, "suchbegriff", ort)
            seiten.add(seite)
        fordere(seiten, ort)
        if "teilregel" in f:
            teil = f["teilregel"]
            texte(teil, "gegenstand", ort)
            fordere(teil["status"] in CODES and teil["seite"] in seiten, ort)
        fordere((f["status"] == "schweigen") == ("leermeldung" in f), ort)
        if "leermeldung" in f:
            leer = f["leermeldung"]
            texte(leer, "umfang ergebnis", ort)
            fordere(leer["suchbegriffe"] and all(s.strip() for s in leer["suchbegriffe"])
                    and set(leer["trefferseiten"]) <= seiten, ort)
        gegenprobe(f)
    fordere(not offen, f"Fehlende Kombinationen {offen}")


def normalisiere(s):
    s = re.sub(r"-\s*\n(?=[a-zäöü])", "", s.replace("\u00ad", ""))
    return " ".join(s.casefold().split())


def treffer(seiten, begriffe):
    muster = [normalisiere(wort) for wort in begriffe]
    return [nr for nr, text in enumerate(seiten, 1) if any(w in text for w in muster)]


def abgleich(f, seiten):
    for fund in f["fundstellen"]:
        nr, wort = fund["seite"], fund["suchbegriff"]
        fordere(normalisiere(wort) in seiten[nr - 1], f"{f['id']} / PDF {nr} / {wort}")
    if "leermeldung" in f:
        leer = f["leermeldung"]
        fordere(treffer(seiten, leer["suchbegriffe"]) == leer["trefferseiten"], f["id"])


def lese_pdf(pfad, q):
    roh = pfad.read_bytes()
    fordere(roh.startswith(b"%PDF-") and len(roh) == q["bytes"]
            and hashlib.sha256(roh).hexdigest() == q["sha256"], f"{pfad} / SHA-256 oder Dateityp")
    text = subprocess.check_output(["pdftotext", "-q", "-enc", "UTF-8", str(pfad), "-"],
                                   encoding="utf-8", timeout=60)
    seiten = text.rstrip("\n").split("\f")
    fordere(seiten.pop() == "" and len(seiten) == q["seiten"], f"{pfad} / Seitenzahl")
    return [normalisiere(s) for s in seiten]


def originalvergleich(daten, archiv, suche=None, abrufen=False):
    archiv = archiv.resolve()
    if abrufen:
        fordere(REGISTER.resolve().parents[2] not in (archiv, *archiv.parents), "externe Ablage")
        archiv.mkdir(parents=True, exist_ok=True)
    for p, q in daten["programme"].items():
        ziel = archiv / q["datei"]
        with (tempfile.TemporaryDirectory() if abrufen else nullcontext()) as tmp:
            pfad = ziel
            if abrufen and not ziel.exists():
                pfad = Path(tmp) / q["datei"]
                subprocess.run(["curl", "-q", "-fsSL", "--proto", "=https", "--max-time", "90",
                                "--max-filesize", str(q["bytes"]), "-o", str(pfad), q["url"]],
                               check=True)
            seiten = lese_pdf(pfad, q)
            for f in daten["felder"]:
                if f["programm"] == p:
                    abgleich(f, seiten)
            if pfad != ziel:
                with ziel.open("xb") as datei:
                    datei.write(pfad.read_bytes())
        if suche:
            print(q["name"], "· PDF-Seiten", treffer(seiten, [suche]))
    print("7 Originale einschließlich Dateigröße, SHA-256, Seiten, Suchankern und Leermeldung geprüft.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suche", help="Text im Register, mit Archiv auch in den Volltexten")
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument("--archiv", type=Path, help="Originale nur lesen und prüfen")
    gruppe.add_argument("--abrufen", type=Path, help="Fehlende Originale extern abrufen und prüfen")
    args = parser.parse_args()
    daten = lade()
    pruefe(daten)
    print("21 Felder geprüft. 147 Parteitausche. Keine menschlichen Voten oder Pilotfreigabe.")
    if args.suche:
        for f in daten["felder"]:
            q = daten["programme"][f["programm"]]
            if normalisiere(args.suche) in normalisiere(json.dumps(f, ensure_ascii=False) + q["name"]):
                print(f["id"], f["status"], f["instrument"], f["zeitraum"], f["grenze"])
                print(" ".join(q["url"] + "#page=" + str(s) for s in
                               sorted({fund["seite"] for fund in f["fundstellen"]})))
    if args.archiv or args.abrufen:
        originalvergleich(daten, args.archiv or args.abrufen, args.suche, bool(args.abrufen))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
        raise SystemExit(f"Prüfung abgebrochen · {exc}")
