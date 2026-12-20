"""G3 · Offline-Darstellung von Haupttätigkeiten und paralleler Sorgezeit."""
from html import escape
from pathlib import Path
import sys

HIER = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HIER.parents[1]))

from pilot.g3.pruefen import bericht, pruefe

NAMEN = dict(Z1="Erwerb", Z2="Wege", Z3="Sorgearbeit", Z4="Schlaf", Z5="Freie Zeit", Z6="Übriges")
PERSONEN = ("Mutter", "Großmutter")
TEXTE = {
    "basis": ("Bisher hilft die Großmutter eine Stunde.",
              "Um 15 Uhr übernimmt die Mutter. Alle weiteren Betreuungszeiten im Tagesplan bleiben in den anderen Varianten gleich."),
    "wechsel": ("Die Mutter übernimmt die Stunde von der Großmutter.",
                "Die freie Zeit der Mutter sinkt im Modell um eine Stunde. Die Großmutter hat eine Stunde mehr. Für beide zusammen bleibt die Betreuung gleich lang."),
    "kita": ("Die Großmutter hat im Modell eine Stunde mehr freie Zeit.",
             "Für die Mutter ändert sich gegenüber dem bisherigen Plan nichts. Wir nehmen an, dass beide Kinder bleiben können und die Großmutter die Stunde frei nutzt."),
}


def uhr(n):
    return f"{n//60:02}:{n%60:02}"


def ab_vier(bloecke):
    tag = [(max(a, 240)-240, b-240, k) for a,b,k in bloecke if b > 240]
    nacht = [(a+1200, min(b, 240)+1200, k) for a,b,k in bloecke if a < 240]
    return sorted(tag + nacht)


def zeitpunkt(n):
    return uhr((n+240) % 1440)


def spur(name, fall):
    balken = "".join(f'<b class="{k}" style="width:{(b-a)/14.4:.6f}%"></b>' for a,b,k in ab_vier(fall["haupt"]))
    neben = "".join(f'<b class="neben" style="left:{a/14.4:.6f}%;width:{(b-a)/14.4:.6f}%"></b>'
                    for a,b,k in ab_vier(fall["parallel"]))
    return f"""<div class="spur"><div class="bilanz"><h3>{name}</h3>
<span>{fall['sorge_eindeutig']} Min. Sorgezeit inklusive paralleler Hilfe</span></div>
<div class="zeit" aria-hidden="true">{balken}{neben}</div>
<div class="skala" aria-hidden="true">{''.join(f'<span>{(n+4)%24:02}</span>' for n in range(0,25,4))}</div></div>"""


def zeiten(name, fall):
    listen = []
    for a,b,k in ab_vier(fall["haupt"]):
        listen.append(f"<li>{zeitpunkt(a)}–{zeitpunkt(b)} · {NAMEN[k]}</li>")
    for a,b,k in ab_vier(fall["parallel"]):
        listen.append(f"<li>Parallel {zeitpunkt(a)}–{zeitpunkt(b)} · {NAMEN[k]}</li>")
    return f"<div><h3>{name}</h3><ul>{''.join(listen)}</ul></div>"


def variante(key, faelle):
    konten = [faelle[name]["konto"] for name in PERSONEN]
    if any(sum(k.values()) != 1440 for k in konten):
        raise ValueError("Tagesgrenze")
    zeilen = []
    for k, label in NAMEN.items():
        zellen = "".join(f'<td>{uhr(konto[k])}</td>' for konto in konten)
        zeilen.append(f'<tr><th scope="row"><i class="{k}"></i>{label}</th>{zellen}</tr>')
    return f"""<section data-fall="{key}"><div class="kopf"><h2>Tagesablauf · {dict(basis="Großmutter", wechsel="Mutter", kita="Kita")[key]} übernimmt</h2><p>Von 4 Uhr bis 4 Uhr am Folgetag</p></div>
{''.join(spur(name, faelle[name]) for name in PERSONEN)}
<table><caption>Haupttätigkeiten in Stunden und Minuten</caption>
<thead><tr><th scope="col">Tätigkeit</th><th scope="col">Mutter</th><th scope="col">Großmutter</th></tr></thead>
<tbody>{''.join(zeilen)}</tbody><tfoot><tr><th scope="row">Gesamt</th><td>24:00</td><td>24:00</td></tr></tfoot></table>
<p class="hilfe">Der schraffierte Abschnitt zeigt, wann die Mutter gleichzeitig betreut und etwas anderes tut. Von 17 bis 17.30 Uhr zählt die Betreuung zur Sorgezeit. Im Tagesbudget sind die 30 Minuten aber schon unter »Übriges« enthalten.</p>
<details><summary>Alle Anfangs- und Endzeiten</summary><div class="plaene">
{''.join(zeiten(name, faelle[name]) for name in PERSONEN)}</div></details></section>"""


def render():
    daten = pruefe(bericht())["zeit"]["varianten"]
    meldungen, ansichten = [], []
    for key, (titel, text) in TEXTE.items():
        p, q = (daten[key][name] for name in PERSONEN)
        if ([p["konto"]["Z3"], q["konto"]["Z3"], p["konto"]["Z5"], q["konto"]["Z5"]]
                != {"basis": [180,60,240,540], "wechsel": [240,0,180,600], "kita": [180,0,240,600]}[key]
                or p["parallel"] != [[1020,1050,"Z3"]] or q["parallel"]):
            raise ValueError("Texte der Varianten neu prüfen")
        meldungen.append(f'<div class="ergebnis" data-fall="{key}"><strong>{escape(titel)}</strong>'
                         f'<p>{escape(text)}</p></div>')
        ansichten.append(variante(key, daten[key]))
    lese = lambda name: (HIER / name).read_text(encoding="utf-8").strip()
    return (lese("vorlage.html").replace("/*CSS*/", lese("stil.css"))
            .replace("<!--ERGEBNIS-->", "".join(meldungen))
            .replace("<!--VERLAEUFE-->", "".join(ansichten)) + "\n")


if __name__ == "__main__":
    (HIER / "zeit.html").write_text(render(), encoding="utf-8")
