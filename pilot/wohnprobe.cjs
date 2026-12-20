const {chromium}=require('./c3/node_modules/playwright-core')
const {pathToFileURL}=require('node:url')
const path=require('node:path')
const assert=require('node:assert/strict')
async function run(){
 const browser=await chromium.launch({channel:'chrome',headless:true})
 try{
 const page=await browser.newPage({offline:true})
 await page.goto(pathToFileURL(path.resolve(__dirname,'wohnvergleich/vergleich.html')).href)
 await page.addScriptTag({path:require.resolve('./c3/node_modules/axe-core/axe.min.js')})
 for(let width of [320,390,768,1280]){
  await page.setViewportSize({width,height:900})
  await page.locator('#alt').check()
  await page.locator('#alt').focus()
  for(let f of ['49,27 %','44,46 %']){
   const tab=page.locator('section:visible tbody tr')
   assert.equal(await tab.count(),17)
   assert.equal(await tab.first().locator('strong').innerText(),f)
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
   assert.ok(await page.evaluate(()=>Array.from(document.querySelectorAll('input')).every(x=>{
    const a=x.getBoundingClientRect(),b=x.labels[0].getBoundingClientRect()
    return a.top>b.top && a.left>b.left && a.right<b.right && a.bottom<b.bottom
   })))
   const errors=await page.evaluate(async()=> (await window.axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(v=>v.id))
   assert.deepEqual(errors,[])
   if (width===320||width===1280)await page.screenshot({path:path.join(__dirname,'c3/build/wg-'+width+'.png')})
   await page.keyboard.press('ArrowRight')
  }
 }
 await page.pdf({path:path.join(__dirname,'c3/build/wohnvergleich.pdf'),preferCSSPageSize:true,printBackground:true})
 console.log('Beide Zeitstände, 17 Zeilen, Tastatur, axe und vier Breiten bestanden')
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
