"""Interaktiver Länderabgleich als lokale HTML-Datei ohne Fremdskripte."""
from html import escape
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pilot.wohnvergleich import bericht, lade


def zahl(n):
    return f"{n:,}".replace(",", ".")


def ansicht():
    a, b, c = [lade(j) for j in (2021, 2022, 2023)]
    d = bericht()["rechnung"]
    teile = []
    for quelle, key, klasse in [(a, "stand_2022", "damals"), (b, "rueckblick_mit_vorjahr", "spaeter")]:
        zeilen = []
        for land, wert in c["jahresende"].items():
            stats = d[key]["vergleich"][land]
            fehler = stats["absolut_relativ_prozent"]
            if not (0 <= fehler <= 100 and stats["differenz"] <= 0):
                raise ValueError("Darstellung nur für Unterschätzungen")
            formatiert = f"{fehler:.2f}".replace(".", ",")
            zeilen.append(f"""<tr><th scope="row">{escape(land)}</th>
<td>{zahl(quelle['jahresende'][land])}</td><td>{zahl(wert)}</td>
<td><div class="balken"><span style="width:{fehler:.5f}%"></span></div>
<strong>{formatiert} %</strong></td></tr>""")
        titel = "Stand vor der Reform" if quelle is a else "Rückblick mit dem Vorjahreswert"
        wann = "Die Ländertabelle für 2021 erschien am 5. Dezember 2022." if quelle is a else (
            "Die hier verwendete Zeitreihe für 2022 stammt vom 25. September 2026. Sie lag zum Stichtag nicht vor.")
        teile.append(f"""<section class="{klasse}"><h2>{titel}</h2><p>{wann}</p>
<table><caption>Alle Haushalte mit Wohngeld am 31. Dezember. Fehler als Anteil am beobachteten Bestand 2023.</caption>
<thead><tr><th scope="col">Gebiet</th><th scope="col">{quelle['jahr']}</th>
<th scope="col">2023</th><th scope="col">Fehler</th></tr></thead>
<tbody>{''.join(zeilen)}</tbody></table>
<p class="quelle"><a href="{escape(quelle['quelle'])}">Quelle für {quelle['jahr']}</a> ·
<a href="{escape(c['quelle'])}">Quelle für 2023</a></p></section>""")
    return VORLAGE.replace("<!--Werte-->", "".join(teile))


VORLAGE = """<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wohngeld 2023 · Deutschland durchgerechnet</title>
<style>
:root{--ink:#102e36;--paper:#fcfaf2;--sea:#08675f;--line:#b6cac3;--muted:#415b5f;--mint:#9ae2c8;--orange:#ffb16b;color:var(--ink);background:var(--paper);font:17px/1.53 system-ui,sans-serif}
*{box-sizing:border-box}
body,h1,h2,h3,p{margin:0}
.wrap{width:min(1110px,90%);margin:auto}
header,footer{background:var(--ink);color:var(--paper)}
.bar,.mark,.tools{display:flex;align-items:center;gap:12px}
.bar{min-height:74px;padding:12px 0;justify-content:space-between}
.mark{font-weight:690;letter-spacing:-.02em}
.mark span{width:30px;height:26px;flex-shrink:0;background:linear-gradient(to top,var(--mint) 42%,transparent 42%) 0 0/7px 100%,linear-gradient(to top,var(--orange) 100%,transparent 100%) 11px 0/7px 100%,linear-gradient(to top,var(--mint) 70%,transparent 70%) 22px 0/7px 100%;background-repeat:no-repeat}
a{color:var(--sea);text-underline-offset:.2em}
:focus-visible{outline:3px solid #ca5e14;outline-offset:3px}
h1,h2{font-family:Georgia,serif;font-weight:normal;line-height:1.08;letter-spacing:-.035em}
h1{font-size:clamp(2rem,4.8vw,3.8rem);margin:.35em 0}
h2{font-size:clamp(1.65rem,3vw,2.4rem)}
.intro{padding:42px 0 32px}
.intro p{max-width:76ch}
.kicker{font-size:.77rem;letter-spacing:.11em;text-transform:uppercase;font-weight:720;color:var(--sea)}
button,select{border:1px solid var(--sea);border-radius:5px;font:inherit;padding:.57em .8em;cursor:pointer;background:#fff;color:var(--ink)}
button{font-weight:650}
button:hover{background:#e5f4ed}
footer{padding:24px 0;font-size:.88rem}

.wrap{width:min(920px,94%)}.intro{padding:28px 0 22px}
h1{font-size:clamp(2rem,4vw,3rem)}h2{font-size:1.75rem;margin:.9em 0 .35em}
fieldset{border:0;min-width:0;margin:0;padding:0}
legend{font-weight:bold;padding:0;margin-bottom:8px}
label{cursor:pointer;display:inline-block;padding:8px 10px 8px 34px;border:1px solid var(--sea);border-radius:4px;margin:2px 6px 5px 0}
input{position:absolute;margin:17px 0 0 10px;accent-color:var(--ink)}
input:checked+label{background:var(--mint)}input:focus-visible+label{outline:3px solid #ba5014;outline-offset:2px}
@media screen{#alt:checked~.spaeter,#neu:checked~.damals{display:none}}
table{font-variant-numeric:tabular-nums;width:100%;border-collapse:collapse;font-size:.94rem}
caption{text-align:left;margin:1.3em 0 .7em;color:var(--muted)}
td,th{padding:.49em .5em;text-align:right;border-bottom:1px solid var(--line);white-space:nowrap}
th:first-child{text-align:left;white-space:normal;overflow-wrap:anywhere;hyphens:auto}
tbody th{font-weight:500}thead{background:#dcece6}tbody tr:first-child{background:#fce4c9}
td:last-child{width:37%}.balken{width:calc(100% - 5.2em);background:#d5e0dc;display:inline-block;vertical-align:middle}
.balken span{height:.65em;display:block;background:var(--sea)}
strong{display:inline-block;min-width:5.2em}
.quelle{margin:12px 0}aside{padding:20px 0 30px;max-width:79ch}
@media(max-width:630px){table{font-size:clamp(12px,3.8vw,15px)}td,th{padding:7px 3px}
td:last-child{width:auto}.balken{display:block;width:100%}strong{min-width:0}.bar{font-size:.87rem}
label{font-size:.9rem;display:block;width:fit-content}}
@page{size:A4;margin:13mm}
@media print{body{font-size:11pt}legend,input,label,.bar,footer{display:none}
section{break-inside:avoid}.spaeter{break-before:page}td,th{padding:.27em}
h1{font-size:22pt}.intro{padding:0}table{font-size:10pt}.balken{print-color-adjust:exact}}
</style></head>
<body><header><div class="wrap bar"><div class="mark"><span></span>Deutschland durchgerechnet</div></div></header>
<main class="wrap"><div class="intro"><p class="kicker">Wohngeld · Rücktest 2023</p>
<h1>Wie weit lag die Fortschreibung daneben?</h1>
<p>Wir nehmen an, dass die Zahl der Haushalte mit Wohngeld gleich bleibt. In allen Ländern unterschätzt das den tatsächlichen Bestand Ende 2023. Wähle das Ausgangsjahr, um den Unterschied zu sehen.</p></div>
<fieldset><legend>Welcher Bestand wird fortgeschrieben?</legend>
<input type="radio" name="zeit" id="alt" checked><label for="alt">2021 · damals bekannt</label>
<input type="radio" name="zeit" id="neu"><label for="neu">2022 · später verfügbar</label>
<!--Werte--></fieldset>
<aside><strong>Rechenweg</strong> · Differenz zwischen den Beständen durch den Wert 2023 teilen und den Betrag in Prozent angeben. Ein voller Balken entspricht 100 Prozent. Fallzahlen sind auf fünf Haushalte gerundet. Der Vergleich misst weder die Jahresausgaben noch den ursächlichen Effekt der Reform.</aside>
</main><footer><div class="wrap">Forschungsstand · 20. Dezember 2026 · Destatis, Wohngeldstatistik</div></footer></body></html>"""


if __name__ == "__main__":
    print(ansicht())
