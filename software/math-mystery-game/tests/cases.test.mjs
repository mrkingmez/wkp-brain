import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { readFileSync, readdirSync } from 'node:fs';
const MM = createRequire(import.meta.url)('../src/engine.js');
const files = readdirSync(new URL('../cases/', import.meta.url)).filter((f) => f.endsWith('.json')).sort();
const cases = files.map((f) => JSON.parse(readFileSync(new URL('../cases/' + f, import.meta.url), 'utf8')));

test('there are at least 3 cases with unique ids and numbers', () => {
  assert.ok(cases.length >= 3);
  assert.equal(new Set(cases.map((c) => c.id)).size, cases.length);
  assert.equal(new Set(cases.map((c) => c.number)).size, cases.length);
});

for (const c of cases) {
  test(c.id + ': data passes the full validator', () => {
    assert.deepEqual(MM.validateCase(c), []);
  });
  test(c.id + ': every stored answer equals its expression', () => {
    for (const cl of c.clues) assert.ok(Math.abs(MM.evalExpr(cl.expr) - cl.answer) < 1e-9, cl.id);
  });
  test(c.id + ': each clue clears someone new and only the culprit survives', () => {
    const seen = new Set();
    for (const cl of c.clues) {
      const out = MM.clearedBy(c, cl);
      assert.ok(!out.includes(c.culprit), cl.id + ' clears culprit');
      assert.ok(out.some((s) => !seen.has(s)), cl.id + ' clears nobody new');
      out.forEach((s) => seen.add(s));
    }
    const left = c.suspects.filter((s) => !seen.has(s.id)).map((s) => s.id);
    assert.deepEqual(left, [c.culprit]);
  });
  test(c.id + ': each suspect is cleared by exactly one clue (clean deduction)', () => {
    for (const s of c.suspects) {
      if (s.id === c.culprit) continue;
      const n = c.clues.filter((cl) => MM.clearedBy(c, cl).includes(s.id)).length;
      assert.equal(n, 1, s.id + ' cleared by ' + n);
    }
  });
  test(c.id + ': clue answers are all different', () => {
    const answers = c.clues.map((cl) => cl.answer);
    assert.equal(new Set(answers).size, answers.length);
  });
  test(c.id + ': no dashes, no placeholder text, tags use the answer', () => {
    const all = JSON.stringify(c);
    assert.ok(!all.includes('—') && !all.includes('–'), 'dash found');
    assert.ok(!/TODO|lorem|FIXME|XXX/i.test(all));
    for (const cl of c.clues) assert.ok(cl.tag.includes('{ans}'), cl.id + ' tag lacks {ans}');
  });
  test(c.id + ': hints do not end by stating the answer', () => {
    for (const cl of c.clues) {
      for (const h of cl.hints) {
        const re = new RegExp('(=|is)\\s*' + cl.answer + '\\s*[.!]?$');
        assert.ok(!re.test(h.trim()), cl.id + ' hint ends on the answer: ' + h);
      }
    }
  });
  test(c.id + ': the full game plays through the engine', () => {
    const g = MM.newGame(c);
    for (const cl of c.clues) assert.ok(MM.submit(c, g, cl.id, String(cl.answer)).correct);
    assert.deepEqual(MM.remaining(c, g), [c.culprit]);
    assert.ok(MM.accuse(c, g, c.culprit).correct);
  });
}

test('the validator really catches a broken case', () => {
  const bad = JSON.parse(JSON.stringify(cases[0]));
  bad.clues[0].answer = 7;
  assert.ok(MM.validateCase(bad).some((p) => p.includes('answer 7')));
  const bad2 = JSON.parse(JSON.stringify(cases[0]));
  bad2.culprit = 'mabel';
  assert.ok(MM.validateCase(bad2).length > 0);
});
