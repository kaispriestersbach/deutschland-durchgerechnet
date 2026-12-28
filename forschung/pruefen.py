"""Prüft die internen Verweise und Sperren des Forschungsentwurfs mit Python 3.9+."""
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent / "konzept"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def check_models(registry):
    models = json.loads((HERE / "p02" / "modelle.json").read_text(encoding="utf-8"))
    names = {m["name"] for m in registry["modelle"]}
    check({m["name"] for m in models} == names and len(names) == len(models)
          == len(registry["modelle"]), "P02 · Kandidaten mit dem Register abgleichen")
    fields = ("anbieter version lizenz zugang daten rechtsstand aufloesung annahmen "
              "pruefung aufwand anschluss grenze").split()
    for model in models:
        for field in fields:
            value = model.get(field)
            check(isinstance(value, str) and value.strip(), f"{model['name']} ohne {field}")
        links = model["quellen"]
        check(isinstance(links, list) and links and
              all(urlparse(url).scheme == "https" and urlparse(url).hostname for url in links),
              f"{model['name']} ohne Quellenlink")
    print(f"P02 · {len(models)} Modellsteckbriefe strukturell geprüft. GETTSIM separat ausführen.")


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
    print(f"{len(tasks)} Aufträge, {len(used)} Konzeptquellen und {len(ids)} Indikatoren geprüft.",
          flush=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "bevoelkerung" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "bevoelkerung" / "steuer" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "bevoelkerung" / "jahr2025" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "bevoelkerung" / "paare" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "bevoelkerung" / "bilanz" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r0" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r0" / "zweit" / "abgleich.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r0" / "konsens" / "register.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r0" / "p1" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r1" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r2" / "kalibrierung" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r2" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r2" / "haushalte" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r2" / "ausbau" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r2" / "abgleich" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r2" / "familien" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "programmauftrag" / "r2" / "leistungen" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, HERE / "machbarkeit" / "pruefen.py"], check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.steuer.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.migration.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.lebenskonten"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.stuetzprobe"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.laufzeiten"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.gegenfinanzierung"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.finanzstabilitaet"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.restfinanzierung"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter.restvergleich"],
                   cwd=HERE.parent, check=True)
    for modul in ("ausgabenpfad", "lebensbudget", "ausgabenband", "budgetvergleich",
                  "investitionspfad", "investvergleich"):
        subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.alter."+modul],
                       cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.steuer.bezug.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.steuer.spitze.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.steuer.ueberleitung.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.steuer.lesarten.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.steuer.bandbreiten.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.steuer.versicherung.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.gesamt.lauf6.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, "-B", "-m", "forschung.simulation.gesamt.lauf7.pruefen"],
                   cwd=HERE.parent, check=True)
    subprocess.run([sys.executable, HERE / "p01" / "pruefung.py"], check=True)
    check_models(registry)
    sys.stdout.flush()
    for paket in ("p03", "p04", "p05", "p06", "p07", "p08", "p09", "p10", "p11", "p12"):
        subprocess.run([sys.executable, HERE / paket / "pruefen.py"], check=True)


if __name__ == "__main__":
    main()
