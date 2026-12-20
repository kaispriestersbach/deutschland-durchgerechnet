// Keine externen Skripte oder Datenabrufe. Die Datei funktioniert unmittelbar per file://.
const fs = require('node:fs')
const read = name => fs.readFileSync(name, 'utf8')
const data = JSON.parse(read('daten.json'))
if (!/^C3\.\d+$/.test(data.fassung)) throw Error('C3-Fassung fehlt')
const html = read('vorlage.html').replace('{{FASSUNG}}', data.fassung).replace('/*STIL*/', () => read('vergleich.css'))
  .replace('/*DATEN*/', () => JSON.stringify(data).replaceAll('<', '\\u003c'))
  .replace('/*CODE*/', () => read('build/vergleich.js').replace(/<\/script/gi, '<\\/script'))
fs.writeFileSync('vergleich.html', html)
