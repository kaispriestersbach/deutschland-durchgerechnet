"""P05-Ergänzung getrennt prüfen. Kein Netz, keine fachlichen Entscheidungen."""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[1]))
from pilot.literatur.abruf import start, PREFIX
from forschung.p05.pruefen import collect, load, required, sheet
from forschung.p05.volltext import FULL, REPORT, references, resolve


def normalize(value):
    if not value:
        return ""
    doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value.strip().lower())
    required(re.fullmatch(r"10\.\d{4,9}/\S+", doi), "DOI prüfen: " + value)
    return doi


def snapshot(folder=HERE / "metadaten"):
    seeds = dict(start())
    required({p.stem for p in folder.glob("*.json")} == seeds.keys(), "Kartenbestand")
    source = {}
    for card, doi in seeds.items():
        data = json.loads((folder / (card + ".json")).read_text(encoding="utf-8"))
        required(data["doi"] == doi and bool(data["abrufe"]) == bool(doi), card)
        for url, status, digest in data["abrufe"]:
            required(url.startswith(("https://api.crossref.org/", "https://api.openalex.org/"))
                     and re.fullmatch(r"\d{3}", status) and re.fullmatch(r"[a-f0-9]{64}", digest), card)
        source[card] = data
    return source


def inventory(source):
    works = defaultdict(list)
    coverage = {}
    identifiers = {}
    for card, data in source.items():
        cr = data.get("crossref", {})
        refs = cr.get("verweise", [])
        stats = {"doi": data["doi"], "crossref": cr.get("anzahl"), "sichtbar": len(refs),
                 "ohne_doi": refs.count(None), "openalex": data.get("id"),
                 "referenzen": len(data.get("referenzen", [])) if "id" in data else None,
                 "zitiert_von": data.get("zitiert_von")}
        coverage[card] = stats
        for n, value in enumerate(refs, 1):
            if value:
                works[normalize(value)].append([card, "crossref", n, None, None, None])
        if "id" not in data:
            continue
        for direction in ("cites", "cited_by"):
            block = data[direction]
            rows = block["treffer"]
            seen = set()
            for n, (work, value, title, year) in enumerate(rows, 1):
                required(re.fullmatch(r"W\d+", work) and work not in seen, card + " " + work)
                seen.add(work)
                key = normalize(value) or work
                required(identifiers.setdefault(work, key) == key, "DOI-Konflikt " + work)
                works[key].append([card, direction, n, work, title, year])
            count = block["anzahl"]
            required(count is None and not rows or count is not None and len(rows) <= count, card)
            stats[direction] = [len(rows), count]
            if direction == "cited_by":
                refs_oa = set(data["referenzen"])
                stats["nur_id"] = sorted(refs_oa - seen)
                stats["nur_liste"] = sorted(seen - refs_oa)
                for work in stats["nur_id"]:
                    required(re.fullmatch(r"W\d+", work), work)
                    works[work].append([card, "referenzen", data["referenzen"].index(work) + 1,
                                        work, None, None])
    # Eine in der Rückwärtsliste fehlende ID kann anderswo mitsamt DOI vorliegen.
    for work, key in identifiers.items():
        if work != key and work in works:
            works[key].extend(works.pop(work))
    return dict(works), coverage


def compare(source, supplement):
    runs = load("datenbanken") + load("websuche")
    old, duplicates, _ = collect(runs)
    known = {}
    for run in runs:
        for i, row in enumerate(run["treffer"], 1):
            code = f"{run['id']}-{i:03}"
            if len(row) == 4 and row[3]:
                known[normalize(row[3])] = duplicates.get(code, code)
    seeds = {normalize(v["doi"]): c for c, v in source.items() if v["doi"]}
    works, coverage = inventory(source)
    missing = {key for key, rows in works.items() if not any(r[4] for r in rows)}
    required(missing == supplement.keys(), "Nachschläge unvollständig")
    titles = {}
    for key, item in supplement.items():
        if key.startswith("W"):
            required(item.get("id", key) == key, key)
        else:
            required(item.get("doi", key) == key, key)
        if item.get("doi") and key.startswith("W"):
            key = normalize(item["doi"])
            works.setdefault(key, []).extend(works.pop(item["id"]))
        if item.get("titel"):
            titles[key] = item["titel"]
    entries, extra = {}, {}
    for key in sorted(works):
        doi = "" if key.startswith("W") else key
        url = "https://doi.org/" + quote(doi, safe="/:") if doi else PREFIX + key
        title = next((r[4] for r in works[key] if r[4]), titles.get(key))
        code = known.get(key)
        if not code:
            code = f"Z-{len(extra)+1:04}"
            label = title or "Titel über Fundstelle nachschlagen"
            if label.lstrip().startswith(("=", "+", "-", "@")):
                label = "'" + label
            extra[code] = [label, url, doi]
        entries[key] = {"id": code, "karte": seeds.get(key), "titel": title,
                        "herkunft": works[key]}
    labels = defaultdict(list)
    for code, (title, _, _) in {**old, **extra}.items():
        if title != "Titel über Fundstelle nachschlagen":
            labels[re.sub(r"\W+", "", title.casefold())].append(code)
    pairs = [ids for ids in labels.values()
             if any(i in old for i in ids) and any(i in extra for i in ids)]
    return {"freigabe": False, "ursprung": len(old), "zusaetzlich": len(extra),
            "titel_in_beiden": pairs, "abdeckung": coverage, "fundstellen": entries}, extra


def current():
    return compare(snapshot(), json.loads((HERE / "titel.json").read_text(encoding="utf-8")))


def review(args, extra):
    required(args.titel and (not args.volltexte or args.berichte)
             and (not args.volltext_d or args.volltexte), "Eingaben unvollständig")
    expected = {i: [i, *r] for i, r in extra.items()}
    result, choices = resolve([*args.titel, args.titel_d], expected)
    selected = {i for i, r in choices.items() if r and r["votum"] == "weiter"}
    output = {"titel": result, "freigabe": False}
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
                writer.writerow([f"ZB{n:04}", ident, "", extra[ident][1]])
    else:
        print(json.dumps(output, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bogen", action="store_true")
    parser.add_argument("--titel", nargs=2, type=Path)
    parser.add_argument("--titel-d", type=Path)
    parser.add_argument("--berichte", type=Path)
    parser.add_argument("--volltexte", nargs=2, type=Path)
    parser.add_argument("--volltext-d", type=Path)
    args = parser.parse_args()
    result, extra = current()
    if any(v for k, v in vars(args).items() if k != "bogen"):
        review(args, extra)
    elif args.bogen:
        sheet(extra)
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
