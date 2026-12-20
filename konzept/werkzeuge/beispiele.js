'use strict';
for (const table of document.querySelectorAll('table')){
 const labels=Array.from(table.querySelectorAll('th'),th=>th.textContent);
 for(const row of table.tBodies[0].rows) Array.from(row.cells).forEach((td,i)=>td.dataset.caption=labels[i]);
}
const reader=document.querySelector('.reader');
const menu=reader.querySelector('details');
const chapters=Array.from(menu.querySelectorAll('a'));
const sections=Array.from(document.querySelectorAll('main section'));
const positionLabel=document.getElementById('position');
let current=-1;
function updatePosition(){
 const threshold=reader.getBoundingClientRect().bottom+24;
 const next=sections.findIndex(section=>section.getBoundingClientRect().bottom>threshold);
 const index=next<0 ? sections.length-1 : next;
 if(index===current)return;
 if(current>=0)chapters[current].removeAttribute('aria-current');
 chapters[index].setAttribute('aria-current','location');
 positionLabel.textContent=String(index+1).padStart(2,'0')+' / '+sections.length;
 current=index;
}
updatePosition();
window.addEventListener('scroll',updatePosition,{passive:true});
window.addEventListener('resize',updatePosition);
menu.addEventListener('toggle',()=>{
 if(menu.open){
  reader.scrollIntoView({block:'start'});
  const list=menu.querySelector('div');
  list.scrollTop=chapters[current].offsetTop-list.clientHeight/3;
 }
});
document.addEventListener('click',event=>{
 if(!menu.contains(event.target)||event.target.closest('a'))menu.open=false;
});
document.addEventListener('keydown',event=>{
 if(event.key==='Escape'&&menu.open){
  menu.open=false;
  menu.querySelector('summary').focus();
 }
});
for(const row of document.querySelectorAll('.p1 tbody tr')){
 const link=document.createElement('a');
 link.href='#s'+parseInt(row.cells[1].textContent,10);
 link.textContent=row.cells[0].textContent;
 row.cells[0].replaceChildren(link);
}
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
