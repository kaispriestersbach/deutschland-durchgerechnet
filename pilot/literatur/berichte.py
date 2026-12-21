"""Dritter, getrennter P05-Bogen aus den öffentlich zugänglichen Berichten."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pilot.literatur import abgleich as z

PDF = {
    "Q38": ("https://www.dji.de/fileadmin/user_upload/dasdji/publikationen/Broschueren_2026/DJI_Preprint_1-2026_Qualitaetskrise.pdf",
            "cacdfb1e289a8a3ce8732ae450ad8925a130162cf16056d94cb596f5352b6172"),
    "N06": ("https://www.dji.de/fileadmin/user_upload/KiBS/Publikationen2025/kindertagesbetreuung-kompakt-2025.pdf",
            "2522ee953e2ef4fa3b92b6994d4a24fb5e59f0938ddd197b042e098d49b6c012"),
    "Methoden": ("https://www.dji.de/fileadmin/user_upload/KiBS/Publikationen2025/Kinderbetreuungsreport_2025_Studie8_Methoden.pdf",
                 "89385ddcddfd9db8fb12b5fd818b6ae1a23d7ac62d84346033f6a5e712283a89"),
}


def pages(folder, name):
    data = (folder / (name + ".pdf")).read_bytes()
    z.required(hashlib.sha256(data).hexdigest() == PDF[name][1], "Fassung prüfen " + name)
    text = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", "-", "-"],
                          input=data, check=True, stdout=subprocess.PIPE).stdout
    return dict(enumerate(text.decode().split("\f"), 1))


def bibliography(book):
    for page, size in enumerate((23, 25, 22, 16), 38):
        entries = re.split(r"\n(?=\S)", book[page].strip())[1:]
        z.required(len(entries) == size, f"Umbruch auf PDF-Seite {page}")
        author = None
        for n, entry in enumerate(entries, 1):
            entry = entry.replace("\ufffd", "-")
            ref = re.sub(r"\s+", " ", entry)
            match = re.search(r"\((\d{4}[abcs]?)\)\.", ref)
            z.required(match, f"Jahr fehlt auf Seite {page} Nr. {n}")
            if ref.startswith("—"):
                z.required(author, "Verweis auf vorherigen Namen prüfen")
                ref = author + ref[1:]
            else:
                author = ref[:match.start()].strip()
            doi = re.search(r"10\.\d{4,9}/[a-zA-Z0-9_./()\-:;]+", re.sub(r"\s+", "", entry))
            key = doi[0].split(".URL:")[0].rstrip(".").lower() if doi else ""
            label = re.split(r"(?:\. In:|\. DOI:|\. URL:|\. ISBN:)", ref)[0]
            z.required(label and not label.startswith(("=", "-", "+", "@")), "Titel prüfen")
            yield f"R-Q38-{page}-{n:02}", [label, PDF["Q38"][0] + f"#page={page}", key]


def footnotes(book, correction):
    for page, note, keyword, label, doi in [
        (10, "06", "Olszenka", "Olszenka (2025), demografische Analysen Ostdeutschland, KomDat 1+2, S. 32–36", ""),
        (10, "07", "Schößler", "Olszenka et al. (2024), Geburten und Kitas, KomDat 3, S. 17–24", ""),
        (46, "11", "Bildung in Deutschland 2016", "Bildung in Deutschland 2016, S. 60", ""),
        (52, "12a", "10.36189/DJI202518", "Wieschke et al., KiBS 2024, Methodenbericht, Anhang S. 33", "10.36189/dji202518"),
        (52, "12b", "Codierungsfehlers", "BMFSFJ (2024), Kindertagesbetreuung Kompakt, Ausgabe 09", ""),
        (56, "14", "Arbeitsgruppe Frühe Bildung", "Arbeitsgruppe Frühe Bildung, Kompendium, S. 25", ""),
    ]:
        z.required(keyword in book[page] and "Erratum" in correction[33]
                   and "Ausgabe 09" in correction[33], "Beleg prüfen " + note)
        yield "R-N06-" + note, [label, PDF["N06"][0] + f"#page={page}", doi]


def inventory(folder):
    records = dict(bibliography(pages(folder, "Q38")))
    records.update(footnotes(pages(folder, "N06"), pages(folder, "Methoden")))
    old = z.collect(z.load("datenbanken") + z.load("websuche"))[0]
    extra = z.current()[1]
    matches = {}
    for code, (_, _, doi) in records.items():
        others = [k for k, row in {**old, **extra, **records}.items()
                  if k != code and doi and z.normalize(row[2]) == doi]
        if others:
            matches[code] = others
    return records, {"quellen": PDF, "gleicher_doi": matches, "fundstellen": records,
                     "titelvergleich_offen": [["R-Q38-38-02", "R-N06-14"]],
                     "korrigiert": {"R-N06-12b": "R-N06-12a, Anhang S. 33, A1 und A2"},
                     "freigabe": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    parser.add_argument("--bogen", action="store_true")
    for option in ("titel", "volltexte"):
        parser.add_argument("--" + option, nargs=2, type=Path)
    for option in ("titel-d", "berichte", "volltext-d"):
        parser.add_argument("--" + option, type=Path)
    args = parser.parse_args()
    records, report = inventory(args.ordner)
    if any(v for k, v in vars(args).items() if k not in ("ordner", "bogen")):
        z.review(args, records)
    elif args.bogen:
        z.sheet(records)
    else:
        print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
