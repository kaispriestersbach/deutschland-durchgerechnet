"""Prüfung der Programmlektüre. Keine öffentliche Ausgabe von Volltexten."""

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
from collections import defaultdict, Counter

ORT = Path(__file__).resolve().parent
WURZEL = ORT.parents[1]
QUELLEN = json.loads((WURZEL / "pilot/a2/register.json").read_text(encoding="utf-8"))["programme"]
AUFTRAEGE = {f"R{i}": 79 + i for i in range(10)}
MARKEN = {
    "Absicht": r"\b(wir |will |wollen |forder|soll|muss|müssen|bedarf es|einführ|abschaff|unterstütz|stärk|erhöh|beend|senk|verbot|verbiet|sicherstell|ermöglich|ausbau)",
    "Grenze": r"\b(nur|kein\w*|nicht|ohne|statt|außer\w*|ausnahme\w*|sofern|wenn|soweit|mindestens|höchstens|bis|ab|lehnen|gegen)\b",
    "Zahl": r"\d|prozent|euro\b|milliard|million|drittel|hälfte|doppelt|halbier",
    "Zeit": r"\b(20\d\d|monat\w*|jähr\w*|jahr\w*|woche\w*|tage\w*|sofort|schrittweise|langfristig|unverzüglich|befristet)\b",
    "Finanzierung": r"finanz|bundesmittel|ausgaben|einnahmen|kosten|zuschuss|beiträge|entlast|haushaltsmittel",
}
TRENNER = re.compile(r"(?<=[.!?])\s+(?=[A-ZÄÖÜ„»])|(?=[▪✔•\x84])")


def lesen(datei):
    with (ORT / datei).open(encoding="utf-8", newline="") as stream:
        zeilen = list(csv.DictReader(stream, delimiter=";"))
    for i, eintrag in enumerate(zeilen, 2):
        if None in eintrag or not all(v and v.strip() for v in eintrag.values()):
            raise ValueError(f"{datei} Zeile {i} unvollständig")
    return zeilen


def eindeutig(zeilen, schluessel):
    index = {x[schluessel]: x for x in zeilen}
    if len(index) != len(zeilen):
        raise ValueError(f"Doppelter Schlüssel {schluessel}")
    return index


def seitenindex(befunde, felder):
    seiten = defaultdict(list)
    for x in befunde:
        k, f, a, b = x["Programm"], x["Feld"], int(x["Von"]), int(x["Bis"])
        if k not in QUELLEN or not 1 <= a <= b <= QUELLEN[k]["seiten"]:
            raise ValueError(f"Unzulässige Seite {x}")
        if f not in felder and f not in ("X", "K"):
            raise ValueError(f"Feld fehlt {x}")
        if not re.fullmatch(fr"{k}-{a:03}-{f}\d*", x["ID"]):
            raise ValueError(f"Kennung passt nicht {x}")
        for p in range(a, b + 1):
            seiten[k, p].append(x)
    for k, q in QUELLEN.items():
        for p in range(1, q["seiten"] + 1):
            z = seiten[k, p]
            if not z or (len(z) > 1 and any(x["Feld"] in ("K", "X") for x in z)):
                raise ValueError(f"Fehlende oder widersprüchliche Einordnung {k} {p}")
    return seiten


def fallanker(befunde):
    index = eindeutig(befunde, "ID")
    faelle = eindeutig(lesen("prueffaelle.csv"), "Fall")
    anker = []
    for fall in faelle.values():
        b = index.get(fall["Fundstelle"])
        if not b or b["Feld"] in {"K", "X"} or not int(b["Von"]) <= int(fall["PDF"]) <= int(b["Bis"]):
            raise ValueError(f"Unpassender Fallbeleg {fall}")
        anker.append({"Programm": b["Programm"], "Seite": fall["PDF"], "Anker": fall["Anker"]})
    if len(anker) != 34 or {x["Programm"] for x in anker} != set(QUELLEN):
        raise ValueError("Prüffälle unvollständig")
    return anker


def pruefen():
    felder = eindeutig(lesen("anforderungen.csv"), "Feld")
    befunde = lesen("fundstellen.csv")
    fallanker(befunde)
    seiten = seitenindex(befunde, felder)
    if len(felder) != 35 or len(seiten) != 644 or set(felder) != {x["Feld"] for x in befunde} - {"K", "X"}:
        raise ValueError("Abdeckung der sieben Programme geändert")
    for f, x in felder.items():
        if x["Auftrag"] not in AUFTRAEGE or set(x["Verbindung"].split()) - felder.keys():
            raise ValueError(f"Auftrag oder Querverweis fehlt bei {f}")
        if x["Stufe"] not in set("DESQ") or x["Vorrang"] not in set("ABC"):
            raise ValueError(f"Einstufung fehlt bei {f}")
        re.compile(x["Suchmuster"], re.I)
    vergleiche = lesen("vergleich.csv")
    eindeutig(vergleiche, "ID")
    fragen = defaultdict(set)
    for x in vergleiche:
        k, p = x["Programm"], int(x["Seite"])
        if (k, p) not in seiten or x["Feld"] not in felder or x["Art"] not in set("DESQ"):
            raise ValueError(f"Vergleich ohne Bezug {x}")
        fragen[x["Thema"]].add(k)
    if len(vergleiche) != 105 or len(fragen) != 15 or any(g != set(QUELLEN) for g in fragen.values()):
        raise ValueError("Unvollständiger Vergleich")
    return felder, befunde, seiten, vergleiche


def normieren(s):
    # Sichtbare Seitenwechsel bleiben erhalten. Keine rekonstruierten Wörter über Seiten hinweg.
    s = re.sub(r"(?<=\w)-\s*\n(?=[a-zäöüß])", "", s)
    return " ".join(s.replace("\x08", " ").replace("\xad", "").split())


def volltext(archiv, q):
    datei = archiv / q["datei"]
    if hashlib.sha256(datei.read_bytes()).hexdigest() != q["sha256"]:
        raise ValueError(f"Falsche PDF-Fassung {datei}")
    daten = subprocess.check_output(["pdftotext", "-q", "-enc", "UTF-8", str(datei), "-"])
    seiten = daten.decode("utf-8").split("\f")
    if seiten[-1] == "":
        seiten.pop()
    if len(seiten) != q["seiten"]:
        raise ValueError(f"Abweichende Seitenzahl {datei}")
    return [normieren(s) for s in seiten]


def teilen(s):
    teile = [t.strip() for t in TRENNER.split(s) if t.strip()]
    if re.sub(r"\s", "", "".join(teile)) != re.sub(r"\s", "", s):
        raise ValueError("Textverlust beim Teilen")
    return teile


def auswerten(archiv, felder, seiten, vergleiche):
    muster = {f: re.compile(x["Suchmuster"], re.I) for f, x in felder.items()}
    marken = {k: re.compile(m, re.I) for k, m in MARKEN.items()}
    ausgabe = []
    for k, q in QUELLEN.items():
        texte = volltext(archiv, q)
        for x in vergleiche:
            if x["Programm"] == k and x["Anker"].casefold() not in texte[int(x["Seite"])-1].casefold():
                raise ValueError(f"Textanker fehlt {x}")
        for p, s in enumerate(texte, 1):
            gruppen = seiten[k, p]
            inhalt = sorted({x["Feld"] for x in gruppen} - {"X", "K"})
            teile = []
            for i, t in enumerate(teilen(s), 1):
                signale = [f for f, r in muster.items() if r.search(t)]
                hinweise = [m for m, r in marken.items() if r.search(t)]
                teile.append({"id": f"{k}-{p:03}-{i:03}", "text": t, "signale": signale,
                              "marken": hinweise, "zusatz": sorted(set(signale) - set(inhalt))})
            if inhalt and not teile:
                raise ValueError(f"Inhaltsseite ohne Text, manuell prüfen {k} {p}")
            ausgabe.append({"programm": k, "seite": p, "art": "Inhalt" if inhalt else gruppen[0]["Feld"],
                            "gruppen": [x["ID"] for x in gruppen], "teile": teile})
    return ausgabe


def inventar(daten):
    stream = io.StringIO()
    w = csv.writer(stream, delimiter=";", lineterminator="\n")
    w.writerow(["Programm", "PDF_Seite", "Art", "Fundstellen", "Textteile", "Mit_Absicht",
                "Ohne_Feldsignal", "Mit_Zahl", "Weitere_Suchsignale"])
    for s in daten:
        teile = s["teile"]
        extra = sorted({f for t in teile for f in t["zusatz"]})
        w.writerow([s["programm"], s["seite"], s["art"], " ".join(s["gruppen"]), len(teile),
                    sum("Absicht" in t["marken"] for t in teile), sum(not t["signale"] for t in teile),
                    sum("Zahl" in t["marken"] for t in teile), " ".join(extra) or "–"])
    return stream.getvalue()


def lokal(ziel, daten, felder, befunde, vergleiche):
    # Ablage mit Originaltexten ausschließlich im ignorierten Ausgabeverzeichnis.
    if (WURZEL / "output") not in ziel.resolve().parents:
        raise ValueError("Lokalen Volltext nur unter output/ erzeugen")
    ziel.mkdir(parents=True, exist_ok=True)
    obj = {"quellen": QUELLEN, "felder": felder, "seiten": daten, "auftraege": AUFTRAEGE,
           "befunde": eindeutig(befunde, "ID"), "vergleiche": vergleiche,
           "faelle": lesen("prueffaelle.csv")}
    payload = json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c")
    html = (ORT / "lesesaal.html").read_text(encoding="utf-8").replace("/*DATEN*/", payload)
    (ziel / "index.html").write_text(html, encoding="utf-8")
    with (ziel / "seiten.jsonl").open("w", encoding="utf-8") as stream:
        for s in daten:
            stream.write(json.dumps(s, ensure_ascii=False) + "\n")


def themen(felder, befunde):
    repo = "https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/"
    zeilen = ["# Was die sieben Programme vom Modell verlangen", "",
              "Erste Lesart der Langfassungen. [Methode und Grenzen](README.md) · "
              "[15 engere Fragen mit 105 Textankern](vergleich.csv) · [Seiteninventar](seiten.csv)", "",
              "Die Links öffnen die jeweilige erste **PDF-Seite**. Zusammengehörige Seiten sind als Bereich angegeben. "
              "Die Reihenfolge folgt den Aufgaben. Vorrang A bezeichnet zentrale Abhängigkeiten oder mögliche Ausschlussgründe, "
              "B den weiteren Ausbau und C eine örtliche Prüfung. D steht für direkte Regeln, E für empirische Wirkungen, "
              "S für Szenarien und Q für qualitative Prüfung. Das Kürzel bezeichnet den Schwerpunkt eines Felds.", ""]
    zeilen.extend(["[34 konkrete Prüffälle](prueffaelle.csv) · [Datenbedarf und Modellgrenzen](anforderungen.csv)", ""])
    for f, x in felder.items():
        zeilen.append(f"- [{x['Thema']}](#{f.lower()})")
    for f, x in felder.items():
        nr = AUFTRAEGE[x["Auftrag"]]
        zeilen.extend(["", f'<a id="{f.lower()}"></a>', "", f"## {f} · {x['Thema']}", "",
                       f"[{x['Auftrag']} · #{nr}]({repo}{nr}) · Vorrang {x['Vorrang']} · {x['Stufe']}", "",
                       x["Begruendung"], "", "| Programm | Lesart und Fundstelle |", "|---|---|"])
        for k, q in QUELLEN.items():
            belege = []
            for b in befunde:
                if b["Programm"] == k and b["Feld"] == f:
                    s = b["Von"] if b["Von"] == b["Bis"] else f"{b['Von']}–{b['Bis']}"
                    belege.append(f"[S. {s}]({q['url']}#page={b['Von']}) · {b['Lesart']}")
            text = "<br>".join(belege) or "Offen. Kein eigener Beleg in dieser Zuordnung."
            zeilen.append(f"| {q['name']} | {text} |")
        for titel, spalte in [("Vorarbeit", "Bestand"), ("Benötigt", "Bedarf"),
                              ("Messgrößen", "Messung"), ("Gegenprobe", "Gegenprobe")]:
            zeilen.extend(["", f"**{titel}** · {x[spalte].rstrip('.')}."])
        verweise = " · ".join(f"[{felder[t]['Thema']}](#{t.lower()})" for t in x["Verbindung"].split())
        zeilen.extend(["", "Gemeinsam prüfen mit " + verweise])
    return "\n".join(zeilen) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archiv", type=Path)
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--inventar-schreiben", action="store_true")
    arg = parser.parse_args()
    felder, befunde, seiten, vergleiche = pruefen()
    if arg.inventar_schreiben and arg.archiv:
        (ORT / "themen.md").write_text(themen(felder, befunde), encoding="utf-8")
    if (ORT / "themen.md").read_text(encoding="utf-8") != themen(felder, befunde):
        raise ValueError("Themenübersicht veraltet")
    print(len(seiten), "Seiten,", len(felder), "Felder,", len(vergleiche), "Vergleichsbelege und 34 Prüffälle")
    print(Counter(x["Programm"] for x in befunde if x["Feld"] in felder))
    if arg.archiv:
        daten = auswerten(arg.archiv, felder, seiten, vergleiche + fallanker(befunde))
        print(Counter(s["art"] for s in daten), sum(len(s["teile"]) for s in daten), "Textteile")
        if arg.inventar_schreiben:
            (ORT / "seiten.csv").write_text(inventar(daten), encoding="utf-8")
        if arg.lokal:
            lokal(WURZEL / "output/forschung/programmauftrag-2025", daten, felder, befunde, vergleiche)
        if inventar(daten) != (ORT / "seiten.csv").read_text(encoding="utf-8"):
            raise ValueError("Abweichende Textextraktion. Poppler-Version und Differenzen prüfen.")
    elif arg.lokal or arg.inventar_schreiben:
        parser.error("--archiv ist erforderlich")
    inventarzeilen = lesen("seiten.csv")
    if len(inventarzeilen) != len(seiten):
        raise ValueError("Seitenzahl im Inventar")
    for x, (k, p) in zip(inventarzeilen, sorted(seiten, key=lambda a: (list(QUELLEN).index(a[0]), a[1]))):
        if (x["Programm"], int(x["PDF_Seite"])) != (k, p) or x["Fundstellen"].split() != [s["ID"] for s in seiten[k, p]]:
            raise ValueError(f"Inventar auf {k} {p} veraltet")
    print("Zuordnung vollständig. Auslegung und Wirkung fachlich offen.")


if __name__ == "__main__":
    main()
