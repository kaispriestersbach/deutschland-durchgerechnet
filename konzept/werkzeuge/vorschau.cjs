// Die PNGs verwenden dieselben Schriften, Farben und SVGs wie die Projektseiten.
const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const {mkdir} = require('node:fs/promises');
const {pathToFileURL} = require('node:url');

(async () => {
  const target = path.resolve(__dirname, '../../assets/og');
  await mkdir(target, {recursive: true});
  const browser = await chromium.launch({channel: 'chrome', headless: true});
  try {
    const page = await browser.newPage({offline: true, viewport: {width: 1200, height: 627}, deviceScaleFactor: 1});
    const failed = [];
    page.on('requestfailed', request => failed.push(request.url()));
    const template = pathToFileURL(path.join(__dirname, 'vorschau.html'));
    for (const id of ['start', 'demo', 'konzept']) {
      template.hash = id;
      await page.goto(template.href);
      await page.evaluate(() => document.fonts.ready);
      const file = path.join(target, id + '.png');
      await page.locator('#' + id).waitFor();
      const png = await page.screenshot({path: file});
      assert.deepEqual(failed, []);
      assert.equal(png.readUInt32BE(16), 1200);
      assert.equal(png.readUInt32BE(20), 627);
      assert.ok(png.length < 5000000);
      console.log(id, png.length, 'Bytes');
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
