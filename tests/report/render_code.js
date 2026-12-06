// Runs a code page's script (RV-01) with a stub DOM, to catch errors without a browser.
// node tests/report/render_code.js <page.html> [hash] -> one JSON line: {"ok", "error", "head", "main"}
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const els = {};
function el(id) {
  return {id, innerHTML: '', value: '', classList: {toggle() {}, add() {}, remove() {}}, addEventListener() {}, scrollIntoView() {}};
}
global.document = {getElementById: id => els[id] || (els[id] = el(id)), addEventListener() {}, querySelectorAll: () => []};
global.location = {hash: process.argv[3] || ''};
global.window = {addEventListener() {}};
try {
  new Function(script)();
  console.log(JSON.stringify({ok: true, head: els.head.innerHTML, main: els.main.innerHTML + (els.list ? els.list.innerHTML : '')}));
} catch (e) {
  console.log(JSON.stringify({ok: false, error: String(e.stack)}));
}
