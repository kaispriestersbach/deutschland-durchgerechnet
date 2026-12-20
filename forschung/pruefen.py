"""Prüft die internen Verweise und Sperren des Forschungsentwurfs mit Python 3.9+."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent / "konzept"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    registry = json.loads((HERE / "register.json").read_text())
    sources = json.loads((DOCS / "quellen.json").read_text())
    urls = {f"Q{i:02}": row["url"] for i, row in enumerate(sources, 1)}
    check(len(set(urls.values())) == len(urls), "Doppelte Quelle")
    used = set()
    for doc in DOCS.glob("*.md"):
        text = doc.read_text()
        refs = dict(re.findall(r"^\[(Q\d+)\]: (\S+)", text, re.M))
        ids = set(re.findall(r"\[(Q\d+)\](?!:)", text))
        check(ids == refs.keys(), f"Verweis fehlt in {doc}")
        check(all(urls.get(key) == url for key, url in refs.items()), f"Quellenabweichung in {doc}")
        used.update(ids)
    check(used == urls.keys(), f"Nicht zitierte Quellen {urls.keys() - used}")

    ids = {x["id"] for x in registry["indikatoren"]}
    check(len(ids) == len(registry["indikatoren"]), "Doppelte Kennung")
    for item in registry["indikatoren"]:
        check(item["quellen"] and set(item["quellen"]) <= used, item["id"])
    for model in registry["modelle"]:
        check(model["quelle"] in used, model["name"])
    for edge in registry["pfade"]:
        check(edge["von"] in ids | {"Lohnregel", "Kitaangebot", "Stundenlohn"}, edge)
        check(edge["nach"] in ids and edge["gegenprobe"], edge)
        check(edge["suchhinweise"] and set(edge["suchhinweise"]) <= used, edge)
        if edge["freigabe"] == "offen":
            check(edge["parameter"] is None, "Offener Pfad darf keinen Parameter enthalten")
        else:
            check(edge.get("pruefnachweis") and edge.get("geltungsbereich"), edge)

    phase = (DOCS / "Phase-0.md").read_text()
    tasks = re.findall(r"^# (P\d+) · ", phase, re.M)
    check(tasks == [f"P{i:02}" for i in range(1, 13)], "Phase-0-Aufträge unvollständig")
    plan = (DOCS / "Entwicklungsplan.md").read_text()
    rows = re.findall(r"^\| (P\d+) · [^|]+\| (\d+) (Tage|extern) \|", plan, re.M)
    check([k for k, _, _ in rows] == tasks, "Abweichung Planungstabelle")
    check(sum(int(n) for _, n, typ in rows if typ == "Tage") == 65, "Interner Aufwand")
    check(sum(int(n) for _, n, typ in rows if typ == "extern") == 5, "Externer Aufwand")
    print(f"{len(tasks)} Aufträge, {len(used)} Quellen und {len(ids)} Indikatoren geprüft.")


if __name__ == "__main__":
    main()
