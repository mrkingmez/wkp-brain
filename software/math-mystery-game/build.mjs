// Builds the two single-file games into dist\. Run: node build.mjs
// No dependencies. Reads src\ and cases\, writes dist\ only.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const MM = require('./src/engine.js');
const read = (p) => readFileSync(join(here, p), 'utf8');

const caseFiles = readdirSync(join(here, 'cases')).filter((f) => f.endsWith('.json')).sort();
const cases = caseFiles.map((f) => JSON.parse(read('cases/' + f)));
cases.sort((a, b) => a.number - b.number);
for (const c of cases) {
  const problems = MM.validateCase(c);
  if (problems.length) { console.error('Case data problems:\n' + problems.join('\n')); process.exit(1); }
}

// JSON inside a <script> block: stop "</script" and U+2028/2029 from breaking out.
const safeJson = (o) => JSON.stringify(o)
  .replace(/</g, '\\u003c')
  .replace(new RegExp(String.fromCharCode(0x2028), 'g'), '\\u2028')
  .replace(new RegExp(String.fromCharCode(0x2029), 'g'), '\\u2029');
// Split with a function so "$" in the data is never read as a replace pattern.
const put = (html, token, text) => html.split(token).join(text);

function build(edition, list, teasers, file) {
  let html = read('src/template.html');
  html = put(html, '/*STYLE*/', read('src/style.css'));
  html = put(html, '/*ENGINE*/', read('src/engine.js'));
  html = put(html, '/*ART*/', read('src/art.js'));
  html = put(html, '/*UI*/', read('src/ui.js'));
  html = put(html, '/*CASES*/null', safeJson(list));
  html = put(html, '/*EDITION*/null', safeJson({ ...edition, teasers }));
  mkdirSync(join(here, 'dist'), { recursive: true });
  writeFileSync(join(here, 'dist', file), html, 'utf8');
  console.log('wrote dist/' + file + ' (' + Buffer.byteLength(html) + ' bytes, ' + list.length + ' case(s))');
}

const teaser = (c) => ({ number: c.number, title: c.title, grade: c.grade, blurb: c.blurb });
build({ id: 'demo', name: 'Free demo: Case 1 of 3' }, cases.slice(0, 1), cases.slice(1).map(teaser), 'math-mystery-demo.html');
build({ id: 'full', name: 'Full pack: Cases 1 to 3' }, cases, [], 'math-mystery-full.html');
