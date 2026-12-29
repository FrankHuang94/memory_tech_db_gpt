// Parse every Mermaid block in the given Markdown files and print one line per error.
import fs from 'fs';
import { JSDOM } from 'jsdom';
const dom = new JSDOM('<!DOCTYPE html><body></body>');
global.window = dom.window; global.document = dom.window.document;
const mermaid = (await import('mermaid')).default;
mermaid.initialize({ startOnLoad: false });
let bad = 0;
for (const f of process.argv.slice(2)) {
  let i = 0;
  for (const m of fs.readFileSync(f, 'utf8').matchAll(/```mermaid\n([\s\S]*?)```/g)) {
    i++;
    if (m[1].includes('\\n')) { bad = 1; console.log(`${f}: diagram ${i} uses \\n, use <br/>`); }
    try { await mermaid.parse(m[1]); }
    catch (e) { bad = 1; console.log(`${f}: diagram ${i}: ${String(e.message || e).split('\n').slice(0, 3).join(' | ')}`); }
  }
}
process.exit(bad);
