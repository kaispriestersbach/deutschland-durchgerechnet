type Feld = 'brutto_cent' | 'differenz_cent' | 'offen_minuten' | 'passend_minuten' |
  'gewinn_minuten' | 'luecke_minuten' | 'hilfe_minuten' | 'entlastung_minuten'
type Paket = 'A' | 'B'
type Zeile = Record<Feld, number> & {
  paket: Paket | 'Basis', stunden: number, geschlossen: boolean, satz_cent: number, von: number, bis: number
}
type Beleg = {id:string, titel:string, status:string, quelle:string, url:string}
type Kennzahl = Beleg & {id:Feld, einheit:string, formel:string, massnahme:string}
type Daten = {
  fassung:string, kontext:Record<string,string>, basis:Zeile, varianten:Zeile[],
  kennzahlen:Kennzahl[], luecken:(Beleg & {grund:string, naechster_schritt:string})[],
  studien:(Beleg & {befund:string, grenze:string})[]
}
const el = (id:string) => document.getElementById(id)!
const d: Daten = JSON.parse(el('daten').textContent!)
const pakete: Paket[] = ['A','B']
const esc = (s:string) => s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const einheit = (k:Feld) => k.endsWith('_cent') ? '€' : 'h'
const anzeige = (r:Zeile,k:Feld) => r[k] / (einheit(k)==='€' ? 100 : 60)
const zahl = (r:Zeile,k:Feld) => {
  const x = anzeige(r,k)
  const vor = ['differenz_cent','gewinn_minuten','entlastung_minuten'].includes(k)
  return (vor && x>0?'+':'')+x.toLocaleString('de-DE').replace('-', '−')+' '+einheit(k)
}
function belegen(b:Beleg) {
  if(new URL(b.url).protocol!=='https:') throw new Error('Nicht unterstützte Quelle')
  return '<a href="'+esc(b.url)+'" target="_blank" rel="noopener noreferrer">'+esc(b.quelle)+' ↗</a>'
}
function option(p:Paket) {
  return `<article id="karte${p}"><h3><span>${p}</span>Kita von ${p==='A'?'7 bis 14':'8 bis 15'} Uhr</h3>
    <div class="zeitbild" aria-hidden="true"><div class="skala"><span>7 Uhr</span><span>8</span><span>13</span><span>14</span><span>15</span></div>
    <div class="band"></div></div><p class="tag">${p==='A'?'An Öffnungstagen passen 6 Stunden. Die letzte Stunde von 14 bis 15 Uhr fehlt.':'An Öffnungstagen deckt die Kita alle 7 benötigten Stunden ab.'}</p>
    <div class="wahl"><label>Arbeitsstunden im Monat <select id="zeit${p}" aria-label="Arbeitsstunden im Monat für Kita ${p}">${[85,90,95,100,110].map(x=>'<option'+(x===100?' selected':'')+'>'+x+'</option>').join('')}</select></label>
    <label><input id="zu${p}" type="checkbox" aria-label="Mittwoch geschlossen bei Kita ${p}"> Mittwoch geschlossen</label></div>
    <div id="aus${p}"></div></article>`
}
function auswahl(p:Paket) {
  const stunden = +(el('zeit'+p) as HTMLSelectElement).value
  const zu = (el('zu'+p) as HTMLInputElement).checked
  const r = d.varianten.find(v=>v.paket===p && v.stunden===stunden && v.geschlossen===zu)
  if(!r) throw new Error('Diese Kombination fehlt im Prüfbestand.')
  return r
}
function szenario(r:Zeile){
  return r.geschlossen || r.stunden!==100 ? 'Eigenes Szenario' : 'Vorgabe'
}
function bereich(b:Beleg,text:string,bereich:string){
  return `<details id="${bereich}-${esc(b.id)}"><summary>${esc(b.titel)} <small>${esc(b.status)}</small></summary><div>${text}<p>${belegen(b)}</p></div></details>`
}
el('pakete').innerHTML = pakete.map(option).join('')
el('formeln').innerHTML = d.kennzahlen.map(k=>bereich(k,
  '<p>'+esc(k.formel)+'</p><p>'+esc(k.massnahme)+'</p>','rechnung')).join('')
el('luecken').innerHTML = d.luecken.map(b=>bereich(b,
  '<p>'+esc(b.grund)+'</p><p>'+esc(b.naechster_schritt)+'</p>','luecke')).join('')
el('studien').innerHTML = d.studien.map(b=>bereich(b,
  '<p>'+esc(b.befund)+'</p><p>'+esc(b.grenze)+'</p>','studie')).join('')
function aktualisieren(){
  const [a,b] = [auswahl('A'),auswahl('B')]
  for (const r of [a,b]){
    el('aus'+r.paket).innerHTML = `<p class="wahlstand">${szenario(r)} · ${r.stunden} Stunden · ${r.geschlossen?'Mittwoch geschlossen':'fünf Öffnungstage'}</p>
    <div class="summen"><div><strong>${zahl(r,'differenz_cent')}</strong>Änderung brutto im Monat</div>
    <div><strong>${zahl(r,'entlastung_minuten')}</strong>Mögliche Entlastung der Verwandten pro Woche</div></div>`
  }
  el('zahlen').innerHTML = d.kennzahlen.map(k=>
    '<tr><th scope="row"><a href="#rechnung-'+k.id+'">'+esc(k.titel)+'</a><small>'+esc(k.status)+' · '+esc(k.einheit)+'</small></th>'+
    [d.basis,a,b].map(r=>'<td>'+zahl(r,k.id)+'</td>').join('')+'</tr>').join('')
  const eigen = [a,b].some(r=>szenario(r)==='Eigenes Szenario')
  el('info').textContent = (eigen?'Eigenes Szenario. ':'')+
    (a.geschlossen!==b.geschlossen || a.stunden!==b.stunden ?
      'Annahmen unterscheiden sich. Der Abstand lässt sich nicht allein mit der Lage der Öffnungszeiten erklären. ':
      'Beide Pakete haben dieselbe Arbeitszeit und dieselben Schließtage. ')+
    ([a,b].some(r=>r.entlastung_minuten<0)?'Ein Minus bei der Entlastung bedeutet zusätzliche Hilfe. ':'')
  el('info').insertAdjacentHTML('beforeend','<span class="sr">'+[a,b].map(r=>'Kita '+r.paket+' '+zahl(r,'differenz_cent')+' brutto im Monat und '+zahl(r,'entlastung_minuten')+' Entlastung je Woche.').join(' ')+'</span>')
}
el('zahlen').addEventListener('click',event=>{
  const a = (event.target as HTMLElement).closest('a')
  if(!a) return
  const ziel = el(a.hash.substring(1)) as HTMLDetailsElement
  event.preventDefault()
  ziel.open=true
  ziel.scrollIntoView({block:"start"})
  ziel.querySelector('summary')!.focus()
})
el('pakete').addEventListener('change',aktualisieren)
el('reset').onclick = () => {
  for(const p of pakete){
    (el('zeit'+p) as HTMLSelectElement).value='100'
    ;(el('zu'+p) as HTMLInputElement).checked=false
  }
  aktualisieren()
}
function csv(){
  const kontext = Object.entries(d.kontext)
  const zeilen:(string|number)[][]=[['Fassung', ...kontext.map(([k])=>k),
    'Paket','Einstellung','Arbeitsstunden_Monat','Euro_Stunde','Kita_von','Kita_bis','Mittwoch_geschlossen',
    'Kennung','Kennzahl','Status','Wert','Einheit','Formel_oder_Grund','Maßnahme_oder_Prüfschritt','Quelle','Link']]
  for(const r of [d.basis,...pakete.map(auswahl)]){
    const anfang = [d.fassung,...kontext.map(([,wert])=>wert),r.paket,szenario(r),r.stunden,
      (r.satz_cent/100).toFixed(2).replace('.',','),r.von,r.bis,r.geschlossen?'ja':'nein']
    for(const k of d.kennzahlen)
      zeilen.push([...anfang,k.id,k.titel,k.status,String(anzeige(r,k.id)).replace('.',','),k.einheit,k.formel,k.massnahme,k.quelle,k.url])
    for(const k of d.luecken)
      zeilen.push([...anfang,k.id,k.titel,k.status,'','',k.grund,k.naechster_schritt,k.quelle,k.url])
  }
  for(const b of d.studien)
    zeilen.push([d.fassung,...kontext.map(([,wert])=>wert),'Studie','','','','','','',b.id,b.titel,b.status,'','',b.befund,b.grenze,b.quelle,b.url])
  const text = zeilen.map(row=>row.map(x=>'"'+String(x).replaceAll('"','""')+'"').join(';')).join('\r\n')
  const link=document.createElement('a')
  link.download='lohn-und-kita.csv'
  link.href=URL.createObjectURL(new Blob(['\ufeff',text,'\r\n'],{type:'text/csv;charset=utf-8'}))
  link.click()
  setTimeout(()=>URL.revokeObjectURL(link.href),10000)
}
el('csv').onclick=csv
el('print').onclick=()=>window.print()
let vorher:HTMLDetailsElement[]=[]
window.addEventListener('beforeprint',()=>{
  vorher=[...document.querySelectorAll<HTMLDetailsElement>('details:not([open])')]
  vorher.forEach(d=>d.open=true)
})
window.addEventListener('afterprint',()=>vorher.forEach(d=>d.open=false))
aktualisieren()
