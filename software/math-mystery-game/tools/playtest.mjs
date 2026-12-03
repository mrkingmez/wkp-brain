// Scripted play-through in a real headless browser (Edge, via the DevTools protocol).
// Usage: node tools/playtest.mjs <html file> <out folder> [mobile|desktop]
// Plays case 1 end to end by tapping the real on-screen buttons, takes screenshots,
// and fails on any console error, page exception or blocked network request.
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const [,, fileArg, outArg, modeArg] = process.argv;
if (!fileArg || !outArg) { console.error('usage: playtest.mjs <html> <outdir> [mobile|desktop]'); process.exit(2); }
const mode = modeArg || 'mobile';
const EDGE = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const out = resolve(outArg);
mkdirSync(out, { recursive: true });
const profile = resolve('D:/WKP/scratch/mm-edge-profile-' + mode + '-' + Date.now());
const port = 9300 + Math.floor(Math.random() * 500);
const MM = require('../src/engine.js');
const fs = require('node:fs');
const cases = fs.readdirSync(resolve(import.meta.dirname, '../cases')).sort()
  .map((f) => JSON.parse(fs.readFileSync(resolve(import.meta.dirname, '../cases', f), 'utf8')));

const edge = spawn(EDGE, ['--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
  '--remote-debugging-port=' + port, '--user-data-dir=' + profile, 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function getTarget() {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      const list = await r.json();
      const page = list.find((t) => t.type === 'page');
      if (page) return page.webSocketDebuggerUrl;
    } catch { /* not up yet */ }
    await sleep(250);
  }
  throw new Error('browser did not start');
}

const log = { errors: [], requests: [], steps: [] };
let ws, nextId = 1; const pending = new Map();
function send(method, params = {}) {
  return new Promise((res, rej) => { const id = nextId++; pending.set(id, { res, rej }); ws.send(JSON.stringify({ id, method, params })); });
}
async function evalJs(expr) {
  const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
  if (r.exceptionDetails) throw new Error('eval failed: ' + expr + ' -> ' + JSON.stringify(r.exceptionDetails.exception?.description || r.exceptionDetails.text));
  return r.result.value;
}
async function shot(name) {
  const r = await send('Page.captureScreenshot', { format: 'png' });
  writeFileSync(join(out, name + '.png'), Buffer.from(r.data, 'base64'));
  log.steps.push('screenshot ' + name);
}
async function fullShot(name) {
  const m = await send('Page.getLayoutMetrics');
  const h = Math.ceil(m.cssContentSize.height);
  const r = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true,
    clip: { x: 0, y: 0, width: m.cssContentSize.width, height: h, scale: 1 } });
  writeFileSync(join(out, name + '.png'), Buffer.from(r.data, 'base64'));
  log.steps.push('screenshot ' + name + ' (full page)');
}
const click = async (sel) => {
  const ok = await evalJs(`(function(){var e=document.querySelector(${JSON.stringify(sel)});if(!e)return false;e.click();return true;})()`);
  if (!ok) throw new Error('nothing to click: ' + sel);
  await sleep(120);
};
const text = (sel) => evalJs(`(function(){var e=document.querySelector(${JSON.stringify(sel)});return e?e.innerText:null})()`);
async function typeAnswer(str) {
  for (const ch of str) await click(`#modal [data-key="${ch}"]`);
}
function assert(cond, msg) { if (!cond) { log.errors.push('ASSERT: ' + msg); throw new Error('assert failed: ' + msg); } log.steps.push('ok: ' + msg); }

try {
  const wsUrl = await getTarget();
  ws = new WebSocket(wsUrl);
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      const p = pending.get(msg.id); pending.delete(msg.id);
      msg.error ? p.rej(new Error(JSON.stringify(msg.error))) : p.res(msg.result);
    } else if (msg.method === 'Runtime.exceptionThrown') {
      log.errors.push('exception: ' + (msg.params.exceptionDetails.exception?.description || msg.params.exceptionDetails.text));
    } else if (msg.method === 'Runtime.consoleAPICalled' && ['error', 'assert'].includes(msg.params.type)) {
      log.errors.push('console.' + msg.params.type + ': ' + msg.params.args.map((a) => a.value ?? a.description).join(' '));
    } else if (msg.method === 'Log.entryAdded' && msg.params.entry.level === 'error') {
      log.errors.push('log: ' + msg.params.entry.text + ' ' + (msg.params.entry.url || ''));
    } else if (msg.method === 'Network.requestWillBeSent') {
      log.requests.push(msg.params.request.url);
    }
  };
  await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable'); await send('Network.enable');
  const mobile = mode === 'mobile';
  await send('Emulation.setDeviceMetricsOverride', mobile
    ? { width: 390, height: 844, deviceScaleFactor: 2, mobile: true }
    : { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
  if (mobile) await send('Emulation.setTouchEmulationEnabled', { enabled: true });
  await send('Page.navigate', { url: pathToFileURL(resolve(fileArg)).href });
  for (let i = 0; i < 40 && !(await evalJs('!!document.querySelector("h1")')); i++) await sleep(250);

  const c1 = cases[0];
  assert((await text('h1')).toLowerCase().includes('math'), 'home screen shows the title');
  assert((await evalJs('document.querySelectorAll(".folder").length')) >= 1, 'home screen lists case folders');
  await shot('01-home');
  await click('[data-act="open"][data-id="pumpkin"]');
  assert((await text('h1')).includes('Pumpkin Heist'), 'case intro opens');
  await shot('02-intro');
  await click('[data-act="start"]');
  assert((await evalJs('document.querySelectorAll(".sus").length')) === 6, 'board shows 6 suspects');
  await shot('03-board-start');

  // Clue 1: bad input first, then wrong, hint, then right.
  await click('[data-id="c1"]');
  assert(await evalJs('!!document.querySelector("#modal .sheet")'), 'clue sheet opens');
  await click('#modal [data-sheet="check"]');
  assert((await text('#modal .msg')).includes('Type a number'), 'empty answer gets a gentle message');
  await typeAnswer('7');
  await shot('04-clue-sheet-typed');
  await click('#modal [data-sheet="check"]');
  assert((await text('#modal .msg')).includes('Not quite'), 'wrong answer is refused');
  await shot('05-clue-wrong');
  await click('#modal [data-sheet="hint"]');
  assert((await evalJs('document.querySelectorAll("#modal .hinttext").length')) === 1, 'hint 1 shows');
  await shot('06-clue-hint');
  await typeAnswer('6');
  await click('#modal [data-sheet="check"]');
  assert((await text('#modal .reveal')).toLowerCase().includes('solved'), 'right answer reveals the evidence');
  await shot('07-clue-solved');
  await click('#modal [data-sheet="back"]');
  assert((await evalJs('document.querySelectorAll(".sus.cleared").length')) === 1, 'one suspect cleared after clue 1');
  await shot('08-board-after-clue-1');

  // Solve the rest through the real keypad.
  for (const cl of c1.clues.slice(1)) {
    await click(`[data-id="${cl.id}"]`);
    await typeAnswer(String(cl.answer));
    await click('#modal [data-sheet="check"]');
    await click('#modal [data-sheet="back"]');
  }
  const cleared = await evalJs('document.querySelectorAll(".sus.cleared").length');
  assert(cleared === 5, 'five suspects cleared after five clues (got ' + cleared + ')');
  await fullShot('09-board-all-clues');

  // Accuse flow: accuse needs two left, so test a wrong accusation in a fresh replay too.
  await click('[data-act="accuse"]');
  assert(await evalJs('!!document.querySelector("#modal .confirm, #modal .veil.confirm")'), 'accuse asks to confirm');
  await shot('10-accuse-confirm');
  await click('#modal [data-confirm="yes"]');
  assert((await text('h1')).includes('Pumpkin Heist') && (await text('.mugshot h2')).includes('Walt'), 'win screen names Walt Brandt');
  await fullShot('11-win');
  const st = await evalJs('window.__mmState()');
  const g = st.store.games.pumpkin;
  assert(g.finished === true, 'game saved as finished');
  const expected = MM.score(c1, g);
  assert(expected > 0 && st.store.best.pumpkin === expected, 'best score saved: ' + expected);
  const shown = await text('.scoreboard b');
  assert(Number(shown) === expected, 'score on screen matches the engine: ' + shown);

  // Reload: progress survives, nothing was requested from the network.
  await send('Page.reload'); await sleep(700);
  const stored = await evalJs('window.__mmState().store.best.pumpkin');
  assert(stored === expected, 'best score survives a reload');
  await click('[data-act="open"][data-id="pumpkin"]');
  await shot('12-reopen-after-win');

  // Cases 2 and 3 (full pack): play each to the win screen through the real buttons.
  if (fileArg.includes('full')) {
    for (const cx of cases.slice(1)) {
      await click('[data-act="home"]');
      await click(`[data-act="open"][data-id="${cx.id}"]`);
      await click('[data-act="start"]');
      const ov = await evalJs('(function(){var w=document.documentElement.clientWidth;var bad=[];document.querySelectorAll("#app *").forEach(function(e){var r=e.getBoundingClientRect();if(r.right>w+1)bad.push(e.className+"|"+Math.round(r.right))});return {w:w,sw:document.documentElement.scrollWidth,bad:bad.slice(0,6)}})()');
      log.steps.push('overflow check ' + cx.id + ': ' + JSON.stringify(ov));
      assert(ov.sw <= ov.w + 1, cx.id + ' board has no sideways scroll ' + JSON.stringify(ov));
      await fullShot('20-' + cx.id + '-board-start');
      for (const cl of cx.clues) {
        await click(`[data-id="${cl.id}"]`);
        await typeAnswer(String(cl.answer));
        await click('#modal [data-sheet="check"]');
        await click('#modal [data-sheet="back"]');
      }
      await click('[data-act="accuse"]');
      await click('#modal [data-confirm="yes"]');
      const who = cx.suspects.find((x) => x.id === cx.culprit).name;
      assert((await text('.mugshot h2')).includes(who), cx.title + ' ends on the win screen naming ' + who);
      await fullShot('21-' + cx.id + '-win');
    }
  } else {
    await click('[data-act="home"]');
    assert((await evalJs('document.querySelectorAll(".folder.locked").length')) === 2, 'demo shows 2 locked folders for the full pack');
    assert(await evalJs('Array.from(document.querySelectorAll(".folder.locked button")).every(b=>b.disabled)'), 'locked folders cannot be opened');
    await fullShot('13-demo-home');
  }
  // Tampered saved data must not run script or break the page (tester findings S1 and S8).
  await evalJs('localStorage.setItem("mm.v1", JSON.stringify({best:{pumpkin:"<img src=x onerror=window.__pwned=1>"},games:{pumpkin:{caseId:"pumpkin",solved:{c1:{points:"<img src=x onerror=window.__pwned=2>",hints:0,attempts:0}},progress:null,cleared:null},lighthouse:"junk"}}))');
  await send('Page.reload'); await sleep(700);
  await click('[data-act="open"][data-id="pumpkin"]');
  if (await evalJs('!!document.querySelector("[data-act=start]")')) await click('[data-act="start"]');
  await click('[data-id="c1"]');
  assert(!(await evalJs('window.__pwned')), 'tampered saved data does not run script');
  assert((await evalJs('document.querySelectorAll(".sus").length')) === 6, 'tampered saved data still opens a working board');
  await click('#modal [data-sheet="close"]');
  await evalJs('localStorage.clear()');
  // Demo edition: locked folders. Full edition: case 2 and 3 exist.
  const net = log.requests.filter((u) => !u.startsWith('file:') && !u.startsWith('data:') && u !== 'about:blank');
  assert(net.length === 0, 'no network requests at all (' + net.length + ')');
  assert(log.errors.length === 0, 'no console errors or exceptions');
} catch (e) {
  log.errors.push('FATAL: ' + e.message);
  try { await shot('zz-failure'); } catch { /* ignore */ }
} finally {
  try { ws && ws.close(); } catch { /* ignore */ }
  edge.kill();
  writeFileSync(join(out, 'playtest-log-' + mode + '.json'), JSON.stringify(log, null, 2));
  console.log(log.steps.join('\n'));
  if (log.errors.length) { console.log('\nFAILURES:\n' + log.errors.join('\n')); process.exitCode = 1; }
  else console.log('\nPLAYTEST PASS (' + mode + ')');
  setTimeout(() => process.exit(process.exitCode || 0), 300);
}
