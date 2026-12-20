"""Neuer Abruf zweier Literaturdatenbanken. JSON nach stdout, nie ungefragt überschreiben."""
import json
import subprocess
import time
from datetime import datetime, timezone
from urllib.parse import urlencode

ECON = "https://api.econbiz.de/v1/search"
NCBI = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
QUERIES = {
    "EL": '("minimum wage" OR Mindestlohn) AND (Germany OR Deutschland) AND ("working hours" OR "monthly earnings" OR "work pressure" OR satisfaction OR "well-being" OR Arbeitsdruck OR Arbeitszeit OR Monatsverdienst)',
    "EK": '(childcare OR "child care" OR Kindertagesbetreuung OR Kita) AND (Germany OR Deutschland) AND ("opening hours" OR "full-day" OR eligibility OR closures OR Öffnungszeiten OR Schließungen OR Betreuungsbedarf OR "cut-off")',
    "PL": '("minimum wage"[tiab] OR Mindestlohn[tiab]) AND (German*[tiab] OR Deutschland[tiab])',
    "PK": '(childcare[tiab] OR "child care"[tiab] OR daycare[tiab] OR kindergarten[tiab] OR Kita[tiab]) AND (German*[tiab] OR Deutschland[tiab]) AND ("opening hours"[tiab] OR "full day"[tiab] OR eligib*[tiab] OR closure*[tiab] OR "cut-off"[tiab] OR "parental well-being"[tiab])',
}


def get(url, **params):
    time.sleep(0.5)
    result = subprocess.run(["curl", "-fsSL", "--retry", "2", "--max-time", "50",
                             url + "?" + urlencode(params)], check=True, stdout=subprocess.PIPE)
    return json.loads(result.stdout)


def econ(query):
    rows = []
    offset = 0
    while True:
        page = get(ECON, q=query, size=1000, **{"from": offset})["hits"]
        for hit in page["hits"]:
            doi = next((u[16:] for u in hit.get("identifier_url", [])
                        if u.startswith("https://doi.org/")), "")
            rows.append([hit["title"], "https://api.econbiz.de/v1/record/" + hit["id"],
                         ", ".join(hit.get("date", [])), doi])
        offset += len(page["hits"])
        if offset >= page["total"]:
            return {"anzahl": page["total"], "treffer": rows}
        if not page["hits"] or offset >= 10000:
            raise ValueError("Abruf unvollständig")


def pubmed(query):
    result = get(NCBI + "esearch.fcgi", db="pubmed", term=query, retmax=9999,
                 retmode="json")["esearchresult"]
    rows = []
    ids = result["idlist"]
    for i in range(0, len(ids), 100):
        batch = ids[i:i+100]
        page = get(NCBI + "esummary.fcgi", db="pubmed", id=",".join(batch),
                   retmode="json")["result"]
        for uid in batch:
            hit = page[uid]
            doi = next((a["value"] for a in hit["articleids"] if a["idtype"] == "doi"), "")
            rows.append([hit["title"], f"https://pubmed.ncbi.nlm.nih.gov/{uid}/",
                         hit["pubdate"], doi])
    return {"anzahl": int(result["count"]), "treffer": rows,
            "uebersetzung": result["querytranslation"], "warnungen": result.get("warninglist", {})}


def main():
    run = []
    today = datetime.now(timezone.utc).date()
    for key, query in QUERIES.items():
        if key.startswith("P"):
            query += f' AND (english[lang] OR german[lang]) AND 2000/01/01:{today:%Y/%m/%d}[dp]'
            result = pubmed(query)
        else:
            result = econ(query)
        urls = {row[1] for row in result["treffer"]}
        if len(urls) != len(result["treffer"]) or len(urls) != result["anzahl"]:
            raise ValueError(f"{key} · Treffer fehlen oder doppelt, {len(urls)} eindeutige von {result['anzahl']}")
        run.append({"id": key, "datum": today.isoformat(), "frage": key[1], "q": query, **result})
    print(json.dumps(run, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
