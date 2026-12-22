"""P05. Nachsuche ohne DOI und zusätzliche Websuchen separat abrechnen."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import re
from urllib.parse import urldefrag

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pilot.literatur import abgleich as z


def crossref(folder):
    records, sources = {}, {}
    for card, data in z.snapshot().items():
        keys = data.get("crossref", {}).get("verweise", [])
        if None not in keys:
            continue
        url, status, sha = data["abrufe"][0]
        raw = (folder / (card + ".json")).read_bytes()
        z.required(status == "200" and hashlib.sha256(raw).hexdigest() == sha, "Register " + card)
        msg = json.loads(raw)["message"]
        refs = msg["reference"]
        z.required(msg["DOI"].lower() == data["doi"].lower()
                   and [x.get("DOI") for x in refs] == keys, "Reihenfolge " + card)
        for pos, ref in enumerate(refs, 1):
            if ref.get("DOI"):
                continue
            fields = ("author", "year", "article-title", "series-title", "journal-title",
                      "volume-title", "volume", "issue", "first-page")
            desc = ref.get("unstructured") or " · ".join(ref[k] for k in fields if ref.get(k))
            label = " ".join(desc.split())
            z.required(label and not label.startswith(("=", "+", "-", "@")), "Bezeichnung " + card)
            code = f"C-{card}-{pos:03}"
            records[code] = [label, "https://doi.org/" + data["doi"], ""]
            sources[code] = [url, pos, ref.get("key"), sha]
    z.required(len(records) == 134, "Crossref-Bestand")
    return records, sources


def web():
    runs = json.loads((z.HERE / "repositorien.json").read_text(encoding="utf-8"))
    old = z.collect(z.load("datenbanken") + z.load("websuche"))[0]
    seen = {urldefrag(r[1]).url: k for k, r in old.items()}
    new, sources = {}, {}
    for run in runs:
        for i, (title, url) in enumerate(run["treffer"], 1):
            code = f"{run['id']}-{i:03}"
            key = urldefrag(url).url
            z.required(code not in sources and key.startswith("https://")
                       and "?" not in key and title and not re.match(r"[=+@-]", title), code)
            first = seen.setdefault(key, code)
            sources[code] = first
            if first == code:
                new[code] = [title, url, ""]
    z.required(len(sources) == 96, "Webbestand")
    return new, sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--crossref", type=Path, help="Ohne Ordner den Weblauf ausgeben")
    parser.add_argument("--bogen", action="store_true")
    for option in ("titel", "volltexte"):
        parser.add_argument("--" + option, nargs=2, type=Path)
    for option in ("titel-d", "berichte", "volltext-d"):
        parser.add_argument("--" + option, type=Path)
    args = parser.parse_args()
    records, sources = crossref(args.crossref) if args.crossref else web()
    if any(v for k, v in vars(args).items() if k not in ("crossref", "bogen")):
        z.review(args, records)
    elif args.bogen:
        z.sheet(records)
    else:
        print(json.dumps({"herkunft": sources, "fundstellen": records, "freigabe": False},
                         ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
