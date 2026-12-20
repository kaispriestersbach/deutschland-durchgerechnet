const $=id=>document.getElementById(id)
const articles=[...document.querySelectorAll('article')]
const all=[...document.querySelectorAll('article details')]
function filter(){
 const p=$('programm').value,t=$('thema').value
 let count=0,teil=0,offen=0
 for (const a of articles){
  a.hidden=(p!=='' && a.dataset.partei!==p)||(t!=='' && a.dataset.thema!==t)
  if(!a.hidden){
   count++
   if(a.dataset.umfang==='teilweise berechenbar')teil++
   if(a.dataset.umfang==='offen')offen++
  }
 }
 $('hinweis').textContent=count+' von 21 Feldern sichtbar · '+(count-teil-offen)+' vollständig berechenbar · '+teil+' teilweise berechenbar · '+offen+' offen. Keine Freigabe für Wirkungsrechnungen.'
 $('leer').hidden=count>0
}
function details(open){
 for(const d of all)if(!d.closest('article').hidden)d.open=open
}
$('programm').onchange=filter
$('thema').onchange=filter
$('reset').onclick=()=>{
 $('programm').value=''
 $('thema').value=''
 filter()
 details(false)
 document.querySelector('.beispiel').open=false
}
$('mehr').onclick=()=>details(true)
$('weniger').onclick=()=>details(false)
$('druck').onclick=()=>window.print()
let saved
window.addEventListener('beforeprint',()=>{if(!saved)saved=all.map(d=>d.open);details(true)})
window.addEventListener('afterprint',()=>{if(saved)all.forEach((d,i)=>d.open=saved[i]);saved=null})
filter()
$('filter').hidden=false
