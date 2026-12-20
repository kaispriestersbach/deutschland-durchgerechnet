"""Offline-Auswahlfluss, leere Sichtungsbögen und Vergleich unabhängiger Voten."""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
CONTROL = {"Q25", "Q26", "Q27", "Q35", "Q36", "Q37", "Q38", "Q39"}
FIELDS = ("titel autoren jahr zugang fundstelle eingriff vergleich population zeitraum design "
          "ziel schaetzer unsicherheit fallzahl gegenprobe risiken ueberschneidung "
          "finanzierung uebertragung").split()
FORM = ["id", "titel", "url", "doi", "votum", "grund", "beleg", "rolle", "zeitpunkt"]


def load(name):
    return json.loads((HERE / (name + ".json")).read_text(encoding="utf-8"))


def required(ok, msg):
    if not ok:
        raise ValueError(msg)


def canonical(url):
    obj = urlsplit(url)
    required(obj.scheme == "https" and obj.hostname, url)
    found = re.fullmatch(r"/Record/(?:.*/)?(\d+)", obj.path)
    if found and obj.hostname == "www.econbiz.de":
        return "https://api.econbiz.de/v1/record/" + found[1]
    return obj._replace(fragment="").geturl()


def collect(runs):
    seen = {}
    records = {}
    duplicate = {}
    titles = defaultdict(set)
    for run in runs:
        key = run["id"]
        required(run["q"].strip() and run["datum"] == "2026-12-20" and
                 run["anzahl"] == len(run["treffer"]), key)
        for n, row in enumerate(run["treffer"], 1):
            ident = f"{key}-{n:03}"
            title, url = row[:2]
            doi = row[3].strip().lower() if len(row) == 4 else ""
            required(title.strip() and ident not in records and ident not in duplicate, ident)
            keys = [canonical(url)] + ([doi] if doi else [])
            matches = {seen[k] for k in keys if k in seen}
            required(len(matches) <= 1, f"Verknüpfung manuell prüfen {ident}")
            first = next(iter(matches), ident)
            seen.update(dict.fromkeys(keys, first))
            if first != ident:
                duplicate[ident] = first
            else:
                records[ident] = [title, url, doi]
                titles[re.sub(r"\W+", "", title.casefold())].add(ident)
    return records, duplicate, [sorted(ids) for ids in titles.values() if len(ids) > 1]


def verify(records, cards, links):
    required(len(cards) == len(links) and {c["id"] for c in cards} == links.keys()
             and CONTROL <= links.keys(), "Studienkarten unvollständig")
    selected = set()
    for c in cards:
        key = c["id"]
        required(all(isinstance(c[f], str) and c[f].strip() for f in FIELDS), key)
        required(c["parameter"] is None, f"{key} ohne Freigabe")
        required(c["links"] and all(canonical(url) for url in c["links"]), key)
        entry = links[key]
        source = entry["treffer"]
        required(source in records and source not in selected and entry["fassung"].strip(), key)
        required(entry["suchmerkmal"].casefold() in records[source][0].casefold()
                 and entry["suchmerkmal"].strip(), f"Treffer prüfen {key}")
        selected.add(source)


def sheet(records):
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(FORM)
    for key, row in records.items():
        out.writerow([key, *row, "", "", "", "", ""])


def read_votes(path, role, records):
    from datetime import datetime
    votes = {}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = row["id"]
            required(key in records and key not in votes and row["rolle"] == role, key)
            required([row[k] for k in FORM[1:4]] == records[key], key)
            required(row["votum"] in {"weiter", "ausschluss", "unklar"} and
                     row["grund"].strip() and row["beleg"].strip(), key)
            required(datetime.fromisoformat(row["zeitpunkt"]).tzinfo is not None, key)
            votes[key] = row["votum"]
    required(votes.keys() == records.keys(), "Sichtung unvollständig")
    return votes


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--bogen", action="store_true")
    mode.add_argument("--vergleich", type=Path, nargs=2, metavar=("A", "B"))
    mode.add_argument("--dubletten", action="store_true")
    args = parser.parse_args()
    runs = load("datenbanken") + load("websuche")
    required([r["id"] for r in runs] == ["EL", "EK", "PL", "PK"] +
             [f"W{n:02}" for n in range(1, 11)], "Abfragen unvollständig")
    records, duplicate, similar = collect(runs)
    cards = load("lohn") + load("betreuung") + load("weitere")
    verify(records, cards, load("zuordnung"))
    if args.bogen:
        sheet(records)
    elif args.vergleich:
        a, b = [read_votes(p, role, records) for p, role in zip(args.vergleich, "AB")]
        for key in records:
            if a[key] != b[key] or a[key] == "unklar":
                print(key, a[key], b[key])
        print("Begründungen, Unabhängigkeit und Dissens durch D prüfen. Keine Freigabe.")
    elif args.dubletten:
        print(json.dumps({"zusammen": duplicate, "titelpruefung": similar}, indent=2))
    else:
        print(f"P05 · {len(records)+len(duplicate)} Treffer, {len(duplicate)} Dubletten, "
              f"{len(records)} Datensätze für A und B, {len(similar)} ähnliche Titelgruppen.")
        print(f"{len(CONTROL)} Kontrollen, {len(cards)} vorläufige Karten, "
              f"{dict(Counter(c['zugang'] for c in cards))}. Beide Sichtungen offen.")


if __name__ == "__main__":
    main()
