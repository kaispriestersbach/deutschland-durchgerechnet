// Offline-Probe mit konstruierten Summen in einem eigenen temporären Verzeichnis.
const {chromium}=require('../c3/node_modules/playwright-core')
const assert=require('node:assert/strict')
const fs=require('node:fs')
const os=require('node:os')
const path=require('node:path')
const {pathToFileURL}=require('node:url')
const {execFileSync}=require('node:child_process')
const ordner=fs.mkdtempSync(path.join(os.tmpdir(),'dd-d1-'))
const datei=name=>path.join(ordner,name)
const cli=(...args)=>execFileSync('python3',['-B',path.join(__dirname,'bogen.py'),...args],{encoding:'utf8'})
async function run(){
 const browser=await chromium.launch({channel:process.env.CHROME_CHANNEL||'chrome',headless:true})
 try{
  const page=await browser.newPage({offline:true})
  const fehler=[]
  page.on('pageerror',e=>fehler.push(String(e)))
  page.on('request',r=>{if(!r.url().startsWith('file:'))fehler.push(r.url())})
  const exportieren=async name=>{
   const [download]=await Promise.all([page.waitForEvent('download'),page.click('#export')])
   await download.saveAs(datei(name))
  }
  cli('--bogen',datei('runde.html'))
  await page.goto(pathToFileURL(datei('runde.html')).href)
  await page.addScriptTag({content:fs.readFileSync(require.resolve('../c3/node_modules/axe-core/axe.min.js'),'utf8')})
  assert.equal(await page.locator('article').count(),7)
  const pruefe=async()=>{
   const fehler=await page.evaluate(async()=>(await window.axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(v=>[v.id,v.nodes[0].target]))
   assert.deepEqual(fehler,[])
   assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('body,main,article,label,section,select,button')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>[e.tagName,e.id])),[])
  }
  for(const width of [320,390,768,1280]){
   await page.setViewportSize({width,height:990})
   await pruefe()
   if(process.env.DD_SCREEN && [320,1280].includes(width))await page.screenshot({path:path.join(process.env.DD_SCREEN,width+'.png')})
  }
  assert(await page.isDisabled('#export'))
  await page.fill('#monat','2027-01')
  for(const key of ['brutto','zeit','annahme','offen','eltern_kind','spanne','verfahren']){
   await page.selectOption('#'+key+'-richtig','4')
   await page.selectOption('#'+key+'-hilfe','1')
   await page.selectOption('#'+key+'-nacharbeit','nein')
  }
  await page.check('#neu');await page.check('#betreuung');await page.check('#geprueft')
  assert(await page.isEnabled('#export'))
  await exportieren('runde1.json')
  assert.match(cli('--uebernehmen',datei('runde1.json'),'--ziel',datei('serie1.json')),/zweite Runde ausstehend/)
  await page.selectOption('#brutto-falsch','1')
  assert(!await page.isChecked('#geprueft'))
  assert.match(await page.textContent('article:first-child .hinweis'),/Mehr als fünf/)
  cli('--bisher',datei('serie1.json'),'--bogen',datei('runde2.html'))
  await page.goto(pathToFileURL(datei('runde2.html')).href)
  await page.addScriptTag({content:fs.readFileSync(require.resolve('../c3/node_modules/axe-core/axe.min.js'),'utf8')})
  assert.equal(await page.inputValue('#brutto-richtig'),'0')
  await page.fill('#monat','2026-12')
  for(const key of ['brutto','zeit','annahme','offen','eltern_kind','spanne','verfahren']){
   await page.selectOption('#'+key+'-richtig',key==='spanne'?'3':'5')
   await page.selectOption('#'+key+'-nacharbeit','nein')
  }
  await page.selectOption('#spanne-falsch','1')
  await page.selectOption('#spanne-ausgelassen','1')
  await page.check('#neu');await page.check('#betreuung');await page.check('#geprueft')
  assert(await page.isDisabled('#export'))
  assert.match(await page.textContent('#rest'),/Monat/)
  await page.fill('#monat','2027-02')
  await page.check('#spanne-wahrscheinlichkeit');await page.check('#spanne-grenzen')
  assert.match(await page.textContent('article:nth-child(6) .hinweis'),/höchstens/)
  await page.uncheck('#spanne-grenzen')
  assert.match(await page.textContent('article:nth-child(6) .hinweis'),/Nacharbeit erforderlich/)
  await page.selectOption('#spanne-nacharbeit','ja')
  await page.locator('#geprueft').focus();await page.keyboard.press('Space')
  assert(await page.isEnabled('#export'))
  await pruefe()
  await exportieren('runde2.json')
  assert.match(cli('--bisher',datei('serie1.json'),'--uebernehmen',datei('runde2.json'),'--ziel',datei('serie2.json')),/Nacharbeit und Wiederholung/)
  const inhalt=JSON.parse(fs.readFileSync(datei('serie2.json')))
  assert.equal(inhalt.runden.length,2)
  assert.deepEqual(inhalt.runden[1].antworten.spanne.muster,['wahrscheinlichkeit'])
  assert.deepEqual(fehler,[])
  console.log('Offline-Test bestanden – vier Breiten, axe, zwei Runden, Nacharbeit und Export.')
 }finally{
  await browser.close()
  fs.rmSync(ordner,{recursive:true,force:true})
 }
}
run().catch(e=>{console.error(e);process.exitCode=1})
