"""Offline-Vergleich der Q.4-Monatsprofile aus Stufen.json."""
import json

from .stufenlauf import ZIEL

SEITE = """<!doctype html>
<html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Q.4 · Mindestlohn und Arbeitszeit</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:32px 4%;max-width:1220px;background:#f3f5f2;color:#182f39;font:16px/1.45 system-ui,sans-serif}
h1,h2,p{margin:0 0 .65rem}h1{font-size:clamp(25px,4vw,36px);line-height:1.2}
header{max-width:850px;margin-bottom:24px}b{color:#155d5c}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(400px,100%),1fr));gap:18px}
article{background:white;border:1px solid #d5dfdf;border-radius:12px;padding:4%}
label{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin:15px 0}
input{accent-color:#145c63;width:min(380px,100%)}svg{width:100%;display:block}
text{font:13px system-ui;fill:#41505b}table{width:100%;border-collapse:collapse;font-size:clamp(12px,1.3vw,15px);font-variant-numeric:tabular-nums}
td,th{padding:7px 3px;text-align:right;border-top:1px solid #e4e6e9}th:first-child,td:first-child{text-align:left}
small{display:block;color:#445868;margin:12px 0}footer{margin-top:20px;max-width:910px}
</style>
<header><b>Deutschland durchgerechnet · Entwicklungsrechnung Q.4</b>
<h1>Wie schnell sinkt die Arbeitszeit?</h1>
<p>Die vier Kurven verteilen denselben Kürzungsbedarf unterschiedlich schnell. Sie zeigen den mittleren Unterschied im monatlichen Hauptjobbrutto gegenüber dem Verlauf ohne Reform, in Euro pro Ausgangsperson.</p>
<label>Monat auswählen <input type="range" min="0" max="12" value="12" id="zeit"><strong id="anzeige"></strong></label></header>
<section><article id="j2015"></article><article id="j2022"></article></section>
<footer><p><b>Warum die Kurven auseinanderlaufen</b></p>
<p>Im Modell beginnen 2015 viele Anpassungen erst im Laufe des Jahres. Im Oktober 2022 beginnen bereits rund 90 % aller Pläne des Beobachtungsfensters. Bei einem Wechsel können offene Schritte entfallen. Die Umsetzung dauert jeweils ab der ersten wirksamen Lohnanhebung im Job.</p>
<small>720 synthetische Ausgangspersonen je Reform, acht Zufallsfolgen. Ohne Hauptjob zählt das Brutto mit null. 2022 umfasst das Paket die Minijobgrenze von 520 €. Die Zeilen zeigen Euro, die Differenz der bezahlten Monatsstunden und die Zahl der noch offenen Pläne über alle 5.760 Verläufe. Die vier Dauern sind Annahmen. Die gewählten Beispiele enthalten kein zusätzliches Ausfallrisiko. Andere Annahmen führen auch zu negativen Mittelwerten.</small></footer>
<script>
const daten=DATEN, farben=["#0c625d","#2b63bd","#97519e","#b6500b"];
const zahl=x=>x.toLocaleString("de-DE",{minimumFractionDigits:2,maximumFractionDigits:2,signDisplay:"exceptZero"});
const X=t=>38+34*t, Y=e=>219-5*e;
function zeichnen(){
 const t=Number(document.getElementById("zeit").value);
 document.getElementById("anzeige").textContent=t?"T+"+t:"Reformmonat";
 for(const [jahr,kurven] of Object.entries(daten)){
  const datum=new Date(Number(jahr),(jahr==="2015"?0:9)+t,1).toLocaleDateString("de-DE",{month:"long",year:"numeric"});
  let bild="",zeilen="";
  for(let n=0;n<=40;n+=10)bild+='<path stroke="#dce3e5" d="M38 '+Y(n)+'h408"/><text x="29" text-anchor="end" y="'+(Y(n)+4)+'">'+n+'</text>';
  for(let n=0;n<=12;n+=3)bild+='<text x="'+X(n)+'" y="240" text-anchor="middle">'+(n?"T+"+n:"T")+'</text>';
  bild+='<path stroke="#62696b" stroke-dasharray="3 3" d="M'+X(t)+' 15v204"/>';
  Object.entries(kurven).forEach(([k,a],i)=>{
   const p=a[t],farbe=farben[i];
   bild+='<polyline stroke="'+farbe+'" stroke-width="2.7" fill="none" points="'+a.map(r=>X(r.t)+","+Y(r.euro)).join(" ")+'"/>';
   bild+='<circle cx="'+X(t)+'" cy="'+Y(p.euro)+'" r="4" fill="'+farbe+'"/>';
   zeilen+='<tr><th style="color:'+farbe+'">'+(k==="1"?"Sofort":k+" Monate")+'</th><td>'+zahl(p.euro)+'</td><td>'+zahl(p.stunden)+'</td><td>'+p.offen+'</td></tr>';
  });
  document.getElementById("j"+jahr).innerHTML='<h2>'+(jahr==="2015"?"2015 · 8,50 €":"2022 · 12 € und 520 €")+'</h2><svg role="img" aria-label="Monatsbrutto in Euro, vier Zeitprofile" viewBox="0 0 472 250">'+bild+'</svg><small>'+datum+'</small><table><thead><tr><th>Umsetzung</th><th>Brutto €</th><th>Stunden</th><th>Offen</th></tr></thead><tbody>'+zeilen+'</tbody></table>';
 }
}
document.getElementById("zeit").addEventListener("input",zeichnen);
zeichnen();
</script></html>
"""


def main():
    d = json.loads(ZIEL.read_bytes())
    kurven = {jahr:{k:r["monate"] for k,r in j["beispiele"].items() if k.isdigit()}
              for jahr,j in d["jahre"].items()}
    ZIEL.with_suffix(".html").write_text(SEITE.replace("DATEN",json.dumps(kurven)),encoding="utf-8")


if __name__ == "__main__":
    main()
