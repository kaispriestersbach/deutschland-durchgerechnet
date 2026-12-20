"""Stand vom 20.12.2026 · Startseite und portables Offline-Paket."""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

HIER = Path(__file__).resolve().parent
REPO = "https://github.com/kaispriestersbach/deutschland-durchgerechnet"
PHASEN = ["Grundlagen", "Vorbereitung", "Haushalte", "Vergleich", "Nutzertests",
          "Wohngeld", "Rücktests", "Langfristige Szenarien", "Unabhängige Prüfung"]
KARTEN = [
    ("zeit/zeit.html", "Sorgearbeit", "Wer gewinnt eine Stunde?",
     "Mutter, Großmutter oder Kita übernehmen die Betreuung. Verfolge beide Tagespläne von 4 bis 4 Uhr."),
    ("vergabe/vergabe.html", "Knappe Plätze", "Welche Familien warten?",
     "Vergleiche Warteschlange und Los. Begrenze die Zahl der möglichen Dienstwechsel."),
    ("c3/vergleich.html", "Lohn und Kita", "Mehr Lohn, weniger Stunden?",
     "Ändere die Arbeitszeit und schließe die Kita am Mittwoch. Wohin verschiebt sich die Lücke?"),
    ("programmvergleich/programme.html", "Bundestagswahl 2025", "Was steht im Programm?",
     "Prüfe sieben Programme an drei Fragen und öffne die Fundstellen in den Originaltexten."),
    ("wohnvergleich/vergleich.html", "Wohngeld 2023", "Wie weit lag die Rechnung daneben?",
     "Wechsle den Datenstand und vergleiche die einfache Fortschreibung mit den Zahlen der 16 Länder."),
]


def aufgaben():
    return json.loads((HIER / "aufgaben.json").read_text(encoding="utf-8"))


def eintrag(a):
    n, phase = a["nummer"], a["phase"]
    id_ = a["id"]
    ordner = ("forschung" if phase == 0 else "pilot") + "/" + id_.lower().replace("-", "")
    status = "Offen" if a["weiter"] else "Erledigt"
    hinweis = "<p>" + escape(a["weiter"]) + "</p>" if a["weiter"] else ""
    return f"""<li data-status="{status}" data-phase="{phase}">
<div class="stand"><b>{id_}</b> {status}</div>
<div><h3>{escape(a['titel'])}</h3>{hinweis}</div>
<div class="links"><a href="{REPO}/issues/{n}" aria-label="Issue {n}">#{n}</a>
<a href="{REPO}/blob/main/{ordner}/README.md" aria-label="Unterlagen {id_}">Unterlagen</a></div></li>"""


def render():
    daten = aufgaben()
    karten = "".join(
        f'<a class="karte" href="../{url}"><span>{i:02} · {art}</span><h2>{titel}</h2>'
        f'<p>{text}</p><strong>Ausprobieren <span aria-hidden="true">→</span></strong></a>'
        for i, (url, art, titel, text) in enumerate(KARTEN, start=1))
    phasen = "".join(f'<option value="{i}">M{i} · {titel}</option>' for i, titel in enumerate(PHASEN))
    zeilen = "".join(map(eintrag, daten))
    stil = (HIER / "stil.css").read_text(encoding="utf-8")
    vorlage = (HIER / "vorlage.html").read_text(encoding="utf-8")
    return (vorlage.replace("/*CSS*/", stil).replace("<!--KARTEN-->", karten)
            .replace("<!--PHASEN-->", phasen).replace("<!--AUFGABEN-->", zeilen))


def paket(ziel):
    index = (HIER / "index.html").read_bytes()
    if render().encode() != index:
        raise ValueError("Erst die Einstiegsseite neu erstellen")
    inhalt = {"stand/index.html": index}
    for url, *_ in KARTEN:
        inhalt[url] = (HIER.parent / url).read_bytes()
    inhalt["START.txt"] = ("Deutschland durchgerechnet · Arbeitsstand 20.12.2026\n\n"
                           "Das gesamte Archiv entpacken und stand/index.html im Browser öffnen.\n"
                           "Die fünf Vergleiche laufen lokal mit JavaScript. Quellen und GitHub benötigen Internet.\n"
                           "Die Rechenbeispiele sind ungeprüfte Forschungsproben. Keine Prognose oder Wahlempfehlung.\n"
                           + REPO + "\n").encode()
    inhalt["SHA256.txt"] = "".join(f"{sha256(b).hexdigest()}  {p}\n"
                                    for p,b in inhalt.items()).encode()
    with ZipFile(ziel, "x") as z:
        for name, roh in inhalt.items():
            info = ZipInfo(name, date_time=(2026,12,20,0,0,0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, roh)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paket", type=Path, help="Neues ZIP mit allen fünf Ansichten")
    args = parser.parse_args()
    if args.paket:
        paket(args.paket)
    else:
        (HIER / "index.html").write_text(render(), encoding="utf-8")
