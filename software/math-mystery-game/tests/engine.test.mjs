import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { readFileSync, readdirSync } from 'node:fs';
const MM = createRequire(import.meta.url)('../src/engine.js');
const cases = readdirSync(new URL('../cases/', import.meta.url)).filter((f) => f.endsWith('.json')).sort()
  .map((f) => JSON.parse(readFileSync(new URL('../cases/' + f, import.meta.url), 'utf8')));
const c1 = cases[0];

test('parseAnswer reads what children type', () => {
  assert.equal(MM.parseAnswer('36'), 36);
  assert.equal(MM.parseAnswer(' 36 '), 36);
  assert.equal(MM.parseAnswer('1,234'), 1234);
  assert.equal(MM.parseAnswer('$4.50'), 4.5);
  assert.equal(MM.parseAnswer('.5'), 0.5);
  assert.equal(MM.parseAnswer('3/4'), 0.75);
  assert.equal(MM.parseAnswer('1 1/2'), 1.5);
});

test('parseAnswer rejects junk and hostile input', () => {
  const bads = ['', '   ', 'abc', '12abc', '1/0', '1 1/0', '--5', '5-', '1e5', 'Infinity', 'NaN',
    '<script>alert(1)</script>', '9'.repeat(40), null, undefined, '3..4', '/', '.', '0x10', '1/2/3'];
  for (const bad of bads) {
    assert.ok(Number.isNaN(MM.parseAnswer(bad)), 'should reject ' + String(bad).slice(0, 20));
  }
});

test('checkAnswer accepts equal values and refuses near misses', () => {
  assert.ok(MM.checkAnswer('6', 6));
  assert.ok(MM.checkAnswer('6.0', 6));
  assert.ok(MM.checkAnswer('12/2', 6));
  assert.ok(MM.checkAnswer('2/4', 0.5));
  assert.ok(!MM.checkAnswer('7', 6));
  assert.ok(!MM.checkAnswer('', 6));
  assert.ok(!MM.checkAnswer('6.01', 6));
});

test('evalExpr obeys order of operations and rejects code', () => {
  assert.equal(MM.evalExpr('2+5*2'), 12);
  assert.equal(MM.evalExpr('(2+5)*2'), 14);
  assert.equal(MM.evalExpr('365//8'), 45);
  assert.equal(MM.evalExpr('57%8'), 1);
  assert.equal(MM.evalExpr('4.5*4+12'), 30);
  for (const bad of ['alert(1)', '2+', '(2', '2)', 'process.exit()', '1;2', '']) {
    assert.throws(() => MM.evalExpr(bad), undefined, bad);
  }
});

test('ruleHolds covers every operator', () => {
  assert.ok(MM.ruleHolds('gt', 7, 6) && !MM.ruleHolds('gt', 6, 6));
  assert.ok(MM.ruleHolds('gte', 6, 6) && !MM.ruleHolds('gte', 5, 6));
  assert.ok(MM.ruleHolds('lt', 5, 6) && !MM.ruleHolds('lt', 6, 6));
  assert.ok(MM.ruleHolds('lte', 6, 6) && !MM.ruleHolds('lte', 7, 6));
  assert.ok(MM.ruleHolds('eq', 6, 6) && !MM.ruleHolds('eq', 5, 6));
  assert.ok(MM.ruleHolds('ne', 5, 6) && !MM.ruleHolds('ne', 6, 6));
  assert.throws(() => MM.ruleHolds('xx', 1, 1));
});

test('wrong answer costs points, right answer clears the right suspect', () => {
  const g = MM.newGame(c1);
  let r = MM.submit(c1, g, 'c1', '7');
  assert.deepEqual([r.ok, r.correct], [true, false]);
  r = MM.submit(c1, g, 'c1', '6');
  assert.ok(r.correct);
  assert.equal(r.points, 95);
  assert.deepEqual(r.cleared, ['mabel']);
  assert.equal(g.cleared.mabel, 'c1');
  assert.ok(!g.cleared.walt);
});

test('hints cost 15 then 25 and run out', () => {
  const g = MM.newGame(c1);
  assert.ok(MM.useHint(c1, g, 'c1').ok);
  assert.ok(MM.useHint(c1, g, 'c1').ok);
  assert.equal(MM.useHint(c1, g, 'c1').ok, false);
  assert.equal(MM.submit(c1, g, 'c1', '6').points, 60);
});

test('points never fall below the floor', () => {
  const g = MM.newGame(c1);
  MM.useHint(c1, g, 'c1'); MM.useHint(c1, g, 'c1');
  for (let i = 0; i < 30; i++) MM.submit(c1, g, 'c1', '99');
  assert.equal(MM.submit(c1, g, 'c1', '6').points, MM.SCORE.floor);
});

test('empty or junk submit is refused and costs nothing', () => {
  const g = MM.newGame(c1);
  for (const bad of ['', 'abc', null]) assert.equal(MM.submit(c1, g, 'c1', bad).ok, false);
  assert.equal(MM.clueProgress(g, 'c1').attempts, 0);
});

test('cannot solve twice and an unknown clue is refused', () => {
  const g = MM.newGame(c1);
  MM.submit(c1, g, 'c1', '6');
  assert.equal(MM.submit(c1, g, 'c1', '6').ok, false);
  assert.equal(MM.submit(c1, g, 'nope', '6').ok, false);
});

test('accusation unlocks at two suspects and a wrong one costs 40', () => {
  const g = MM.newGame(c1);
  assert.equal(MM.canAccuse(c1, g), false);
  assert.equal(MM.accuse(c1, g, 'walt').ok, false);
  for (const cl of c1.clues.slice(0, 4)) MM.submit(c1, g, cl.id, String(cl.answer));
  assert.equal(MM.remaining(c1, g).length, 2);
  assert.ok(MM.canAccuse(c1, g));
  const wrong = MM.remaining(c1, g).find((id) => id !== 'walt');
  const r = MM.accuse(c1, g, wrong);
  assert.deepEqual([r.ok, r.correct], [true, false]);
  assert.equal(g.penalties, 40);
  assert.equal(MM.accuse(c1, g, wrong).ok, false);
  assert.ok(MM.accuse(c1, g, 'walt').correct);
  assert.ok(g.finished);
});

test('perfect run scores 550 and ranks Master Detective, sloppy run ranks lower', () => {
  for (const c of cases) {
    const g = MM.newGame(c);
    c.clues.forEach((cl) => MM.submit(c, g, cl.id, String(cl.answer)));
    MM.accuse(c, g, c.culprit);
    assert.equal(MM.score(c, g), 550, c.id);
    assert.equal(MM.rank(c, g), 'Master Detective');
  }
  const g = MM.newGame(c1);
  c1.clues.forEach((cl) => {
    MM.useHint(c1, g, cl.id); MM.useHint(c1, g, cl.id);
    MM.submit(c1, g, cl.id, '0'); MM.submit(c1, g, cl.id, String(cl.answer));
  });
  MM.accuse(c1, g, 'walt');
  assert.ok(MM.score(c1, g) < 400);
  assert.notEqual(MM.rank(c1, g), 'Master Detective');
});

test('score never goes below zero', () => {
  const g = MM.newGame(c1);
  g.penalties = 9999;
  assert.equal(MM.score(c1, g), 0);
});

test('finished games reject more answers', () => {
  const g = MM.newGame(c1);
  c1.clues.slice(0, 4).forEach((cl) => MM.submit(c1, g, cl.id, String(cl.answer)));
  MM.accuse(c1, g, 'walt');
  assert.equal(MM.submit(c1, g, 'c5', '20').ok, false);
});
