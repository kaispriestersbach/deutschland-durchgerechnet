"""Prüft ausschließlich neutrale Eingaben und exportiert die lokale Modellabgabe."""
import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path

HIER = Path(__file__).resolve().parent
PROGRAMME = ("afd", "bsw", "fdp", "gruene", "linke", "spd", "union")
FELDER = dict(zip(
    ("Haushalt Steuern Vermögen Sozialhilfe Asyl Integration Rente Pflege Arbeit "
     "Familie Betreuung Bildung Gesundheit Wirtschaft Sparen Forschung Infrastruktur "
     "Verwaltung Wohnen Energie Klima Verkehr Landwirtschaft Natur Europa Geldpolitik "
     "Außenpolitik Verteidigung Sicherheit Justiz Gleichstellung Demokratie Kultur "
     "Sport Digitales").split(),
    ("HA ST VE SO MI ZI RE PF LO FA KI BI GE UN FI FO IN BE WO EN KL MO AG NA "
     "EU GA AU VW SI JU VI DE KU SP DI").split(),
))
SPALTEN = ["Textteil", "Nr", "Typ", "Feld", "Modellthema", "Kurzfassung", "Vorbehalt"]


def sha(daten):
    return hashlib.sha256(daten).hexdigest()


def tabelle(zeilen):
    datei = io.StringIO()
    csv.writer(datei, delimiter=";", lineterminator="\n").writerows(zeilen)
    return datei.getvalue().encode("utf-8")


def eingang(ordner):
    for zeile in (HIER / "eingang.sha256").read_text(encoding="utf-8").splitlines():
        soll, name = zeile.split()
        if sha((ordner / name).read_bytes()) != soll:
            raise ValueError(f"{name} weicht vom eingefrorenen Eingang ab.")
    texte = {}
    for partei in PROGRAMME:
        with (ordner / partei / "bogen.csv").open(encoding="utf-8", newline="") as datei:
            leser = csv.reader(datei, delimiter=";")
            next(leser)
            for programm, seite, kennung, satz, *rest in leser:
                if (programm != partei or not kennung.startswith(f"{partei}-{int(seite):03}-")
                        or kennung in texte or any(rest)):
                    raise ValueError(f"Ungeeigneter Bogen bei {kennung}")
                texte[kennung] = satz
    return texte


def vorbereiten(ordner, bogen, archiv):
    """Erstellt einen neuen Eingabeordner ohne Ergebnisse aus dem Projekt."""
    ordner.mkdir(parents=True, exist_ok=False)
    with bogen.open(encoding="utf-8", newline="") as datei:
        kopf, *zeilen = csv.reader(datei, delimiter=";")
    if len(zeilen) != 13882 or any(any(z[4:]) for z in zeilen):
        raise ValueError("Nur vollständigen leeren Bogen verwenden")
    for partei in PROGRAMME:
        ziel = ordner / partei
        ziel.mkdir()
        (ziel / "bogen.csv").write_bytes(tabelle([kopf] + [z for z in zeilen if z[0] == partei]))
        (ziel / "original.pdf").write_bytes((archiv / (partei + ".pdf")).read_bytes())
    for name in ("anweisung.txt", "codieren.py"):
        (ordner / name).write_bytes((HIER / name).read_bytes())
    eingang(ordner)


def schutz(inhalt, original):
    """Verhindert Textübernahmen und Tabellenformeln im öffentlichen Export."""
    woerter = re.findall(r"\w+", inhalt.lower())
    quelle = " ".join(re.findall(r"\w+", original.lower()))
    if (len(inhalt) > 180 or inhalt.startswith(("=", "+", "-", "@"))
            or any(" ".join(woerter[i:i+7]) in quelle for i in range(len(woerter)-6))):
        return ""
    return inhalt


def ausgabe(kennung, satz, daten, laenge):
    if daten.strip() == "K":
        yield [kennung, 0, "K", "", "", "", ""]
        return
    zeilen = [z.strip() for z in daten.splitlines() if z.strip()] or [""]
    for nr, zeile in enumerate(zeilen, 1):
        merker = []
        teile = [t.strip() for t in zeile.split("|", 2)]
        if len(teile) != 3 or teile[0] not in {"M", "Z", "E", "A", "P"} or not all(teile):
            art, thema, text = "?", "", ""
            merker.append("Format")
        else:
            art, thema, text = teile
            if thema not in FELDER:
                merker.append("Thema")
            thema = schutz(thema, satz)
            text = schutz(text, satz)
            if not text:
                merker.append("Kurzfassung lokal")
        if laenge >= 64:
            merker.append("Längenlimit")
        yield [kennung, nr, art, FELDER.get(thema, "?"), thema, text, ", ".join(merker)]


def export(ordner):
    texte = eingang(ordner)
    roh = (ordner / "abgabe.jsonl").read_bytes()
    abgaben = {}
    for zeile in roh.decode("utf-8").splitlines():
        k, inhalt, n = json.loads(zeile)
        if k not in texte or k in abgaben:
            raise ValueError(f"Unbekannte oder doppelte Kennung {k}")
        abgaben[k] = list(ausgabe(k, texte[k], inhalt, n))
    if abgaben.keys() != texte.keys():
        raise ValueError(f"Noch {len(texte)-len(abgaben)} Textteile offen")
    print("Rohabgabe", sha(roh))
    return tabelle([SPALTEN] + [z for k in texte for z in abgaben[k]])


def codes(daten):
    """Im Projekt nur maschinelle Signale veröffentlichen, keine ungeprüften Modelltexte."""
    zeilen = csv.DictReader(io.StringIO(daten.decode("utf-8")), delimiter=";")
    kopf = ["Textteil", "Nr", "Typ", "Feld", "Vorbehalt"]
    return tabelle([kopf] + [[z[f] for f in kopf] for z in zeilen])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    parser.add_argument("--vorbereiten", nargs=2, type=Path, metavar=("BOGEN", "ARCHIV"))
    args = parser.parse_args()
    if args.vorbereiten:
        vorbereiten(args.ordner, *args.vorbereiten)
    else:
        daten = export(args.ordner)
        (args.ordner / "kontrolle.csv").write_bytes(daten)
        (args.ordner / "signale.csv").write_bytes(codes(daten))
        print("Export", sha(daten))
        print("Signale", sha(codes(daten)))
