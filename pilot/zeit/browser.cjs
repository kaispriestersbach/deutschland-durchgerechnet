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
  await page.goto(pathToFileURL(path.resolve(__dirname,'zeit.html')).href)
  await page.addScriptTag({path:require.resolve('../c3/node_modules/axe-core/axe.min.js')})
  const checks=[
   ['basis','03:00','01:00','04:00','09:00'],
   ['wechsel','04:00','00:00','03:00','10:00'],
   ['kita','03:00','00:00','04:00','10:00']
  ]
  await page.locator('input:checked').focus()
  for(const [key,a,b,x,y] of checks){
   const fall=page.locator('section[data-fall]:visible')
   assert.equal(await fall.getAttribute('data-fall'),key)
   assert.equal(await page.locator('.ergebnis:visible').getAttribute('data-fall'),key)
   assert.deepEqual(await fall.locator('tbody tr:nth-child(3) td').allTextContents(),[a,b])
   assert.deepEqual(await fall.locator('tbody tr:nth-child(5) td').allTextContents(),[x,y])
   assert.deepEqual(await fall.locator('tfoot td').allTextContents(),['24:00','24:00'])
   assert.equal(await fall.locator('.neben').count(),1)
   await page.pdf({path:ziel('zeit-'+key+'.pdf'),preferCSSPageSize:true,printBackground:true})
   assert.equal(await page.locator('details[open]').count(),0)
   await fall.locator('summary').click()
   for(const width of [320,390,768,1280]){
    await page.setViewportSize({width,height:1010})
    await page.evaluate(()=>window.scrollTo(0,0))
    const bad=await page.evaluate(()=>[...document.querySelectorAll('body, fieldset, label, table, .spur, .kontext')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>[e.tagName,e.id,e.clientWidth,e.scrollWidth]))
    assert.deepEqual(bad,[],'Überbreite '+width+' '+JSON.stringify(bad))
    const probs=await page.evaluate(async()=> (await window.axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(v=>[v.id,v.nodes[0].target]))
    assert.deepEqual(probs,[])
    if(key==='wechsel'&&(width===1280||width===320))await page.screenshot({path:ziel('zeit-'+width+'.png')})
   }
   await fall.locator('summary').click()
   await page.locator('input:checked').focus()
   await page.keyboard.press('ArrowRight')
  }
  assert.equal(await page.locator('input:checked').inputValue(),'basis')
  assert.deepEqual(fehler,[])
  console.log('Zeitkonten, Wechsel, Hilfezeiten, Ausdruck und vier Breiten mit axe bestanden')
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
