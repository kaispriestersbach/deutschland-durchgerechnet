"""Lokale HTML-Auswertung mit eingebetteten, aggregierten Zahlen aus M.1."""
import json
from .mobilitaet import ZIEL

SEITE = """<!doctype html>
<html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vom Niedriglohn zum höheren Lohn · M.1</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f3f1ea;color:#13363b;font:17px/1.53 system-ui,sans-serif}
main{width:min(980px,96%);margin:2rem auto 5rem}header,section{background:white;border:1px solid #d5e0dc;border-radius:16px;padding:clamp(16px,4vw,36px);margin-bottom:14px}
h1,h2{line-height:1.13;text-wrap:balance;letter-spacing:-.03em}h1{font-size:clamp(34px,5vw,53px);margin:18px 0}
h2{font-size:clamp(24px,3vw,32px);margin:0 0 16px}p{max-width:84ch}a{color:#006958}small{font-size:14px}
header{background:#103d42;color:white}header small{color:#a7e6d3;font-weight:650}header p{color:#dcece7}
.ctrl{display:flex;flex-wrap:wrap;gap:14px}label,select{font:inherit;font-size:16px;max-width:100%}select{display:block;color:#093e43;background:#e1f3eb;border:0;border-radius:6px;padding:.6em;margin-top:5px}
.scroll{overflow:auto}table{width:100%;border-collapse:collapse;font-size:16px;font-variant-numeric:tabular-nums}
td,th{padding:.68em .7em;border-bottom:1px solid #d8e3df;text-align:right;white-space:nowrap}th:first-child{text-align:left}
thead{background:#e8f1ee}tr.wahl{background:#d6f1e6}#effekt{display:flex;gap:14px;flex-wrap:wrap;margin-top:24px}
#effekt div{flex:1;background:#205259;border-radius:8px;padding:14px;min-width:145px}#effekt b{color:#a7f1cf;font-size:29px;display:block;white-space:nowrap}
.linie{display:grid;grid-template-columns:8em 1fr 5em;gap:.7em;margin:12px 0;align-items:center;font-size:16px}
.linie strong{text-align:right;font-variant-numeric:tabular-nums}.linie div{background:#ecf0ee;border-radius:5px;overflow:hidden}.linie i{display:block;height:1.55em;background:#108274}
.linie i.alt{background:#b26c32}.linie i.ziel{background:#5075a2}.notiz{background:#faf1df;padding:14px;border-radius:8px}
@media(max-width:600px){body{font-size:15px}table{font-size:14px}.linie{font-size:14px;grid-template-columns:5em 1fr 4.5em}#effekt div{min-width:120px}#effekt b{font-size:23px}}
</style>
<main><header><small>DEUTSCHLAND DURCHGERECHNET · ENTWICKLUNGSRECHNUNG M.1</small>
<h1>Wer schafft den Sprung über die Lohngrenze?</h1>
<p>Wie sich der Aufstieg ohne Reform auf das zusätzliche Monatsbrutto durch den Mindestlohn auswirkt. Die Berechnung verwendet 720 synthetische Ausgangsfälle unter der jeweiligen Schwelle.</p>
<div class="ctrl"><label>Rechenvariante<select id="regel">
<option value="M">Beide Ausgangsgruppen</option><option selected value="dauer">Mit Lohnvorgeschichte</option>
<option value="halb">Halbe Gewichtsanpassung</option><option value="unten">Nur untere Ausgangsgruppe</option>
<option value="fix">Feste Stundenfaktoren aus L.1</option><option value="L">Bisheriges Modell L.1</option>
</select></label><label>Reform<select id="jahr"><option value="2015">2015 · 8,50 €</option><option value="2022">2022 · 12 €</option></select></label></div>
<div aria-live="polite" id="effekt"></div><p id="hinweis"></p></header>
<section><h2>Wer steigt ohne Reform auf oder ab?</h2>
<div class="ctrl"><label>Abstand zum Start<select id="zeit"><option value="12">Ein Jahr</option><option id="zwei" value="24">Zwei Jahre</option></select></label>
<label>Ausgangsgruppe<select id="band"><option value="0">Unter der Schwelle</option><option value="1">Direkt darüber</option></select></label></div>
<p id="frage"></p><div id="balken"></div><div class="scroll" id="matrix"></div>
<p id="quelle" class="notiz"></p></section>
<section><h2>Wie viele bleiben durchgehend unter der Schwelle?</h2><p>Hier zählen alle 720 ursprünglich Niedrigbezahlten, einschließlich der Personen ohne Job am Ende. Die Zeilen trennen durchgehenden Verbleib und Rückkehr. Die Dauer ist eine Modellgröße.</p>
<div class="scroll" id="dauer"></div></section>
<section><h2>Monatliches Plus nach Ausgangsjob</h2><p>Brutto im Hauptjob mit Reform abzüglich Brutto ohne Reform, zwölf Monate nach Inkrafttreten. Mittel über beide Lohnprofile. Der Abstand zum Start oben betrifft nur die Lohnmobilität.</p>
<div class="scroll" id="jobs"></div>
<p>Die Übertragung auf 2022 ist besonders unsicher. Bei identischen Gewichten ändern sich die Aufstiegschancen durch die engeren Lohnbänder.</p>
<a href="https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=146">Bonin et al., Tabellen 8.9 und 8.10</a> · <a href="Ergebnisse.json">Daten</a> · <a href="../../../pilot/pruefungen/lohnmodell/Mobilitaet.md">Forschungsbericht</a></section></main>
<script>
const d=DATEN;
const el=id=>document.getElementById(id),fmt=(x,u=' %')=>x.toLocaleString('de-DE',{minimumFractionDigits:2,maximumFractionDigits:2})+u;
const tab=(head,rows)=>'<table><thead><tr>'+head.map(c=>'<th>'+c+'</th>').join('')+'</tr></thead><tbody>'+rows.map(([name,werte])=>'<tr class="'+(name==='Auswahl'?'wahl':'')+'"><th>'+name+'</th>'+werte.map(c=>'<td>'+c+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
function zeichnen(){
 const y=el('jahr').value,k=el('regel').value,i=+el('band').value,frueh=y==='2015',z=d[y],b=z[k];
 el('zwei').disabled=!frueh;if(!frueh)el('zeit').value='12';
 const t=el('zeit').value,r=b.m[t],l=z.L.m[t],bereich=frueh?['Unter 8,50 €','8,50 bis <10 €','Ab 10 €']:['Unter 12 €','12 bis <13 €','Ab 13 €'];
 el('effekt').innerHTML=[['Ohne Reform',b.e.alle.ohne_reform],['Mit Reform',b.e.alle.mit_reform],['Bruttoeffekt',b.e.alle.euro]].map(([name,x])=>'<div>'+name+'<b>'+fmt(x,' €')+'</b></div>').join('');
 el('hinweis').textContent=(frueh?'Januar 2016':'Oktober 2023')+' · Monatlicher Durchschnitt pro Person, einschließlich Abgängen.';
 el('frage').textContent=(i?'Anteil unter der Schwelle nach einem Abstieg':'Anteil mit mindestens dem neuen Mindestlohn')+' unter den am Ende Beschäftigten in der gewählten Ausgangsgruppe. Die Tabelle zeigt alle Zielgruppen.';
 const rows=[['L.1',l.bedingt[i],'alt'],['Auswahl',r.bedingt[i],'']];
 if(frueh)rows.unshift(['SOEP',d.ziel[t][i].map(x=>100*x),'ziel']);
 el('balken').innerHTML=rows.map(([n,v,c])=>{let x=i?v[0]:100-v[0];return '<div class="linie"><span>'+n+'</span><div><i class="'+c+'" style="width:'+x+'%"></i></div><strong>'+fmt(x)+'</strong></div>'}).join('');
 el('matrix').innerHTML=tab(['Ziel nach '+t+' Monaten',...bereich],rows.map(([n,v])=>[n,v.map(x=>fmt(x))]));
 el('quelle').textContent=frueh?(t==='12'?'SOEP 2013 bis 2014. Die beiden Jahreszeilen dienen als Lernziel für die neue Regel.':'SOEP 2012 bis 2014. Diese Werte wurden für die Variante mit Lohnvorgeschichte zusätzlich zur Kalibrierung eingesetzt. Die ältere Angebotsregel verwendet sie bereits teilweise.'):'Für 2022 liegt hier kein entsprechendes empirisches Jahresziel vor. Der Zeitraum reicht von Juli 2022 bis Juli 2023 ohne Oktoberreform.';
 const names={durch:'Durchgehend darunter',zurueck:'Wieder darunter nach höherem Lohn',luecke:'Wieder darunter nach Beschäftigungslücke',auf:'Am Ende mindestens an der Schwelle',aus:'Am Ende ohne Job'};
 el('dauer').innerHTML=tab(['Verlauf über '+t+' Monate','L.1','Auswahl'],Object.entries(names).map(([a,n])=>[n,[fmt(l.dauer[a]),fmt(r.dauer[a])]]));
 el('jobs').innerHTML=tab(['Ausgangsjob','L.1','Auswahl'],Object.entries({kurz:'Minijob',teil:'Teilzeit',voll:'Vollzeit',alle:'Alle'}).map(([a,n])=>[n,[fmt(z.L.e[a].euro,' €'),fmt(b.e[a].euro,' €')]]));
}
for(const id of ['jahr','band','regel','zeit'])el(id).onchange=zeichnen;
zeichnen();
</script></html>"""


if __name__=="__main__":
    d = json.loads(ZIEL.read_bytes())
    klein = {"ziel":{"12":d["zielmatrix"]["ein_jahr"],"24":d["zielmatrix"]["vorher"]}}
    for y in ("2015","2022"):
        z = d[y]
        klein[y] = {k:dict(m=v,e=z["mittel"][k]["t12"]) for k,v in z["mobilitaet"].items()}
    ZIEL.with_name("Mobilitaet.html").write_text(SEITE.replace("DATEN",json.dumps(klein,allow_nan=False)))
