"""Interaktiver, lokaler Vergleich der beiden Reformen ohne externe Ressourcen."""
import json
from .starrheit import ZIEL

SEITE = """<!doctype html>
<html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nominallöhne im Niedriglohnbereich · O.1</title>
<style>
*{box-sizing:border-box}body{max-width:820px;margin:2.5rem auto;padding:0 18px;background:#faf9f5;
font:16px/1.5 system-ui;color:#172e3b;font-variant-numeric:tabular-nums}
h1{font:bold clamp(28px,5vw,43px)/1.13 Georgia,serif;margin:12px 0}
h2{font-size:21px;margin:1.55em 0 .4em}small,label{font-weight:bold;color:#086359}
select{display:block;width:100%;margin:5px 0 15px;padding:10px;background:white;color:inherit;
font:inherit;border:1px solid #688384;border-radius:4px}p{margin:.5em 0 1.25em}
.box{background:#e2eee8;padding:15px;display:grid;grid-template-columns:1fr 1fr;gap:12px}
strong{font-size:clamp(23px,4vw,32px);display:block}
table{width:100%;border-collapse:collapse;font-size:clamp(13px,2.4vw,16px)}
td,th{text-align:right;padding:8px 2px;border-bottom:1px solid #bacbc9}
th:first-child{text-align:left}td{white-space:nowrap}td:last-child{font-weight:bold;color:#086359}
.bar{display:flex;height:22px;border-radius:4px;overflow:hidden;margin:5px 0 8px}
.bar i:first-child,.minus{background:#a44532}.bar i:nth-child(2),.null{background:#e5b553}
.bar i:last-child,.plus{background:#087365}
b{display:inline-block;width:11px;height:11px;margin-right:5px;border-radius:2px}
figure{margin:1rem 0}figcaption{font-size:15px}footer{margin:2em 0;font-size:15px}a{color:#086359}
</style>
<main><small>DEUTSCHLAND DURCHGERECHNET · ENTWICKLUNGSRECHNUNG O.1</small>
<h1>Wie oft bleiben niedrige Löhne gleich?</h1>
<p>Wie sich der simulierte Mindestlohneffekt verändert, wenn der Stundenlohn ohne Reform seltener sinkt oder häufiger gleich bleibt.</p>
<label for="wahl">Annahme für jährliche Lohnänderungen im selben Betrieb</label><select id="wahl"></select>
<div aria-live="polite">
<div id="summe" class="box"></div>
<p>Zusätzliches Monatsbrutto zwölf Monate nach der Reform je Person, die anfangs weniger als den neuen Mindestlohn verdiente. Je 720 synthetische Personen, bei fehlendem Job mit 0 €.</p>
<h2>Stundenlohn ohne Reform nach einem Jahr</h2>
<p>Durchgehend sozialversicherungspflichtig Beschäftigte im selben Betrieb unter der neuen Schwelle zu Beginn. Unverändert bedeutet auf den Cent gleich.</p>
<div id="balken"></div><p id="hinweis"></p>
<h2>Reformwirkung nach Ausgangsjob</h2>
<table><thead><tr><th>Job</th><th>Jan. 2016<br>N.1</th><th>Jan. 2016<br>Auswahl</th><th>Okt. 2023<br>N.1</th><th>Okt. 2023<br>Auswahl</th></tr></thead><tbody id="gruppen"></tbody></table>
<h2>Vergleich mit Studien zum Monatsbrutto</h2>
<p>Mittlere absolute Abweichung des Wachstumsabstands zweier Lohngruppen in Logpunkten. Kleinere Werte bedeuten eine bessere Übereinstimmung in den untersuchten Zeitfenstern.</p>
<table><thead><tr><th>Zeitraum</th><th>N.1</th><th>Auswahl</th></tr></thead><tbody id="fehler"></tbody></table></div>
<footer>Die Vergleichsquellen messen historische westdeutsche Verdienste und US-Grundlöhne. Die Szenarien zeigen Modellannahmen für Deutschland. Für die zwölf Monate später simulierten Eurobeträge fehlt ein direkter empirischer Vergleich.
<p><a href="../../../pilot/pruefungen/lohnmodell/Starrheit.md">Bericht mit Quellen und Methode</a></p></footer></main>
<script>
const daten=DATEN, id=k=>document.getElementById(k), w=id("wahl");
const zahl=(x,n=2)=>x.toLocaleString("de-DE",{minimumFractionDigits:n,maximumFractionDigits:n});
const euro=x=>zahl(x)+" €";
for(const [k,d] of Object.entries(daten))w.add(new Option(d.name,k));
function balken(label,v){
 const namen=["gesunken","gleich","gestiegen"],klassen=["minus","null","plus"];
 return '<figure>'+label+'<div class="bar">'+v.map(x=>'<i style="width:'+x+'%"></i>').join("")+'</div><figcaption>'+
 v.map((x,i)=>'<b class="'+klassen[i]+'"></b>'+zahl(x,1)+' % '+namen[i]).join(' · ')+'</figcaption></figure>';
}
function anzeigen(){
 const d=daten[w.value], alt=daten.N;
 id("summe").innerHTML=d.jahre.map((j,i)=>'<div>'+["Einführung 2015","Erhöhung 2022"][i]+'<strong>+'+
 euro(j.euro[3])+'</strong>N.1 &nbsp;+'+euro(alt.jahre[i].euro[3])+'</div>').join("");
 id("balken").innerHTML=d.jahre.map((j,i)=>balken(["Oktober 2013 bis Oktober 2014","Juli 2022 bis Juli 2023"][i],j.anteile)).join("");
 id("hinweis").textContent="Innerhalb von ±2,5 % einschließlich Null liegen "+zahl(d.jahre[0].nahe,1)+" % im ersten und "+zahl(d.jahre[1].nahe,1)+" % im zweiten Zeitraum.";
 id("gruppen").innerHTML=["Minijob","Teilzeit","Vollzeit","Alle"].map((a,i)=>
 '<tr><th>'+a+'</th>'+[alt.jahre[0],d.jahre[0],alt.jahre[1],d.jahre[1]].map(j=>'<td>'+euro(j.euro[i])+'</td>').join("")+'</tr>').join("");
 id("fehler").innerHTML=["Wellen 2015 und 2016","Oktober bis Dezember 2022"].map((a,i)=>
 '<tr><th>'+a+'</th><td>'+zahl(alt.jahre[i].fehler,3)+'</td><td>'+zahl(d.jahre[i].fehler,3)+'</td></tr>').join("");
}
w.onchange=anzeigen;anzeigen();
</script></html>"""


def seite(d):
    daten = {}
    namen = dict(d["plan"]["varianten"],fix="O.1 mit Stundenfaktoren aus N.1",N="N.1 bisherige Verteilung")
    for k,name in namen.items():
        jahre = []
        for y in ("2015","2022"):
            z = d[y]
            t = z["mittel"][k]["t12"]
            r = z["vergleich"][k]["verbleib0"]
            jahre.append(dict(euro=[t[a]["euro"] for a in ("kurz","teil","voll","alle")],
                              anteile=[r[a] for a in ("minus","null","plus")],nahe=r["nahe"],fehler=z["mae"][k]))
        daten[k] = dict(name=name,jahre=jahre)
    return SEITE.replace("DATEN",json.dumps(daten,allow_nan=False,ensure_ascii=False).replace("<",r"\u003c"))


if __name__=="__main__":
    ZIEL.with_name("Starrheit.html").write_text(seite(json.loads(ZIEL.read_bytes())),encoding="utf-8")
