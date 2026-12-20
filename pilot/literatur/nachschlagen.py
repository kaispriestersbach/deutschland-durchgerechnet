"""Nach dem Serienabruf Titel ausschließlich für unbeschriftete Fundstellen nachschlagen."""
import json
import sys
from pathlib import Path
from urllib.parse import quote

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pilot.literatur.abruf import CR, OA, PREFIX, get
from pilot.literatur.abgleich import inventory, normalize, snapshot


def lookup(folder):
    works, _ = inventory(snapshot(folder))
    for key, records in sorted(works.items()):
        if any(row[4] for row in records):
            continue
        log = []
        record = {"abrufe": log}
        if key.startswith("W"):
            data = get(OA + "/" + key, log)
            if data:
                record.update(id=data["id"].removeprefix(PREFIX), doi=normalize(data["doi"]),
                              titel=data["title"])
        else:
            data = get(CR + quote(key, safe="/:"), log)
            if data:
                msg = data["message"]
                record.update(doi=normalize(msg["DOI"]), titel=next(iter(msg.get("title", [])), None))
        yield key, record


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    with Path(sys.argv[2]).open("x", encoding="utf-8") as out:
        json.dump(dict(lookup(folder)), out, ensure_ascii=False, indent=1)
        out.write("\n")
