"""Eigenständige Offline-Ansicht für das Raster der Zwischenbilanz."""
import json
from pathlib import Path

ZIEL = Path(__file__).resolve().parents[3] / "output/forschung/lohnkern/Robustheit.json"

HTML = """<!doctype html>
<html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mindestlohn · Sensitivitätsanalyse</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:4vw;max-width:1160px;font:17px/1.5 system-ui;color:#172c3c;background:#f8f7f2}
header{border-top:5px solid #163648;padding-top:1rem}h1{font:600 clamp(2rem,4vw,3rem)/1.1 Georgia;margin:12px 0}
h2{font-size:1.13rem}p{max-width:83ch}small{font-size:.87rem}
form{display:grid;grid-template-columns:repeat(auto-fit,minmax(202px,1fr));gap:12px}
select,button{width:100%;padding:9px;border:1px solid #91a1aa;color:inherit;background:white;font:inherit;border-radius:4px}
label,button{font-size:.93rem;font-weight:600}button{background:#173449;color:white;align-self:end;cursor:pointer}
section{margin-top:24px;padding:1.2rem;background:white;border:1px solid #dadbd8;border-radius:6px}
.pos{color:#00695d}.neg{color:#a53616}strong{font-variant-numeric:tabular-nums}
svg{display:block;width:100%;height:100px;margin:12px 0}table{border-collapse:collapse;width:100%;font-size:1rem}
th,td{text-align:right;border-top:1px solid #dfe4e5;padding:.5rem;font-variant-numeric:tabular-nums}
th:first-child{text-align:left}section>h2{margin:0}summary{cursor:pointer;padding:12px 0}
.scroll{overflow:auto}footer{margin-top:20px;font-size:.92rem}
</style>
<header><small>DEUTSCHLAND DURCHGERECHNET　/　23.12.2026</small>
<h1>Wann kippt das Ergebnis?</h1>
<p>Differenz des monatlichen Hauptjobbruttos mit und ohne Reform nach zwölf Monaten. Jede Variante mittelt acht Läufe derselben 720 synthetischen Personen. Wer dann keinen Hauptjob hat, zählt mit null Euro.</p>
<p><b>Modellversuch.</b> Alle Varianten zählen gleich. Die Anteile sind keine Wahrscheinlichkeiten für Deutschland.</p></header>
<form id="filter"></form><main id="result" aria-live="polite"></main>
<footer><b>Lesehilfe</b>　Jeder Strich entspricht einer Kombination, sortiert von niedrig nach hoch.
Orange liegt unter null, Grün darüber. Beide Diagramme nutzen dieselbe Skala.
Die Spalte „Starts“ zeigt die kleinsten und größten Gruppenmittel über alle gewählten Kombinationen und Zufallsfolgen.
Die Sonderfälle mit dem einfachen Stundenfaktor aus dem Bericht liegen außerhalb dieses Rasters.
<p>Q.2 verwendet die aktuelle Lohnklasse, Q.3 zusätzlich die Lohnvorgeschichte. Der Ausfall ist eine einmalige Belastungsprobe für alle Beschäftigungsformen. Bei Fortschreibung gehen angehobener Lohn und veränderte Stunden in die nächste Monatsrechnung ein.
Bei der Einmalregel wird dann je Betriebsphase nur die erste elastische Kürzung zugelassen. Die Minijobbegrenzung gilt separat. Die Angebotsprobe verwendet bereits bei der regulären Stellenbildung 520 €.</p></footer>
<script>
const data=DATEN;
const opts=[
 ['Lohnverlauf','Q.2','Q.3'],['Anhebung','Modelltempo','Sofort'],
 ['Stundenfaktor','Halb','Doppelt'],['Minijobdeckel','Aus','Ein'],
 ['Zusatzwechsel','Aus','Ein'],['Ausfall','Kein Zusatz','3,2 %'],
 ['Fortschreibung','Aus','Ein']];
const form=document.getElementById('filter');
function select([label,...list],id){
 return '<label>'+label+'<select id="'+id+'">'+list.map(x=>'<option>'+x+'</option>').join('')+'</select></label>'
}
form.innerHTML=select(['Rechnung 2015','Hauptraster','Einmalregel'],'j15')+
 select(['Rechnung 2022','Paket 520 €','Nur Lohn 450 €','Paket · Einmalregel','Paket · Angebot 520 €'],'j22')+
 opts.map(([s,...o],i)=>select([s,'Beide',...o],'f'+i)).join('')+'<button type="reset">Alle anzeigen</button>';
const index=id=>document.getElementById(id).selectedIndex;
const euro=v=>v.toLocaleString('de-DE',{minimumFractionDigits:2,maximumFractionDigits:2,signDisplay:'exceptZero'})+' €';
function panel(name,arr,mask){
 const rows=arr.filter((r,i)=>mask.every((m,j)=>m<0||((i>>(6-j))&1)===m));
 const v=rows.map(r=>r[0][0]).sort((a,b)=>a-b);
 const scale=92/110;
 const bars=v.map((x,i)=>'<rect x="'+(i*1000/v.length)+'" y="'+(92-Math.max(0,x)*scale)+'" width="'+(945/v.length)+'" height="'+Math.max(.5,Math.abs(x)*scale)+'" fill="'+(x<0?'#b54622':'#00796b')+'"><title>'+euro(x)+'</title></rect>').join('');
 const table=['Alle','Vollzeit','Teilzeit','Minijob'].map((s,k)=>{
  const vs=rows.map(r=>r[k][0]), starts=rows.flatMap(r=>r[k].slice(1));
  return '<tr><th scope="row">'+s+'</th><td>'+euro(Math.min(...vs))+'</td><td>'+euro(Math.max(...vs))+'</td><td>'+vs.filter(x=>x<0).length+'</td><td>'+euro(Math.min(...starts))+' bis '+euro(Math.max(...starts))+'</td></tr>'
 }).join('');
 return '<section><h2>'+name+'　·　'+v.length+(v.length===1?' Variante':' Varianten')+'</h2><strong class="'+(v[0]<0?"neg":"pos")+'">'+euro(v[0])+'</strong> bis <strong class="'+(v[v.length-1]<0?"neg":"pos")+'">'+euro(v[v.length-1])+'</strong>　·　'+v.filter(x=>x<0).length+' negativ'+
 '<svg aria-hidden="true" viewBox="0 0 1000 184" preserveAspectRatio="none">'+bars+'<path stroke="#333" d="M0 92H1000"/></svg><div class="scroll"><table><thead><tr><th>Ausgangsform</th><th>Minimum</th><th>Maximum</th><th>Negativ</th><th>Starts</th></tr></thead><tbody>'+table+'</tbody></table></div></section>'
}
function draw(){
 const mask=opts.map((_,i)=>index('f'+i)-1);
 document.getElementById('result').innerHTML=panel('Einführung 2015',data[0][index('j15')],mask)+panel('Oktober 2022',data[1][index('j22')],mask)
}
form.onchange=draw;form.onreset=()=>setTimeout(draw,0);draw();
</script></html>"""


def main():
    jahre = json.loads(ZIEL.read_bytes())["jahre"]
    a, b = jahre["2015"], jahre["2022"]

    def feld(f):
        return [[[r[g]["mittel"], *r[g]["starts"]] for g in ("alle","voll","teil","mini")]
                for r in f["zellen"]]

    daten = [[feld(a["raster"]["45000"]), feld(a["folge"]["einmal"])],
             [feld(b["raster"]["52000"]), feld(b["raster"]["45000"]),
              feld(b["folge"]["einmal"]), feld(b["folge"]["neue_grenze"])]]
    ZIEL.with_suffix(".html").write_text(HTML.replace("DATEN", json.dumps(daten)), encoding="utf-8")


if __name__ == "__main__":
    main()
