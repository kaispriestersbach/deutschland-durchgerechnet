"""Lokale Szenarienansicht der Kalibrierung P.1."""
import json
from statistics import mean
from .hoehe import ZIEL

SEITE = """<!doctype html>
<html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wie stark ändern sich niedrige Löhne? · P.1</title>
<style>
*{box-sizing:border-box}body{max-width:870px;margin:2.5rem auto;padding:0 16px;background:#faf9f5;
font:16px/1.5 system-ui;color:#172e3b;font-variant-numeric:tabular-nums}
h1{font:bold clamp(28px,5vw,43px)/1.13 Georgia,serif;margin:12px 0}
h2{font-size:21px;margin:1.55em 0 .4em}small,label{font-weight:bold;color:#086359}
select{display:block;width:100%;margin:5px 0 15px;padding:10px;background:white;color:inherit;
font:inherit;border:1px solid #688384;border-radius:4px}p{margin:.5em 0 1.25em}
.box{background:#e2eee8;padding:15px;display:grid;grid-template-columns:1fr 1fr;gap:12px}
strong{font-size:clamp(23px,4vw,32px);display:block}
table{width:100%;border-collapse:collapse;font-size:clamp(13px,2.4vw,16px)}
td,th{text-align:right;padding:8px 3px;border-bottom:1px solid #bacbc9}
th:first-child{text-align:left}td{white-space:nowrap}td:last-child{font-weight:bold;color:#086359}
#werte td:nth-child(2){color:#953d29;font-weight:bold}
.track{display:block;height:6px;border-radius:2px;background:currentColor;margin:4px 0 0 auto}
footer{margin:2em 0;font-size:15px}a{color:#086359}
</style>
<main><small>DEUTSCHLAND DURCHGERECHNET · ENTWICKLUNGSRECHNUNG P.1</small>
<h1>Wie stark ändern sich niedrige Löhne?</h1>
<p>Eine Simulation für die Einführung von 8,50 € und die Erhöhung auf 12 €. Die Höhe individueller Lohnänderungen ist indirekt aus Studien abgeleitet.</p>
<label for="wahl">Annahme für jährliche Lohnänderungen</label><select id="wahl"></select>
<div aria-live="polite">
<div id="summe" class="box"></div>
<p>Zusätzliches Monatsbrutto zwölf Monate nach der Reform je Person, die anfangs weniger als den neuen Mindestlohn verdiente. Je 720 synthetische Personen, bei fehlendem Job mit 0 €.</p>
<h2>Stundenlohn ohne Reform nach einem Jahr</h2>
<p>Die erste Spalte mit Beträgen erfasst nur Beschäftigte mit Kürzung, die zweite nur Beschäftigte mit Erhöhung. Beide Gruppen waren durchgehend sozialversicherungspflichtig im selben Betrieb beschäftigt.</p>
<label for="einheit">Mittlere Änderung anzeigen in</label>
<select id="einheit"><option value="prozent">Prozent</option><option value="euro">Euro je Stunde</option></select>
<table><thead><tr><th>Ausgangslohn</th><th>Kürzung</th><th>Erhöhung</th></tr></thead><tbody id="werte"></tbody></table>
<p id="kante"></p>
<h2>Reformwirkung nach Ausgangsjob</h2>
<table><thead><tr><th>Job</th><th>Jan. 2016<br>O.1</th><th>Jan. 2016<br>Auswahl</th><th>Okt. 2023<br>O.1</th><th>Okt. 2023<br>Auswahl</th></tr></thead><tbody id="gruppen"></tbody></table>
<h2>Vergleich mit Studien zum Monatsbrutto</h2>
<p>Mittlere absolute Abweichung des Wachstumsabstands zweier Lohngruppen in Logpunkten. Kleinere Werte bedeuten eine bessere Übereinstimmung in den untersuchten Zeitfenstern.</p>
<table><thead><tr><th>Zeitraum</th><th>O.1</th><th>Auswahl</th></tr></thead><tbody id="fehler"></tbody></table></div>
<footer>Die Datenquellen messen unterschiedliche Verdienstbegriffe. Die Eurobeträge nach zwölf Monaten sind synthetische Szenarien. Das reine Sockelszenario verändert nur den frühen Lauf.
<p><a href="../../../pilot/pruefungen/lohnmodell/Hoehe.md">Bericht mit Quellen und Methode</a></p></footer></main>
<script>
const daten=DATEN, id=k=>document.getElementById(k), w=id("wahl");
const zahl=(x,n=2)=>x.toLocaleString("de-DE",{minimumFractionDigits:n,maximumFractionDigits:n});
const euro=x=>zahl(x)+" €";
for(const [k,d] of Object.entries(daten))w.add(new Option(d.name,k));
function anzeigen(){
 const d=daten[w.value], alt=daten.O, unit=id("einheit").value;
 id("summe").innerHTML=d.jahre.map((j,i)=>'<div>'+["Einführung 2015","Erhöhung 2022"][i]+'<strong>+'+
 euro(j.euro[3])+'</strong>O.1 &nbsp;+'+euro(alt.jahre[i].euro[3])+'</div>').join("");
 const labels=["unter 8,50 €","8,50 bis unter 10 €","10,45 bis unter 12 €","12 bis unter 13 €"];
 const skala=Math.max(...Object.values(daten).flatMap(v=>v.jahre.flatMap(j=>j.betrag.flatMap(b=>b[unit].map(Math.abs)))));
 id("werte").innerHTML=d.jahre.flatMap((j,i)=>['<tr><th colspan="3">'+["Okt. 2013 bis Okt. 2014","Juli 2022 bis Juli 2023"][i]+'</th></tr>',
 ...j.betrag.map((b,a)=>'<tr><th>'+labels[i*2+a]+'</th>'+b[unit].map(x=>'<td>'+(x>0?'+':'')+zahl(x)+(unit=="euro"?" €":" %")+
 '<i class="track" style="width:'+100*Math.abs(x)/skala+'%"></i></td>').join("")+'</tr>')]).join("");
 id("kante").textContent=zahl(d.jahre[0].kante,1)+" % der simulierten Abstiege unter 8,50 € im selben Betrieb enden bei genau 8,49 €.";
 id("gruppen").innerHTML=["Minijob","Teilzeit","Vollzeit","Alle"].map((a,i)=>
 '<tr><th>'+a+'</th>'+[alt.jahre[0],d.jahre[0],alt.jahre[1],d.jahre[1]].map(j=>'<td>'+euro(j.euro[i])+'</td>').join("")+'</tr>').join("");
 id("fehler").innerHTML=["Wellen 2015 und 2016","Oktober bis Dezember 2022"].map((a,i)=>
 '<tr><th>'+a+'</th><td>'+zahl(alt.jahre[i].fehler,3)+'</td><td>'+zahl(d.jahre[i].fehler,3)+'</td></tr>').join("");
}
w.onchange=anzeigen;id("einheit").onchange=anzeigen;anzeigen();
</script></html>"""


def seite(d):
    daten = {}
    namen = dict(d["plan"]["varianten"],fix="P.1 mit Stundenfaktoren aus O.1")
    for k in ("P","O","sockel","spanien","alternativ","fix"):
        jahre = []
        for y in ("2015","2022"):
            z = d[y]
            key = "P" if k=="sockel" and y=="2022" else k
            t = z["mittel"][key]["t12"]
            rows = [v["betraege"] for v in z["normal"][key].values()]
            betrag = [{u:[mean(b[i][a][u] for b in rows) for a in ("minus","plus")]
                       for u in ("prozent","euro")} for i in range(2)]
            kante = mean(100*b[1]["kante"]/b[1]["abstieg"] for b in rows) if y=="2015" else None
            jahre.append(dict(euro=[t[a]["euro"] for a in ("kurz","teil","voll","alle")],
                              betrag=betrag,kante=kante,fehler=z["mae"][key]))
        daten[k] = dict(name=namen[k],jahre=jahre)
    return SEITE.replace("DATEN",json.dumps(daten,allow_nan=False,ensure_ascii=False).replace("<",r"\u003c"))


if __name__=="__main__":
    ZIEL.with_name("Hoehe.html").write_text(seite(json.loads(ZIEL.read_bytes())),encoding="utf-8")
