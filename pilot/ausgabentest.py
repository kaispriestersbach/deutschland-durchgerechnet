"""D2 · Browserexport vollständig nachrechnen und Ausgabebestand auf Warnzeichen sichten."""
import argparse
import csv
from decimal import Decimal
import json
from pathlib import Path
import re
import subprocess


def pruefe_csv(datei, daten):
    with datei.open(encoding="utf-8-sig", newline="") as stream:
        tab = csv.DictReader(stream, delimiter=";")
        zeilen = list(tab)
        if len(set(tab.fieldnames)) != len(tab.fieldnames) or len(tab.fieldnames) != 24:
            raise ValueError("CSV-Kopf")
    varianten = [daten["basis"]] + [v for v in daten["varianten"]
                                    if (v["paket"], v["stunden"], v["geschlossen"])
                                    in {("A", 100, True), ("B", 85, False)}]
    kontext = {"Fassung": daten["fassung"], **daten["kontext"]}
    erwartet = {}
    for fall in [*varianten, None]:
        if fall:
            optionen = [fall["paket"], "Vorgabe" if fall["paket"] == "Basis" else "Eigenes Szenario",
                        str(fall["stunden"]), format(Decimal(fall["satz_cent"]) / 100, ".2f").replace(".", ","),
                        str(fall["von"]), str(fall["bis"]), "ja" if fall["geschlossen"] else "nein"]
            merkmale = daten["kennzahlen"] + daten["luecken"]
        else:
            optionen = ["Studie"] + [""] * 6
            merkmale = daten["studien"]
        for k in merkmale:
            wert = ""
            if k.get("einheit"):
                teiler = {"€/Monat": 100, "h/Woche": 60}[k["einheit"]]
                wert = str(Decimal(fall[k["id"]]) / teiler).replace(".", ",")
            felder = ["Paket", "Einstellung", "Arbeitsstunden_Monat", "Euro_Stunde",
                      "Kita_von", "Kita_bis", "Mittwoch_geschlossen"]
            erwartet[optionen[0], k["id"]] = {
                **kontext, **dict(zip(felder, optionen)), "Kennung": k["id"], "Kennzahl": k["titel"],
                "Status": k["status"], "Wert": wert, "Einheit": k.get("einheit", ""),
                "Formel_oder_Grund": k.get("formel") or k.get("grund") or k.get("befund"),
                "Maßnahme_oder_Prüfschritt": k.get("massnahme") or k.get("naechster_schritt") or k.get("grenze"),
                "Quelle": k["quelle"], "Link": k["url"]}
    if len(zeilen) != 43 or len(erwartet) != 43:
        raise ValueError("Zahl der CSV-Zeilen")
    for nr, z in enumerate(zeilen, 2):
        if z != erwartet.pop((z.get("Paket"), z.get("Kennung")), None):
            raise ValueError(f"CSV-Zeile {nr} fehlt, ist doppelt oder weicht ab")
    return len(zeilen)


WARNUNG = re.compile(
    r"[\w.+-]+@[\w.-]+\.[a-z]{2,}|/(?:Users|home)/[^/\s]+/|-----BEGIN [\w ]*PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_[a-z0-9]{30,}|github_pat_[a-z0-9_]{40,})|"
    r'''["'](?:vorname|nachname|telefon|anschrift|geburtsdatum|teilnehmer_id|proband_id|transkript|e-mail|ip_adresse)["']\s*:''',
    re.I)


def sichten(pfad):
    if pfad.is_symlink() or pfad.suffix.lower() not in {
            ".md", ".html", ".js", ".css", ".svg", ".py", ".ts", ".cjs", ".yaml", ".yml", ".toml",
            ".log", ".csv", ".lock", ".txt", ".json", ".png", ".pdf", ""}:
        raise ValueError("Dateityp gesondert untersuchen")
    if pfad.suffix == ".png":
        return "Bild separat sichten"
    if pfad.suffix == ".pdf":
        if not subprocess.check_output(["pdfdetach", "-list", pfad]).startswith(b"0 "):
            raise ValueError("PDF-Anhang gesondert untersuchen")
        inhalt = subprocess.check_output(["pdftotext", pfad, "-"]).decode("utf-8")
    else:
        inhalt = pfad.read_text(encoding="utf-8")
    if WARNUNG.search(inhalt):
        raise ValueError("Warnzeichen gefunden, vertraulich prüfen")
    return "Text"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="probe.csv aus dem C3-Browsertest")
    parser.add_argument("--git", action="store_true", help="Versionierte Dateien der Arbeitskopie")
    parser.add_argument("ausgaben", nargs="*", type=Path)
    args = parser.parse_args()
    if args.csv:
        daten = json.loads(Path("pilot/c3/daten.json").read_text(encoding="utf-8"))
        print(pruefe_csv(args.csv, daten), "Zeilen mit je 24 Feldern bestätigt")
    pfade = args.ausgaben + ([args.csv] if args.csv else [])
    if args.git:
        pfade += [Path(p) for p in subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0") if p]
    if not pfade:
        parser.error("Mindestens eine Quelle angeben")
    bilder = sum(sichten(p) != "Text" for p in pfade)
    print(len(pfade), "Dateien gesichtet, davon", bilder, "Bilder separat prüfen. Keine Freigabe.")


if __name__ == "__main__":
    main()
