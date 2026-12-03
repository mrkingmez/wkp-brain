/* Math Mystery engine. Pure functions, no DOM, no network, no storage.
   Works in a browser (window.MM) and in Node (module.exports) so the same
   code that ships is the code the tests run. */
(function (root) {
  'use strict';

  var SCORE = {
    clue: 100,        // points per clue before deductions
    hint1: 15,
    hint2: 25,
    wrong: 5,         // per wrong answer
    floor: 20,        // a solved clue is never worth less than this
    wrongAccuse: 40,
    cleanBonus: 50    // no wrong accusation
  };

  // ---------- safe arithmetic (no eval, no Function) ----------
  // Supports + - * / // % ( ) and decimals. Used by the tests to prove
  // every stored answer against its stored expression.
  function evalExpr(src) {
    var s = String(src).replace(/\s+/g, '');
    var i = 0;
    function peek() { return s.charAt(i); }
    function num() {
      var m = /^(\d+(\.\d+)?|\.\d+)/.exec(s.slice(i));
      if (!m) throw new Error('number expected at ' + i + ' in ' + src);
      i += m[0].length;
      return parseFloat(m[0]);
    }
    function atom() {
      if (peek() === '(') {
        i++;
        var v = add();
        if (peek() !== ')') throw new Error('missing ) in ' + src);
        i++;
        return v;
      }
      if (peek() === '-') { i++; return -atom(); }
      return num();
    }
    function mul() {
      var v = atom();
      for (;;) {
        if (s.substr(i, 2) === '//') { i += 2; v = Math.floor(v / atom()); }
        else if (peek() === '*') { i++; v = v * atom(); }
        else if (peek() === '/') { i++; v = v / atom(); }
        else if (peek() === '%') { i++; v = v % atom(); }
        else return v;
      }
    }
    function add() {
      var v = mul();
      for (;;) {
        if (peek() === '+') { i++; v = v + mul(); }
        else if (peek() === '-') { i++; v = v - mul(); }
        else return v;
      }
    }
    var out = add();
    if (i !== s.length) throw new Error('unexpected "' + peek() + '" in ' + src);
    return out;
  }

  // ---------- reading what a child types ----------
  // Accepts 36, "36", "1,234", "$4.50", "4.5", "3/4", "1 1/2". Anything else is NaN.
  function parseAnswer(raw) {
    if (raw === null || raw === undefined) return NaN;
    var s = String(raw).trim().replace(/[$,]/g, '').replace(/\s+/g, ' ');
    if (s === '' || s.length > 14) return NaN;
    var m;
    if ((m = /^(\d+) (\d+)\/(\d+)$/.exec(s))) {
      if (+m[3] === 0) return NaN;
      return +m[1] + (+m[2]) / (+m[3]);
    }
    if ((m = /^(\d+)\/(\d+)$/.exec(s))) {
      if (+m[2] === 0) return NaN;
      return (+m[1]) / (+m[2]);
    }
    if (/^\d+(\.\d+)?$/.test(s) || /^\.\d+$/.test(s)) return parseFloat(s);
    return NaN;
  }

  function checkAnswer(raw, expected) {
    var v = parseAnswer(raw);
    if (!isFinite(v)) return false;
    return Math.abs(v - Number(expected)) < 1e-9;
  }

  // ---------- elimination rules ----------
  function ruleHolds(op, have, want) {
    switch (op) {
      case 'eq': return have === want;
      case 'ne': return have !== want;
      case 'gt': return have > want;
      case 'gte': return have >= want;
      case 'lt': return have < want;
      case 'lte': return have <= want;
      default: throw new Error('unknown op ' + op);
    }
  }
  var OP_WORDS = {
    eq: 'to be exactly', ne: 'to not be', gt: 'to be more than',
    gte: 'to be at least', lt: 'to be less than', lte: 'to be at most'
  };

  function clueValue(clue) {
    return clue.rule.value === 'ans' ? Number(clue.answer) : clue.rule.value;
  }

  // Suspects this clue clears: everyone whose fact fails the clue's rule.
  function clearedBy(caseData, clue) {
    var want = clueValue(clue);
    return caseData.suspects.filter(function (s) {
      return !ruleHolds(clue.rule.op, s.facts[clue.rule.fact], want);
    }).map(function (s) { return s.id; });
  }

  function fill(text, clue) {
    return String(text).replace(/\{ans\}/g, String(clue.answer));
  }

  // One-line reason shown on a cleared suspect.
  function reasonFor(caseData, clue, suspect) {
    var label = caseData.factLabels[clue.rule.fact];
    var first = suspect.name.replace(/^(Dr|Mr|Mrs|Ms)\.\s+/, '').split(' ')[0];
    return 'The evidence needs ' + label + ' ' + OP_WORDS[clue.rule.op] + ' ' +
      clueValue(clue) + '. ' + first + ' has ' + suspect.facts[clue.rule.fact] + '. Cleared.';
  }

  // ---------- game state ----------
  function newGame(caseData) {
    return {
      caseId: caseData.id,
      solved: {},        // clueId -> {attempts, hints, points}
      progress: {},      // clueId -> {attempts, hints} for clues in progress
      cleared: {},       // suspectId -> clueId or 'accused'
      penalties: 0,
      wrongAccusations: 0,
      accused: null,
      finished: false
    };
  }

  function clueProgress(game, clueId) {
    return game.progress[clueId] || { attempts: 0, hints: 0 };
  }

  function clueWorth(p) {
    var cost = (p.hints >= 1 ? SCORE.hint1 : 0) + (p.hints >= 2 ? SCORE.hint2 : 0) +
      p.attempts * SCORE.wrong;
    return Math.max(SCORE.floor, SCORE.clue - cost);
  }

  function findClue(caseData, clueId) {
    for (var i = 0; i < caseData.clues.length; i++) {
      if (caseData.clues[i].id === clueId) return caseData.clues[i];
    }
    return null;
  }

  function remaining(caseData, game) {
    return caseData.suspects.filter(function (s) { return !game.cleared[s.id]; })
      .map(function (s) { return s.id; });
  }

  function submit(caseData, game, clueId, raw) {
    var clue = findClue(caseData, clueId);
    if (!clue) return { ok: false, error: 'no such clue' };
    if (game.finished) return { ok: false, error: 'case closed' };
    if (game.solved[clueId]) return { ok: false, error: 'already solved' };
    if (!isFinite(parseAnswer(raw))) return { ok: false, error: 'not a number' };
    var p = clueProgress(game, clueId);
    if (checkAnswer(raw, clue.answer)) {
      var points = clueWorth(p);
      game.solved[clueId] = { attempts: p.attempts, hints: p.hints, points: points };
      var newly = [];
      clearedBy(caseData, clue).forEach(function (sid) {
        if (!game.cleared[sid]) { game.cleared[sid] = clueId; newly.push(sid); }
      });
      return { ok: true, correct: true, points: points, cleared: newly };
    }
    p.attempts += 1;
    game.progress[clueId] = p;
    return { ok: true, correct: false, worth: clueWorth(p) };
  }

  function useHint(caseData, game, clueId) {
    var clue = findClue(caseData, clueId);
    if (!clue || game.solved[clueId] || game.finished) return { ok: false };
    var p = clueProgress(game, clueId);
    if (p.hints >= clue.hints.length) return { ok: false, error: 'no more hints' };
    p.hints += 1;
    game.progress[clueId] = p;
    return { ok: true, text: clue.hints[p.hints - 1], hintsUsed: p.hints };
  }

  function canAccuse(caseData, game) {
    return !game.finished && remaining(caseData, game).length <= 2;
  }

  function accuse(caseData, game, suspectId) {
    if (!canAccuse(caseData, game)) return { ok: false, error: 'not yet' };
    var left = remaining(caseData, game);
    if (left.indexOf(suspectId) < 0) return { ok: false, error: 'already cleared' };
    if (suspectId === caseData.culprit) {
      game.accused = suspectId;
      game.finished = true;
      return { ok: true, correct: true };
    }
    game.wrongAccusations += 1;
    game.penalties += SCORE.wrongAccuse;
    game.cleared[suspectId] = 'accused';
    return { ok: true, correct: false, penalty: SCORE.wrongAccuse };
  }

  function maxScore(caseData) {
    return caseData.clues.length * SCORE.clue + SCORE.cleanBonus;
  }

  function score(caseData, game) {
    var total = 0;
    Object.keys(game.solved).forEach(function (k) { total += game.solved[k].points; });
    total -= game.penalties;
    if (game.finished && game.wrongAccusations === 0) total += SCORE.cleanBonus;
    return Math.max(0, total);
  }

  function rank(caseData, game) {
    var pct = score(caseData, game) / maxScore(caseData);
    if (pct >= 0.9) return 'Master Detective';
    if (pct >= 0.7) return 'Detective';
    if (pct >= 0.5) return 'Junior Detective';
    return 'Trainee Detective';
  }

  function hintsUsed(game) {
    var n = 0;
    Object.keys(game.solved).forEach(function (k) { n += game.solved[k].hints; });
    Object.keys(game.progress).forEach(function (k) { if (!game.solved[k]) n += game.progress[k].hints; });
    return n;
  }

  // ---------- case data check (used by tests and by the build) ----------
  function validateCase(c) {
    var problems = [];
    function bad(m) { problems.push(c.id + ': ' + m); }
    ['id', 'title', 'grade', 'blurb', 'setting', 'intro', 'solution', 'culprit', 'theme']
      .forEach(function (k) { if (c[k] === undefined || c[k] === '') bad('missing ' + k); });
    if (!c.suspects || c.suspects.length !== 6) bad('needs 6 suspects');
    if (!c.clues || c.clues.length !== 5) bad('needs 5 clues');
    if (problems.length) return problems;
    var ids = {};
    c.suspects.forEach(function (s) {
      if (ids[s.id]) bad('duplicate suspect ' + s.id);
      ids[s.id] = true;
      Object.keys(c.factLabels).forEach(function (f) {
        if (typeof s.facts[f] !== 'number') bad(s.id + ' missing numeric fact ' + f);
      });
    });
    if (!ids[c.culprit]) bad('culprit is not a suspect');
    var cleared = {};
    var seenClue = {};
    c.clues.forEach(function (cl, idx) {
      if (seenClue[cl.id]) bad('duplicate clue id ' + cl.id);
      seenClue[cl.id] = true;
      var calc;
      try { calc = evalExpr(cl.expr); } catch (e) { bad(cl.id + ' expr error ' + e.message); return; }
      if (Math.abs(calc - cl.answer) > 1e-9) bad(cl.id + ' answer ' + cl.answer + ' but expr gives ' + calc);
      if (!cl.hints || cl.hints.length !== 2) bad(cl.id + ' needs exactly 2 hints');
      if (!c.factLabels[cl.rule.fact]) bad(cl.id + ' rule uses unknown fact');
      var out = clearedBy(c, cl);
      if (out.indexOf(c.culprit) >= 0) bad(cl.id + ' clears the culprit');
      var fresh = out.filter(function (sid) { return !cleared[sid]; });
      if (fresh.length < 1) bad(cl.id + ' (clue ' + (idx + 1) + ') clears nobody new');
      out.forEach(function (sid) { cleared[sid] = true; });
    });
    var left = c.suspects.filter(function (s) { return !cleared[s.id]; }).map(function (s) { return s.id; });
    if (left.length !== 1 || left[0] !== c.culprit) bad('after all clues, suspects left: ' + left.join(','));
    return problems;
  }

  var api = {
    SCORE: SCORE, evalExpr: evalExpr, parseAnswer: parseAnswer, checkAnswer: checkAnswer,
    ruleHolds: ruleHolds, clearedBy: clearedBy, clueValue: clueValue, fill: fill,
    reasonFor: reasonFor, newGame: newGame, clueProgress: clueProgress, clueWorth: clueWorth,
    findClue: findClue, remaining: remaining, submit: submit, useHint: useHint,
    canAccuse: canAccuse, accuse: accuse, maxScore: maxScore, score: score, rank: rank,
    hintsUsed: hintsUsed, validateCase: validateCase
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.MM = api;
})(typeof window !== 'undefined' ? window : this);
