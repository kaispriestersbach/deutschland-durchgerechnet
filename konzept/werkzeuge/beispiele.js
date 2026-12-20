'use strict';
for (const table of document.querySelectorAll('table')){
 const labels=Array.from(table.querySelectorAll('th'),th=>th.textContent);
 for(const row of table.tBodies[0].rows) Array.from(row.cells).forEach((td,i)=>td.dataset.caption=labels[i]);
}
const menu=document.querySelector('nav details');
menu.addEventListener('click',e=>{if(e.target.closest('a'))menu.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape')menu.open=false});
function slider(id,label,min,max,value,describe){
 const node=document.getElementById(id);
 node.innerHTML='<label>'+label+'<input type="range" min="'+min+'" max="'+max+'" value="'+value+'"></label><output aria-live="polite"></output>';
 const input=node.querySelector('input');
 const update=()=>{node.querySelector('output').value=describe(+input.value)};
 input.oninput=update;update();
}
slider('e5','Selbst testen · Bezahlte Monatsstunden bei 15 Euro',75,125,100,h=>h+' Stunden ergeben '+(h*15).toLocaleString('de-DE')+' € brutto. Änderung zum Ausgangsfall '+(h*15-1350).toLocaleString('de-DE',{signDisplay:'exceptZero'})+' €.');
slider('e6','Selbst testen · Öffnungsbeginn bei sieben Stunden Betreuung an fünf Tagen',6,10,7,x=>{
 const covered=5*(7-Math.abs(8-x));
 return 'Geöffnet von '+x+' bis '+(x+7)+' Uhr. Von 35 Stunden passen '+covered+' zum Bedarf. Es fehlen '+(35-covered)+' Stunden pro Woche.';
});
