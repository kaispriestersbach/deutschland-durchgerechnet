"""Lokale Arbeitsunterlagen zu #72. Nur Leerbögen und öffentlich dokumentierte Vorgaben."""
import argparse
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile, ZipInfo

from pilot.stand.bauen import HIER, REPO, aufgaben

ROOT = HIER.parents[1]
LISTEN = {
    "1-grundlage": (468, "forschung/p05/pruefen.py"),
    "2-register": (580, "pilot/literatur/abgleich.py"),
    "3-berichte": (92, "pilot/literatur/berichte.py"),
    "4-crossref": (134, "pilot/literatur/nachsuche.py"),
    "5-web": (85, "pilot/literatur/nachsuche.py"),
}


def check(b, msg):
    if not b:
        raise ValueError(msg)


def lese(name):
    p = ROOT/name
    check(p.resolve() == p and ROOT in p.parents and p.is_file(), name)
    return p.read_bytes()


def inventar():
    tasks = {x["nummer"]: x for x in aufgaben() if x["weiter"]}
    rows = json.loads(lese("pilot/stand/abnahme.json"))
    check([x["nr"] for x in rows] == [f"{i:02}" for i in range(1, 51)]
          and {x["issue"] for x in rows} == tasks.keys() and len(tasks) == 28, "Aufgabenstand")
    for x in rows:
        t = tasks[x["issue"]]
        modul = t["id"].lower().replace("-", "")
        pfad = ("forschung" if t["phase"] == 0 else "pilot") + "/" + modul
        dateien = {x["beleg"], pfad+"/README.md", pfad+"/pruefen.py"}
        if modul == "a1":
            dateien.update(["pilot/a1/lohn.md", "pilot/a1/betreuung.md",
                            "forschung/p12/entscheidung.json"])
        x.update(modul=t["id"], issue_url=REPO+"/issues/"+str(x["issue"]),
                 sha256={k: sha256(lese(k)).hexdigest() for k in sorted(dateien)})
        check(x["nachweise"] and len(set(x["nachweise"])) == len(x["nachweise"]), x["nr"])
    return rows


def schreibe(ziel, daten):
    with ziel.open("xb") as f:
        f.write(daten if isinstance(daten, bytes) else daten.encode())


def leere_blaetter(ziel):
    rows = inventar()
    ziel.mkdir(mode=0o700)
    text = ["# Übergabe zu #72", "",
            "Arbeitsstand 22.12.2026 für die Koordination. Alle 50 Abnahmen offen. "
            "Keine Einzelprotokolle, Verträge oder Forschungsdaten hier ablegen. "
            "Für den späteren Einsatz eine getrennte geschützte Ablage vereinbaren. "
            "Ein Verweis auf eine Arbeitsunterlage belegt keine Erfüllung.", "",
            "Zuerst 01 organisieren, parallel 03, 04 und 27 vorbereiten. "
            "Die fünf Bögen in 03 umfassen den lokalen Nachtrag von 311 Fundstellen. "
            "Bei 38 und 47–49 die zukünftigen Termine beachten. "
            "Bei 46 nur den Auftrag an das zweite Team geben. "
            "Die Prüfsummen in inventar.json beziehen sich auf die Arbeitsunterlagen der jeweiligen Module.", ""]
    for x in rows:
        n = x["nr"]
        titel = f"{n} · {x['modul']} · {x['titel']}"
        text.append(f"- [{titel}]({n}.md) · {x['rolle']} · [#{x['issue']}]({x['issue_url']})")
        bogen = [f"# {titel}", "", f"{x['rolle']} · [#{x['issue']}]({x['issue_url']})", "",
                 x["auftrag"], "", "Arbeitsunterlage im Projekt", "", chr(96)+x["beleg"]+chr(96),
                 "", "## Noch zu belegen", ""]
        bogen.extend("- [ ] " + k + " · Belegverweis ______" for k in x["nachweise"])
        bogen.extend(["", "Prüffassung und Zeitpunkt ______", "", "Vorwissen und Interessenerklärung ______",
                      "", "Grenzen, Gegenstimmen und gesperrte Aussagen ______",
                      "", "Zuständige Stelle, Frist und Nachprüfung ______",
                      "", "Entscheidungsnachweis ______", "", "Status offen. Keine automatische Freigabe."])
        schreibe(ziel/(n+".md"), "\n".join(bogen)+"\n")
    schreibe(ziel/"Start.md", "\n".join(text)+"\n")
    schreibe(ziel/"inventar.json", json.dumps(rows, ensure_ascii=False, indent=2)+"\n")


def ausfuehren(*args):
    return subprocess.run([sys.executable, "-B", *args], cwd=ROOT, check=True,
                          stdout=subprocess.PIPE).stdout


def zippen(ziel, inhalt):
    sums = "".join(f"{sha256(b).hexdigest()}  {n}\n" for n, b in sorted(inhalt.items()))
    with ZipFile(ziel, "x") as z:
        for name, daten in sorted({**inhalt, "SHA256.txt": sums.encode()}.items()):
            z.writestr(ZipInfo(name, (2026, 12, 22, 0, 0, 0)), daten)


def material(ziel, quellen, programme):
    check(ROOT not in ziel.resolve().parents and ziel.resolve() != ROOT, "Externe Ablage erforderlich")
    leere_blaetter(ziel)
    schreibe(ziel/"Originalkontrolle.json", ausfuehren(
        "pilot/programmpruefung/pruefen.py", "--originale", programme.resolve()))
    ausfuehren("pilot/programmpruefung/pruefen.py", "--vorlagen", ziel/"Programme")
    ausfuehren("pilot/designpruefung/namensprobe.py", "--export", ziel/"Namen")
    ausfuehren("pilot/moderation/bogen.py", "--bogen", ziel/"Moderation.html")
    ausfuehren("pilot/h2/pruefen.py", "--vorlage", ziel/"H2")
    ausfuehren("pilot/h2/pruefen.py", "--vergleich", ziel/"H2")
    ausfuehren("forschung/p11/export.py", ziel/"P11.zip")
    schreibe(ziel/"Erstkontakt.md", lese("pilot/designpruefung/auftrag.md"))
    schreibe(ziel/"H1-Auftrag.json", lese("pilot/h1/auftrag.json"))
    zusatz = {"3-berichte": [quellen.resolve()], "4-crossref": ["--crossref", quellen.resolve()/"cr"]}
    boegen, ids = {}, set()
    for name, (anzahl, skript) in LISTEN.items():
        argumente = [skript, *zusatz.get(name, [])]
        daten = ausfuehren(*argumente, "--bogen")
        zeilen = list(csv.reader(io.StringIO(daten.decode())))
        check(zeilen[0] == "id titel url doi votum grund beleg rolle zeitpunkt".split()
              and len(zeilen) == anzahl+1 and all(len(r) == 9 and not any(r[4:])
              and not any(s.lstrip().startswith(("=", "+", "-", "@")) for s in r[:4])
              for r in zeilen[1:]), name)
        ids.update(r[0] for r in zeilen[1:])
        boegen[name+".csv"] = daten
        if name != "1-grundlage":
            schreibe(ziel/(name+"-herkunft.json"), ausfuehren(*argumente))
    check(len(ids) == 1359, "Trefferkennungen")
    for r in "AB":
        zippen(ziel/f"Literatur-{r}.zip", {**boegen, "Anleitung.md": lese("pilot/literatur/Sichtung.md"),
                                         "Rolle.txt": (r+"\n").encode()})
        zippen(ziel/f"Programme-{r}.zip", {"Anleitung.md": lese("pilot/programmpruefung/anleitung.md"),
              **{name: (ziel/"Programme"/r/name).read_bytes() for name in ("a2.json", "wohnen.json")}})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ziel", type=Path)
    p.add_argument("--quellen", type=Path)
    p.add_argument("--programme", type=Path)
    a = p.parse_args()
    if a.quellen and a.programme:
        material(a.ziel.absolute(), a.quellen, a.programme)
    elif a.quellen or a.programme:
        p.error("Beide Quellordner angeben")
    else:
        leere_blaetter(a.ziel)
