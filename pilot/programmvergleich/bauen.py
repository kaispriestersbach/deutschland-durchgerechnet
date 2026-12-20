"""Lokale Prüfansicht für 21 Felder aus der F4-Vorfassung."""
from html import escape as h
from pathlib import Path
import sys
from urllib.parse import urlparse

HIER = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HIER.parents[1]))

from pilot.f4.pruefen import bericht, pruefe

PROGRAMME = ("afd", "bsw", "union", "fdp", "gruene", "linke", "spd")
THEMEN = ("arbeit", "familie", "wohnen")


def liste(d, paare):
    return "<dl>" + "".join(f"<dt>{text}</dt><dd>{h(d[key])}</dd>" for key, text in paare) + "</dl>"


def beleg(quelle, url):
    ziel = urlparse(quelle["url"])
    if (ziel.scheme != "https" or ziel._replace(fragment="") != urlparse(url)._replace(fragment="")
            or ziel.fragment != f"page={quelle['seite']}"):
        raise ValueError("Quelle ohne passenden PDF-Anker")
    return (f'<a href="{h(quelle["url"])}" target="_blank" rel="noopener noreferrer">'
            f'PDF S. {quelle["seite"]} · {h(quelle["suchbegriff"])}</a>')


def zeige(d, p, t):
    feld = d["felder"][p + "-" + t]
    programm = d["programme"][p]
    thema = d["themen"][t]
    if (feld["freigabe"] is not False or feld["wirkung"] is not None
            or feld["stichtag"] != d["stichtag"] or feld["programm"] != p or feld["thema"] != t):
        raise ValueError("Feld passt nicht zum Prüfumfang")
    quellen = "<br>".join(beleg(q, programm["url"]) for q in feld["fundstellen"])
    if not quellen:
        raise ValueError("Quellen fehlen")
    zeit = liste(feld, (("zielgruppe", "Für wen?"), ("zeitraum", "Wann?"),
                        ("finanzierung", "Finanzierung"), ("wechselwirkung", "Zusammenspiel")))
    pruefung = liste(feld, (("pruefannahme", "Mögliche Auslegung"),
                            ("institutionen", "Wer entscheidet?"),
                            ("kapazitaet", "Welche Kapazität ist belegt?"),
                            ("einigung", "Einigungsvariante"),
                            ("datenstand", "Datenstand"), ("pruefstatus", "Prüfstatus")))
    return f"""<article data-umfang="{h(feld['abdeckung'])}" data-partei="{p}" data-thema="{t}" aria-labelledby="titel-{p}-{t}">
<div class="abschnitt"><h2 id="titel-{p}-{t}"><small>{h(thema['name'])}</small>{h(programm['name'])}</h2>
<span class="status">Abdeckung · {h(feld['abdeckung'])}</span></div>
<p class="grund"><b>{h(thema['frage'])}</b> {h(thema['basis'])}</p>
<div class="feld">
<div class="teil"><h3>Aussage im Programm</h3><p>{h(feld['programmbefund'])}</p>
<p class="quelle">{h(programm['titel'])} · {h(programm['datum'])}<br>{quellen}</p>
<details><summary>Zielgruppe und Finanzierung</summary>{zeit}</details></div>
<div class="teil"><h3>Was bleibt offen?</h3><p>{h(feld['grenze'])}</p>
<details><summary>Auslegung und Umsetzung</summary>{pruefung}</details></div>
</div><a class="back" href="#filter">Zurück zur Auswahl</a></article>"""


def render(d):
    pruefe(d)
    if (d["freigabe"] is not False or d["vergleich"]["freigabe"] is not False
            or d["stichtag"] != "2025-02-22" or len(d["felder"]) != 21):
        raise ValueError("Die Ansicht ist nur für diese gesperrte Vorfassung bestimmt")
    beispiel = d["eigenbeispiel"]
    probe = f"""<details class="beispiel"><summary>Eigenes Rechenbeispiel ohne Parteizuschreibung</summary>
<p><b>{h(beispiel['titel'])}</b> · {h(beispiel['beschreibung'])}</p>
<p>{h(beispiel['ergebnis'])}</p><p>{h(beispiel['grenze'])}</p></details>"""

    def optionen(keys, werte):
        return "".join(f'<option value="{k}">{h(werte[k]["name"])}</option>' for k in keys)

    def lese(datei):
        return (HIER / datei).read_text(encoding="utf-8").strip()

    return (lese("vorlage.html").replace("/*CSS*/", lese("stil.css"))
            .replace("/*JS*/", lese("auswahl.js")).replace("<!--DEMO-->", probe)
            .replace("<!--PARTEIEN-->", optionen(PROGRAMME, d["programme"]))
            .replace("<!--THEMEN-->", optionen(THEMEN, d["themen"]))
            .replace("<!--FELDER-->", "\n".join(zeige(d, p, t) for t in THEMEN for p in PROGRAMME)) + "\n")


if __name__ == "__main__":
    (HIER / "programme.html").write_text(render(bericht()), encoding="utf-8")
