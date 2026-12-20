"""Leere Arbeitsbögen für P11/G5. Keine Ergebnisse oder personenbezogenen Angaben."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from random import SystemRandom
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]

PAKET = "b4e8ec780b42e06ddcea424b6405da8fc4b3607e576fb4420ac93919f04febcb"
KARTE = ("Für einen Modelljob steigt die Untergrenze von 13,50 auf 15,00 Euro je Stunde. "
         "Der Stundenlohn entspricht jeweils genau der Untergrenze. "
         "Im betrachteten Monat werden jeweils 6.000 Minuten bezahlt.")
FRAGEN = ("Wie legen Sie die Aussage und ihre Reichweite aus?",
          "Was bleibt mehrdeutig und wie behandeln Sie es?",
          "Welche Belegstufe ist gerechtfertigt und warum?",
          "Was würden Sie ausgeben? Bitte Einheit, Rechnung und Grenzen angeben.")


def lade(datei):
    return json.loads((ROOT / "forschung" / datei).read_bytes())


def quellen():
    # P11 hat einen eigenen Modulpfad. Seine Prüfung läuft wie im Übergabepaket.
    subprocess.run([sys.executable, "-B", ROOT / "forschung/p11/pruefen.py"],
                   cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    p09 = lade("p09/vertrag.json")
    g = p09["gemeinsam"]
    regel = (g["stundenlohn_cent"], p09["regeln"]["reform"]["untergrenze_cent"],
             g["bezahlte_minuten"])
    namen = lade("p01/register.json")["programme"]
    if (lade("p11/paket.json")["paket_sha256"] != PAKET or regel != (1350, 1500, 6000)
            or len(namen) != 7 or len(set(namen)) != 7):
        raise ValueError("Paket, Testfall oder Namensliste erneut prüfen")
    return namen


def bogen(nummer, name=None):
    zeilen = ["# Einzelprüfung " + nummer, "",
              "Erfundene Testkarte. Keine Wiedergabe einer tatsächlichen Forderung.", ""]
    if name is not None:
        zeilen.extend(["Fiktive Zuordnung für diese Aufgabe – " + name, ""])
    zeilen += [KARTE, "", "Bitte allein bearbeiten. Keine Namen oder Kontaktdaten eintragen.", ""]
    for frage in FRAGEN:
        zeilen += ["## " + frage, "", "[Antwort und Begründung]", ""]
    return "\n".join(zeilen + ["Abgabe am [Datum, Uhrzeit und Zeitzone]", ""])


def vorlagen(zufall=None):
    rng = zufall if zufall is not None else SystemRandom()
    a = quellen()
    rng.shuffle(a)
    versatz = rng.randrange(1, len(a))
    b = a[versatz:] + a[:versatz]
    dateien = {}
    u = ["# Nur für die Prüfperson", "", "P11/G5, Inhaltskennung " + PAKET, "",
         "Gleicher Text in wechselnder Reihenfolge. Die Zuordnungen sind fiktiv.", "",
         "| Fiktiver Name | Kennung A | Kennung B | A gegen A0 | B gegen B0 | A gegen B |",
         "|---|---|---|---|---|---|"]
    for rolle, folge in [("A", a), ("B", b)]:
        dateien[f"{rolle}/1/{rolle}0.md"] = bogen(rolle + "0")
        for i, name in enumerate(folge, 1):
            dateien[f"{rolle}/2/{rolle}{i}.md"] = bogen(rolle + str(i), name)
    for name in sorted(a):
        u.append(f"| {name} | A{a.index(name)+1} | B{b.index(name)+1} | | | |")
    u.extend(["", "Auch A0 gegen B0 prüfen. Je Vergleich alle vier Antworten und Gründe "
              "getrennt beurteilen. Abweichungen vor einer Schlichtung festhalten.", "",
              "## Befund je Abweichung", "", "Karten und Feld [offen]", "",
              "Unterschied und Auswirkung [offen]", "", "Sperre und Klärung [offen]", "",
              "Nachprüfung und Bezug zum P11-Prüfbogen [offen]", "",
              "## Unveränderte leere Vorlagen", ""])
    for pfad, text in sorted(dateien.items()):
        u.append(f"- {pfad} – {sha256(text.encode()).hexdigest()}")
    dateien["U/vergleich.md"] = "\n".join(u) + "\n"
    return dateien


def schreiben(ziel, dateien):
    erwartet = {f"{r}/{1 if i == 0 else 2}/{r}{i}.md" for r in "AB" for i in range(8)}
    if set(dateien) != erwartet | {"U/vergleich.md"}:
        raise ValueError("Unvollständige oder zusätzliche Ausgaben")
    ziel = ziel.resolve()
    if ziel == ROOT or ROOT in ziel.parents:
        raise ValueError("Für die Übergabe einen neuen Ordner außerhalb des Projekts wählen")
    ziel.mkdir(mode=0o700, exist_ok=False)
    for pfad, text in dateien.items():
        datei = ziel / pfad
        datei.parent.mkdir(parents=True, exist_ok=True)
        with datei.open("xb") as f:
            f.write(text.encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path)
    args = parser.parse_args()
    material = vorlagen()
    if args.export:
        schreiben(args.export, material)
    print("G5 · Zwei verdeckte und 14 benannte Testkarten, ein leerer Vergleichsbogen. Kein Votum.")
