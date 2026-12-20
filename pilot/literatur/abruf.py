"""Optionale neue Abfrage. Nur öffentliche Metadaten. Ziel außerhalb des Repos."""
import argparse
import hashlib
import json
import re
import subprocess
import time
from pathlib import Path
from urllib.parse import quote

P05 = Path(__file__).resolve().parents[2] / "forschung" / "p05"
OA = "https://api.openalex.org/works"
CR = "https://api.crossref.org/works/"
PREFIX = "https://openalex.org/"


def start():
    for source in ("lohn", "betreuung", "weitere"):
        for card in json.loads((P05 / (source + ".json")).read_text(encoding="utf-8")):
            links = [u[16:] for u in card["links"] if u.startswith("https://doi.org/")]
            if len(links) > 1:
                raise ValueError(card["id"])
            yield card["id"], next(iter(links), None)


def get(url, log):
    time.sleep(1)
    response = subprocess.run(["curl", "-sS", "--max-time", "35", "-w", "%{http_code}", url],
                              stdout=subprocess.PIPE)
    payload, code = response.stdout[:-3], response.stdout[-3:].decode()
    log.append([url, code, hashlib.sha256(payload).hexdigest()])
    print(code, url, flush=True)
    if response.returncode or code != "200":
        return None
    return json.loads(payload)


def neighbors(work, direction, log):
    rows = []
    count = None
    page = 1
    while True:
        url = (f"{OA}?filter={direction}:{work}&per_page=100"
               "&select=id,doi,title,publication_year" + (f"&page={page}" if page > 1 else ""))
        data = get(url, log)
        if data is None:
            break
        if count is None:
            count = data["meta"]["count"]
        if data["meta"]["count"] != count:
            raise ValueError("Anzahl hat sich während des Abrufs geändert")
        for r in data["results"]:
            rows.append([r["id"].removeprefix(PREFIX), r["doi"], r["title"], r["publication_year"]])
        if len(rows) >= count or not data["results"]:
            break
        page += 1
    return {"anzahl": count, "treffer": rows}


def fetch(doi):
    log = []
    result = {"doi": doi, "abrufe": log}
    if not doi:
        return result
    key = quote(doi, safe="/:")
    cr = get(CR + key, log)
    if cr:
        msg = cr["message"]
        if msg["DOI"].lower() != doi.lower():
            raise ValueError(doi)
        result["crossref"] = {"anzahl": msg.get("reference-count"),
                               "verweise": [r.get("DOI") for r in msg.get("reference", [])]}
    oa = get(OA + "/https://doi.org/" + key, log)
    if oa:
        work = oa["id"].removeprefix(PREFIX)
        if oa["doi"].lower() != "https://doi.org/" + doi.lower() or not re.fullmatch(r"W\d+", work):
            raise ValueError(doi)
        result.update(id=work, zitiert_von=oa["cited_by_count"],
                      referenzen=[v.removeprefix(PREFIX) for v in oa["referenced_works"]])
        for direction in ("cites", "cited_by"):
            result[direction] = neighbors(work, direction, log)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ziel", type=Path)
    folder = parser.parse_args().ziel
    folder.mkdir()
    for name, doi in start():
        with (folder / (name + ".json")).open("x", encoding="utf-8") as out:
            json.dump(fetch(doi), out, ensure_ascii=False, indent=1)
            out.write("\n")
