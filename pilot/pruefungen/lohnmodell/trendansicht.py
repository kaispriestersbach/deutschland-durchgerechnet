"""Lokale Szenarienansicht aus der geprüften N.1-Ausgabe."""
import json
from .trend import ZIEL

SEITE = """<!doctype html>
<html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mindestlohn und regulärer Lohnanstieg · N.1</title>
<style>
*{box-sizing:border-box}body{max-width:860px;margin:3rem auto;padding:0 20px;background:#faf9f5;
font:17px/1.5 system-ui;color:#172e3b;font-variant-numeric:tabular-nums}
h1{font: bold clamp(29px,5vw,44px)/1.1 Georgia,serif;margin:12px 0}
h2{font-size:21px;margin:1.6em 0 .4em}small,label{font-weight:bold;color:#086359}
select{display:block;width:100%;margin:5px 0 15px;padding:12px;background:white;color:inherit;
font:inherit;border:1px solid #688384;border-radius:4px}p{margin:.5em 0 1.25em}
section{padding:18px;background:#e3f0eb}strong{font-size:30px}
table{width:100%;border-collapse:collapse;font-size:clamp(13px,2.4vw,17px)}
td,th{text-align:right;padding:8px 2px;border-bottom:1px solid #bacbc9}
th:first-child{text-align:left}td{white-space:nowrap}td:last-child{font-weight:bold;color:#086359}
i{display:block;background:#128473;height:6px;margin:4px 0 0 auto}
footer{margin-top:2em;font-size:15px}a{color:#086359}
</style>
<main><small>DEUTSCHLAND DURCHGERECHNET · ENTWICKLUNGSRECHNUNG N.1</small>
<h1>Was bringt die Erhöhung auf 12 €?</h1>
<p>Zusätzliches Monatsbrutto im Oktober 2023 je Person, die im Juli 2022 weniger als 12 € verdiente. Wie viel davon die Reform erklärt, hängt vom Lohnverlauf ohne die Erhöhung ab.</p>
<label for="wahl">Annahme für den Verlauf ohne Oktobererhöhung</label><select id="wahl"></select>
<div aria-live="polite"><section id="summe"></section>
<h2>Monatsbrutto nach Ausgangsjob</h2>
<table><thead><tr><th>Job</th><th>Januar 2016<br>Kontrolle</th><th>Okt. 2023<br>M.1</th><th>Okt. 2023<br>Auswahl</th></tr></thead><tbody id="gruppen"></tbody></table>
<h2>Wie gut passt die Auswahl zum Herbst 2022?</h2>
<p>Wachstumsabstand beim Monatsbrutto zur benachbarten Lohngruppe in Logpunkten. Verglichen werden weiter Beschäftigte im selben Betrieb über jeweils drei Monate, bereinigt um den Vorlauf bis September.</p>
<table><thead><tr><th>Endmonat</th><th>Studie</th><th>M.1</th><th>Auswahl</th></tr></thead><tbody id="studie"></tbody></table>
<p id="fehler"></p></div>
<footer>Die Eurobeträge gelten für je 720 synthetische Ausgangspersonen einschließlich späterer Monate ohne Job mit 0 €. Die Balken zeigen die Auswahl auf einer Skala bis 120 €. Die Kontrollrechnung zur Einführung 2015 bleibt gleich. Die historischen Vergleiche prüfen einen anderen Personenkreis und Zeitraum. Eine unabhängige Bestätigung der Eurobeträge steht aus.
<p><a href="https://docs.iza.org/dp17575.pdf#page=39">Studienvergleich · Tabelle B1</a> · <a href="../../../pilot/pruefungen/lohnmodell/Trend.md">Methode und Quellen</a></p></footer></main>
<script>
const daten=DATEN, id=k=>document.getElementById(k), w=id("wahl");
const zahl=x=>x.toLocaleString("de-DE",{minimumFractionDigits:2,maximumFractionDigits:2});
const euro=x=>zahl(x)+" €";
for(const [k,d] of Object.entries(daten.szenarien))w.add(new Option(d.name,k));
function anzeigen(){
 const d=daten.szenarien[w.value], alt=daten.szenarien.dauer;
 id("summe").innerHTML='<strong>+'+euro(d.werte[3])+'</strong> im Monat<br>'+
 'Ohne Erhöhung steigen die Stundenlöhne bis Juli 2023 bei regulärem Verbleib im selben Betrieb im Mittel um '+zahl(d.lohn)+' %. Bei '+zahl(d.minus)+' % dieser Gruppe sinkt der Stundenlohn.';
 id("gruppen").innerHTML=["Minijob","Teilzeit","Vollzeit","Alle"].map((a,i)=>
 '<tr><th>'+a+'</th><td>'+euro(daten.frueh[i])+'</td><td>'+euro(alt.werte[i])+'</td><td>'+euro(d.werte[i])+
 '<i style="width:'+d.werte[i]/1.2+'%"></i></td></tr>').join("");
 id("studie").innerHTML=["Oktober","November","Dezember"].map((a,i)=>
 '<tr><th>'+a+'</th><td>'+zahl(daten.ziel[i])+'</td><td>'+zahl(alt.monate[i])+'</td><td>'+zahl(d.monate[i])+'</td></tr>').join("");
 id("fehler").textContent="Mittlere absolute Abweichung über beide Profile und drei Monate für die Auswahl "+zahl(d.fehler)+" Logpunkte, für M.1 "+zahl(alt.fehler)+" Logpunkte.";
}
w.onchange=anzeigen;anzeigen();
</script></html>"""


def seite(d):
    def euro(v):
        return [v["t12"][k]["euro"] for k in ("kurz","teil","voll","alle")]
    monate = ("okt","nov","dez")
    szenarien = {}
    z = d["2022"]
    namen = dict(d["plan"]["varianten"],fix="N.1 mit bisherigen Stundenparametern",dauer="M.1 mit Lohnvorgeschichte")
    for k,name in namen.items():
        v = z["mittel"][k]
        r = z["vergleich"][k]["verbleib0"]
        szenarien[k] = dict(name=name,werte=euro(v),lohn=r["mittel"],minus=r["minus"],
                            fehler=z["mae"][k],monate=[v["fenster"][m]["alle"]["monat"] for m in monate])
    daten = dict(szenarien=szenarien,frueh=euro(d["2015"]["mittel"]["N"]),
                 ziel=[d["ziele"][m]["monat"] for m in monate])
    return SEITE.replace("DATEN",json.dumps(daten,ensure_ascii=False,allow_nan=False).replace("<",r"\u003c"))


if __name__=="__main__":
    ZIEL.with_name("Trend.html").write_text(seite(json.loads(ZIEL.read_bytes())),encoding="utf-8")
