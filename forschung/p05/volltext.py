"""Nachvollziehbarer Übergang von der Titelsichtung zum Volltext. Keine Freigabe."""

import argparse
import csv
import hashlib
import io
import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

if __package__:
    from .pruefen import FORM, collect, load, required
else:
    from pruefen import FORM, collect, load, required

REPORT = ["bericht", "treffer", "fassung", "url"]
VOTE = ["rolle", "votum", "grund", "beleg", "zeitpunkt"]
FULL = REPORT + ["studienfamilie", "ursache", "naechster_zugang"] + VOTE
EXCLUSIONS = {"zeit", "sprache", "publikationstyp", "population", "eingriff",
              "vergleich", "ziel", "design", "doppelbericht"}


def parse(path, fields, key):
    raw = path.read_bytes()
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    required(reader.fieldnames == fields, f"Spalten in {path.name} prüfen")
    rows = {}
    for row in reader:
        required(None not in row and None not in row.values(), "Spaltenzahl")
        ident = row[key]
        required(ident.strip() and ident not in rows, f"Doppelte oder fehlende ID {ident}")
        rows[ident] = row
    return rows, hashlib.sha256(raw).hexdigest()


def when(row):
    moment = datetime.fromisoformat(row["zeitpunkt"])
    required(moment.tzinfo is not None, "Zeitzone fehlt")
    return moment


def validate(row, role, full):
    required(row["rolle"] == role and all(row[k].strip() for k in VOTE), "Rolle oder Votum")
    when(row)
    if not full:
        required(row["votum"] in {"weiter", "ausschluss", "unklar"}, "Titelvotum")
        return
    vote = row["votum"]
    required(vote in {"einschluss", "ausschluss", "unklar", "fehlt"}, "Volltextvotum")
    if vote == "ausschluss":
        required(row["ursache"] in EXCLUSIONS, "Eine Hauptursache erforderlich")
    else:
        required(not row["ursache"], "Keine Ausschlussursache zulässig")
    if vote == "einschluss" or row["ursache"] == "doppelbericht":
        required(row["studienfamilie"].strip(), "Studienfamilie fehlt")
    required(bool(row["naechster_zugang"].strip()) == (vote == "fehlt"),
             "Für fehlende Volltexte nächsten Zugang angeben")


def resolve(files, expected, full=False):
    """Erststimmen nie überschreiben. D kann ausschließlich Streitfälle entscheiden."""
    key, fields = ("bericht", FULL) if full else ("id", FORM)
    locked = REPORT if full else FORM[:4]
    compare = ["votum"] + (["studienfamilie", "ursache"] if full else [])
    votes, hashes = {}, {}
    for role, path in zip("ABD", files):
        if path is None:
            continue
        rows, hashes[role] = parse(path, fields, key)
        if role != "D":
            required(rows.keys() == expected.keys(), f"{role} unvollständig")
        for ident, row in rows.items():
            required(ident in expected and [row[k] for k in locked] == expected[ident],
                     f"Geänderte Referenz {ident}")
            validate(row, role, full)
        votes[role] = rows
    a, b = votes["A"], votes["B"]
    disputes = {i for i in expected if a[i]["votum"] == "unklar" or
                any(a[i][k] != b[i][k] for k in compare)}
    d = votes.get("D", {})
    required(d.keys() <= disputes, "D darf nur Dissens bearbeiten")
    for ident, decision in d.items():
        required(when(decision) >= max(when(a[ident]), when(b[ident])), "D vor A oder B")
    outcome = {i: a[i] if i not in disputes else d.get(i) for i in expected}
    counts = Counter(row["votum"] if row else "dissens" for row in outcome.values())
    report = {"sha256": hashes, "gesamt": len(expected), "zaehlung": dict(counts),
              "an_D": sorted(disputes), "offen": sorted(i for i, row in outcome.items()
                  if not row or row["votum"] in {"unklar", "fehlt"})}
    if full:
        report["ausschluesse"] = {i: row["ursache"] for i, row in outcome.items()
                                  if row and row["votum"] == "ausschluss"}
        report["familien"] = sorted({row["studienfamilie"] for row in outcome.values()
                                     if row and row["votum"] == "einschluss"})
    return report, outcome


def references(path, selected):
    reports, digest = parse(path, REPORT, "bericht")
    linked = set()
    for ident, row in reports.items():
        ids = row["treffer"].split("|")
        required(all(row[k].strip() for k in REPORT) and set(ids) <= selected
                 and len(set(ids)) == len(ids), f"Bericht {ident} prüfen")
        linked.update(ids)
    required(linked == selected, "Treffer ohne Bericht")
    return {i: [row[k] for k in REPORT] for i, row in reports.items()}, digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("titel", nargs=2, type=Path, metavar="CSV")
    parser.add_argument("--titel-d", type=Path)
    parser.add_argument("--berichte", type=Path)
    parser.add_argument("--volltexte", nargs=2, type=Path)
    parser.add_argument("--volltext-d", type=Path)
    parser.add_argument("--bogen", action="store_true")
    args = parser.parse_args()
    records = collect(load("datenbanken") + load("websuche"))[0]
    expected = {i: [i, *r] for i, r in records.items()}
    result, choices = resolve([*args.titel, args.titel_d], expected)
    selected = {i for i, r in choices.items() if r and r["votum"] == "weiter"}
    output = {"titel": result, "freigabe": False}
    required(not args.volltext_d or args.volltexte, "Volltextvoten fehlen")
    required(not args.volltexte or args.berichte, "Berichtsliste fehlt")
    if args.berichte:
        reports, output["berichte_sha256"] = references(args.berichte, selected)
        if args.volltexte:
            output["volltext"], _ = resolve([*args.volltexte, args.volltext_d], reports, True)
    if args.bogen:
        required(not args.volltexte, "Nur leere Bögen erzeugen")
        writer = csv.writer(sys.stdout, lineterminator="\n")
        if args.berichte:
            writer.writerow(FULL)
            for row in reports.values():
                writer.writerow(row + [""] * (len(FULL) - len(REPORT)))
        else:
            writer.writerow(REPORT)
            for n, ident in enumerate(sorted(selected), 1):
                writer.writerow([f"B{n:04}", ident, "", records[ident][1]])
    else:
        print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
