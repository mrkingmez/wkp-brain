import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const root = new URL('../', import.meta.url);
execFileSync(process.execPath, ['build.mjs'], { cwd: fileURLToPath(root), stdio: 'pipe' });
const demo = readFileSync(new URL('dist/math-mystery-demo.html', root), 'utf8');
const full = readFileSync(new URL('dist/math-mystery-full.html', root), 'utf8');

for (const [name, html] of [['demo', demo], ['full', full]]) {
  test(name + ': single self-contained file', () => {
    assert.ok(!/<script[^>]+src=/i.test(html), 'external script');
    assert.ok(!/<link[^>]+href=/i.test(html), 'external link');
    assert.ok(!/@import|url\(\s*['"]?https?:/i.test(html), 'external css');
    assert.ok(!/<img[^>]+src=["']?http/i.test(html));
  });
  test(name + ': no network calls or dynamic code in the shipped file', () => {
    const banned = ['fetch(', 'XMLHttpRequest', 'WebSocket', 'sendBeacon', 'eval(', 'new Function', 'document.write', 'importScripts'];
    for (const bad of banned) assert.ok(!html.includes(bad), 'found ' + bad);
  });
  test(name + ': strict content security policy', () => {
    assert.ok(html.includes("default-src 'none'"));
    assert.ok(!html.includes('connect-src'));
  });
  test(name + ': no trackers or analytics', () => {
    assert.ok(!/google-analytics|gtag|googletagmanager|facebook\.net|hotjar|mixpanel|segment\.com/i.test(html));
  });
  test(name + ': under 120 KB and no em dashes', () => {
    assert.ok(Buffer.byteLength(html) < 120 * 1024);
    assert.ok(!html.includes('—'));
  });
  test(name + ': storage is only the one game-state key', () => {
    const keys = html.match(/localStorage\.(set|get|remove)Item\(([^,)]+)/g) || [];
    assert.ok(keys.length > 0 && keys.every((k) => k.includes('KEY')), keys.join(' | '));
  });
}

test('demo holds only case 1 in full, full holds all three', () => {
  assert.equal((demo.match(/"culprit":/g) || []).length, 1);
  assert.equal((full.match(/"culprit":/g) || []).length, 3);
  assert.ok(!demo.includes('"explain"'));
});
