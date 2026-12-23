// Reale Berechnung und Ausgabe der Offline-Demo mit minimalen Formularelementen.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync(__dirname + '/../demo.html', 'utf8');
const felder = {};
for (const [, id] of html.matchAll(/\bid="([^"]+)"/g)) {
  felder[id] = {style: {setProperty() {}}, selectedOptions: [{text: 'Test'}]};
}
felder.income.replaceChildren = function (...optionen) {this.optionen = optionen};
Object.defineProperty(felder.income, 'value', {
  set(wert) {this.selectedIndex = this.optionen.findIndex(o => o.value == wert)},
  get() {return this.optionen[this.selectedIndex]?.value}
});
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], {
  document: {getElementById: id => felder[id]}, location: {protocol: 'file:'},
  Option: class {constructor(text, value) {this.value = value}}
});
function probe(einkommen, anteil) {
  felder.income.value = einkommen;
  felder.share.value = anteil;
  felder.share.oninput();
  return felder.insight.textContent;
}
assert.match(probe(80, 70), /Nahe null bei Grüne/);
assert.match(felder.results.innerHTML, /Grüne<\/th>.*?\+2 \*/);
assert.doesNotMatch(probe(80, 70), /betrifft [^.]*Grüne/);
assert.match(probe(80, 100), /betrifft [^.]*Grüne/);
assert.doesNotMatch(probe(120, 100), /Nahe null bei [^.]*BSW/);
felder.reset.onclick();
assert.match(felder.insight.textContent, /Zieh den Regler/);
