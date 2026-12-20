const {chromium}=require('../c3/node_modules/playwright-core')
const assert=require('node:assert/strict')
const path=require('node:path')
const {pathToFileURL}=require('node:url')
const ziel=name=>path.resolve(__dirname,'../c3/build',name)
async function run(){
 const browser=await chromium.launch({channel:process.env.CHROME_CHANNEL||'chrome',headless:true})
 try{
  const page=await browser.newPage({offline:true})
  const fehler=[]
  page.on('pageerror',e=>fehler.push(String(e)))
  page.on('request',r=>{if(!r.url().startsWith('file:'))fehler.push(r.url())})
  await page.goto(pathToFileURL(path.resolve(__dirname,'vergabe.html')).href)
  await page.addScriptTag({path:require.resolve('../c3/node_modules/axe-core/axe.min.js')})
  const offen=()=>page.locator('.gruppe span').allTextContents()
  assert.deepEqual(await offen(),[0,8,4,4,4,4].map(n=>n+' offen'))
  assert.equal(await page.locator('i.ja').count(),36)
  await page.pdf({path:ziel('vergabe.pdf'),preferCSSPageSize:true,printBackground:true})
  for(const width of [320,390,768,1280]){
    await page.setViewportSize({width,height:1010})
    const bad=await page.evaluate(()=>[...document.querySelectorAll('body, select, article, .gruppe, .punkte, .einordnung')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>[e.tagName,e.id,e.clientWidth,e.scrollWidth]))
    assert.deepEqual(bad,[],'Überbreite '+width+' '+JSON.stringify(bad))
    const probs=await page.evaluate(async()=> (await window.axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(v=>[v.id,v.nodes[0].target]))
    assert.deepEqual(probs,[])
    if(width===1280||width===320)await page.screenshot({path:ziel('vergabe-'+width+'.png')})
  }
  await page.locator('#monat').focus()
  await page.keyboard.press('Tab')
  assert.equal(await page.evaluate(()=>document.activeElement.id),'tausch')
  await page.selectOption('#monat','Januar 2026')
  assert.equal(await page.locator('i.ja').count(),24)
  await page.selectOption('#monat','Juli 2026')
  await page.selectOption('#tausch','0')
  assert.deepEqual(await offen(),[0,10,0,10,0,10].map(n=>n+' offen'))
  const n=await page.evaluate(()=>{
    let count=0
    for(const monat of [0,4])for(const tausch of [0,1,3,10])for(let s=0;s<100;s++){
      document.querySelector('#monat').selectedIndex=monat
      document.querySelector('#tausch').value=tausch
      document.querySelector('#los').value=s
      document.querySelector('form').dispatchEvent(new Event('change'))
      const karten=[...document.querySelectorAll('article')]
      if(karten.length!==3)throw new Error('Drei Regeln erwartet')
      for(const a of karten){
        const n=a.querySelectorAll('.ja').length
        const offen=a.querySelectorAll('i:not(.ja)').length
        const stunden=(n-(monat?4:0))*5
        if(n+offen!==20||Number(a.querySelector('.zahl').textContent)!==offen||
           !a.querySelector('.zeile b').textContent.startsWith(stunden+' ')||
           a.querySelectorAll('.punkte')[1].querySelectorAll('.ja').length>tausch||
           n>Math.min(monat?12:8,10+tausch)) throw new Error('Belegung')
        count++
      }
    }
    return count
  })
  assert.equal(n,2400)
  assert.deepEqual(fehler,[])
  console.log('2.400 Vergaben, vier Breiten, Tastatur, axe und Druck bestanden')
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
