const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try {
 const tab=await browser.newPage({offline:true});
 const errors=[];
 tab.on('pageerror',e=>errors.push(String(e)));
 const file=path.resolve(__dirname,'..','Deutschland-durchgerechnet');
 await tab.goto(pathToFileURL(file+'.html').href);
 await tab.evaluate(()=>document.fonts.ready);
 for(const width of [320,375,740,800,1280]){
  await tab.setViewportSize({width,height:900});
  const bad=await tab.evaluate(()=>[...document.querySelectorAll('section')].filter(s=>s.scrollWidth>s.clientWidth+1).map(s=>s.id));
  assert.deepEqual(bad, [], 'Überbreite bei '+width+' px in '+bad);
 }
 await tab.locator('#e5 input').press('Home');
 assert.match(await tab.locator('#e5 output').textContent(),/225/);
 await tab.locator('#e6 input').press('ArrowRight');
 assert.match(await tab.locator('#e6 output').textContent(),/fehlen 0/);
 assert.deepEqual(errors,[]);
 await tab.emulateMedia({media:'print'});
 const gaps=await tab.evaluate(()=>[...document.querySelectorAll('section')].map(s=>[s.id,Math.round(s.querySelector('footer').getBoundingClientRect().top-s.querySelector('.body').getBoundingClientRect().bottom)]));
 const collisions=gaps.filter(([,gap])=>gap<10);
 assert.deepEqual(collisions, [], 'Zu wenig Platz vor der Fußzeile. '+JSON.stringify(collisions));
 console.log('Seiten',gaps.length,'Kleinster Abstand in px',Math.min(...gaps.map(([,gap])=>gap)));
 assert.equal(gaps.length,46);
 await tab.pdf({path:file+'.pdf',printBackground:true,preferCSSPageSize:true,tagged:true,outline:true});
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
