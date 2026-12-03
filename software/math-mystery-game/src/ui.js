/* Math Mystery interface. Everything runs in this page. Nothing is sent anywhere.
   Progress is saved in localStorage on this device only. */
(function () {
  'use strict';
  var MM = window.MM, Art = window.MMArt;
  var CASES = window.__MM_CASES__ || [];
  var EDITION = window.__MM_EDITION__ || { id: 'full', name: 'Full pack', teasers: [] };
  var app = document.getElementById('app');
  var modalRoot = document.getElementById('modal');
  var KEY = 'mm.v1';

  // ---------- storage (safe if blocked) ----------
  var store = { games: {}, best: {} };
  try {
    var raw = window.localStorage.getItem(KEY);
    if (raw) {
      var parsed = JSON.parse(raw);
      if (parsed && typeof parsed === 'object') {
        store.games = (parsed.games && typeof parsed.games === 'object') ? parsed.games : {};
        store.best = (parsed.best && typeof parsed.best === 'object') ? parsed.best : {};
      }
    }
  } catch (e) { /* private mode or corrupt: start fresh */ }

  // Saved data is untrusted: rebuild every game from known-good pieces only.
  function int(x) { x = Math.floor(Number(x)); return isFinite(x) && x > 0 ? x : 0; }
  function cleanGame(c, g) {
    if (!g || typeof g !== 'object' || Array.isArray(g) || g.caseId !== c.id) return null;
    var out = MM.newGame(c);
    var solved = (g.solved && typeof g.solved === 'object') ? g.solved : {};
    var prog = (g.progress && typeof g.progress === 'object') ? g.progress : {};
    c.clues.forEach(function (cl) {
      var s = solved[cl.id], p = prog[cl.id];
      if (s && typeof s === 'object') {
        out.solved[cl.id] = { attempts: int(s.attempts), hints: Math.min(2, int(s.hints)),
          points: Math.min(MM.SCORE.clue, Math.max(MM.SCORE.floor, int(s.points))) };
        MM.clearedBy(c, cl).forEach(function (sid) { out.cleared[sid] = cl.id; });
      } else if (p && typeof p === 'object') {
        out.progress[cl.id] = { attempts: int(p.attempts), hints: Math.min(2, int(p.hints)) };
      }
    });
    var cl0 = (g.cleared && typeof g.cleared === 'object') ? g.cleared : {};
    c.suspects.forEach(function (s) {
      if (cl0[s.id] === 'accused' && s.id !== c.culprit && !out.cleared[s.id]) {
        out.cleared[s.id] = 'accused';
        out.wrongAccusations += 1;
        out.penalties += MM.SCORE.wrongAccuse;
      }
    });
    if (g.finished === true && !out.cleared[c.culprit]) { out.finished = true; out.accused = c.culprit; }
    return out;
  }
  Object.keys(store.best).forEach(function (k) {
    var n = Number(store.best[k]);
    if (isFinite(n) && n > 0 && n < 100000) store.best[k] = Math.floor(n); else delete store.best[k];
  });
  CASES.forEach(function (c) {
    var g = cleanGame(c, store.games[c.id]);
    if (g) store.games[c.id] = g; else delete store.games[c.id];
  });
  function persist() {
    try { window.localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) { /* ignore */ }
  }

  // ---------- small helpers ----------
  function esc(t) {
    return String(t).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function cap(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  function caseById(id) { return CASES.filter(function (c) { return c.id === id; })[0]; }
  function suspectById(c, id) { return c.suspects.filter(function (s) { return s.id === id; })[0]; }

  function gameFor(c) {
    var g = store.games[c.id];
    if (!g) {
      g = MM.newGame(c);
      store.games[c.id] = g;
    }
    return g;
  }
  function theme(c) {
    var r = document.documentElement.style;
    var t = c ? c.theme : { accent: '#e8731a', deep: '#3b1d0a', paper: '#f4dfb4' };
    r.setProperty('--accent', t.accent);
    r.setProperty('--deep', t.deep);
    r.setProperty('--paper', t.paper);
  }

  var view = { name: 'home', caseId: null, fresh: [] };

  function render() {
    closeModal(true);
    window.scrollTo(0, 0);
    if (view.name === 'home') { theme(null); renderHome(); }
    else {
      var c = caseById(view.caseId);
      theme(c);
      if (view.name === 'intro') renderIntro(c);
      else if (view.name === 'board') renderBoard(c);
      else if (view.name === 'win') renderWin(c);
    }
  }
  function go(name, caseId) { view = { name: name, caseId: caseId || null, fresh: [] }; render(); }

  // ---------- home ----------
  function renderHome() {
    document.title = 'Math Mystery: Case Files';
    var h = '<header class="home-hero"><div class="art">' + Art.scene('harvest') + '</div>' +
      '<div class="title-block"><span class="label stamp" style="color:#ffb27a;border-color:#ffb27a;mix-blend-mode:normal">Case files for young detectives</span>' +
      '<h1>Math <em>Mystery</em></h1>' +
      '<p>Solve the math. Read the evidence. Clear the innocent. Name the one who did it.</p></div></header>';
    h += '<section class="folders" aria-label="Case files">';
    CASES.forEach(function (c) {
      var g = store.games[c.id];
      var done = g && g.finished;
      var solved = g ? Object.keys(g.solved || {}).length : 0;
      var status = done ? 'Case closed' : (solved > 0 ? 'In progress: ' + solved + ' of ' + c.clues.length + ' clues' : 'New case');
      var best = store.best[c.id];
      var btn = done ? 'Open file' : (solved > 0 ? 'Continue' : 'Open case');
      h += '<article class="folder"><span class="no">Case ' + c.number + ' &middot; Grade ' + c.grade + '</span>' +
        '<h2>' + esc(c.title) + '</h2><p>' + esc(c.blurb) + '</p>' +
        '<div class="meta">' + esc(c.skills) + '</div>' +
        '<div class="row"><span class="best">' + esc(status) + (best ? ' &middot; Best ' + int(best) : '') + '</span>' +
        '<button class="btn small" data-act="open" data-id="' + esc(c.id) + '">' + btn + '</button></div></article>';
    });
    (EDITION.teasers || []).forEach(function (t) {
      h += '<article class="folder locked"><span class="no">Case ' + t.number + ' &middot; Grade ' + t.grade + '</span>' +
        '<h2>' + esc(t.title) + '</h2><p>' + esc(t.blurb) + '</p>' +
        '<div class="row"><span class="best">In the full pack</span>' +
        '<button class="btn small" disabled>Locked</button></div></article>';
    });
    h += '</section>';
    h += '<p class="foot"><b>' + esc(EDITION.name) + '.</b> Made for grades 3 to 5. Every clue is a real math problem and every answer is checked right here in the page. ' +
      'There are no accounts, no ads and no tracking. Your progress is saved on this device only.' +
      ' <button class="btn ghost small" data-act="reset-all" style="margin-left:6px">Erase my progress</button></p>';
    app.innerHTML = h;
  }

  // ---------- intro ----------
  function renderIntro(c) {
    document.title = c.title + ' | Math Mystery';
    var g = store.games[c.id];
    var h = '<div class="topbar"><button class="btn ghost small" data-act="home">&larr; Case files</button></div>' +
      '<div class="intro"><div class="scene">' + Art.scene(c.theme.name) + '</div>' +
      '<div class="paper-sheet"><span class="tape" style="top:-12px;left:30px;transform:rotate(-4deg)"></span>' +
      '<span class="label" style="color:var(--accent);filter:brightness(.8)">Case ' + c.number + ' &middot; Grade ' + c.grade + ' &middot; ' + esc(c.setting) + '</span>' +
      '<h1>' + esc(c.title) + '</h1>';
    c.intro.forEach(function (p) { h += '<p>' + esc(p) + '</p>'; });
    h += '<p class="label">Skills: ' + esc(c.skills) + '</p>' +
      '<div class="actions"><button class="btn" data-act="start" data-id="' + esc(c.id) + '">' +
      (g && !g.finished && Object.keys(g.solved).length ? 'Back to the case' : 'Open the case') + '</button></div></div></div>';
    app.innerHTML = h;
  }

  // ---------- board ----------
  function renderBoard(c) {
    var g = gameFor(c);
    var left = MM.remaining(c, g);
    var solvedCount = Object.keys(g.solved).length;
    var h = '<div class="topbar"><button class="btn ghost small" data-act="home">&larr; Case files</button>' +
      '<span class="spacer"></span>' +
      '<span class="chip" title="Clues solved">Clues <b>' + solvedCount + '/' + c.clues.length + '</b></span>' +
      '<span class="chip" title="Score so far">Score <b id="score">' + MM.score(c, g) + '</b></span>' +
      '<span class="chip" title="Hints used">Hints <b>' + MM.hintsUsed(g) + '</b></span></div>';
    h += '<div class="board"><section aria-label="Suspects"><h2 class="sect-title">Suspects <span class="label">' + left.length + ' still in the running</span></h2><div class="suspects">';
    var canAcc = MM.canAccuse(c, g);
    c.suspects.forEach(function (s) {
      var clearedBy = g.cleared[s.id];
      var isFresh = view.fresh.indexOf(s.id) >= 0;
      h += '<article class="sus' + (clearedBy ? ' cleared' : '') + (isFresh ? ' fresh' : '') + '" data-sus="' + esc(s.id) + '">' +
        '<div class="pic">' + Art.portrait(s.look, s.id) +
        (clearedBy ? '<div class="stampwrap"><span class="stamp">' + (clearedBy === 'accused' ? 'Not them' : 'Cleared') + '</span></div>' : '') + '</div>' +
        '<h3>' + esc(s.name) + '</h3><span class="role">' + esc(s.role) + '</span>';
      if (!clearedBy) h += '<p class="blurb">' + esc(s.blurb) + '</p>';
      h += '<ul class="facts">';
      Object.keys(c.factLabels).forEach(function (f) {
        h += '<li><span>' + esc(cap(c.factLabels[f])) + '</span><b>' + esc(s.facts[f]) + '</b></li>';
      });
      h += '</ul>';
      if (clearedBy && clearedBy !== 'accused') {
        var clue = MM.findClue(c, clearedBy);
        h += '<p class="why">' + esc(MM.reasonFor(c, clue, s)) + '</p>';
      }
      if (!clearedBy && canAcc) {
        h += '<button class="btn small accuse" data-act="accuse" data-id="' + esc(s.id) + '">Accuse ' + esc(s.name.replace(/^Dr\.\s+/, '').split(' ')[0]) + '</button>';
      }
      h += '</article>';
    });
    h += '</div>';
    h += '<div class="accuse-bar' + (canAcc ? ' ready' : '') + '">';
    if (g.finished) h += 'Case closed.';
    else if (canAcc) h += '<b>Two suspects left.</b> You can name the thief now. A wrong accusation costs ' + MM.SCORE.wrongAccuse + ' points. You can also solve more clues to be sure.';
    else h += 'Solve clues to clear suspects. When only two are left, you can make an accusation.';
    h += '</div></section>';

    h += '<aside aria-label="Clue sheets"><h2 class="sect-title">Clue sheets <span class="label">solve to read the evidence</span></h2><div class="cluelist">';
    c.clues.forEach(function (cl, i) {
      var done = !!g.solved[cl.id];
      h += '<button class="clue' + (done ? ' done' : '') + '" data-act="clue" data-id="' + esc(cl.id) + '">' +
        '<span class="num">' + (i + 1) + '</span><span><h3>' + esc(cl.title) + '</h3><span class="skill">' + esc(cl.skill) + '</span></span>' +
        '<span class="state">' + (done ? 'Solved +' + int(g.solved[cl.id].points) : 'Open') + '</span></button>';
    });
    h += '</div>';
    if (solvedCount) {
      h += '<div class="evidence"><h2 class="sect-title" style="margin-bottom:2px">Evidence board</h2>';
      c.clues.forEach(function (cl, i) {
        if (g.solved[cl.id]) h += '<div class="note"><span class="n">#' + (i + 1) + '</span> ' + esc(MM.fill(cl.tag, cl)) + '</div>';
      });
      h += '</div>';
    }
    h += '</aside></div>';
    app.innerHTML = h;
    document.title = c.title + ' | Math Mystery';
  }

  // ---------- win ----------
  function renderWin(c) {
    var g = gameFor(c);
    var culprit = suspectById(c, c.culprit);
    var sc = MM.score(c, g);
    var wrong = 0;
    Object.keys(g.solved).forEach(function (k) { wrong += g.solved[k].attempts; });
    var nextCase = CASES.filter(function (x) { return x.number === c.number + 1; })[0];
    var h = '<div class="topbar"><button class="btn ghost small" data-act="home">&larr; Case files</button></div><div class="win">' +
      '<div class="mugshot"><span class="tape" style="top:-12px;left:40%;transform:rotate(3deg)"></span><div class="pic">' + Art.portrait(culprit.look) + '</div>' +
      '<h2>' + esc(culprit.name) + '</h2><span class="label">' + esc(culprit.role) + '</span><span class="stamp">Case closed</span></div>' +
      '<div class="paper-sheet"><span class="label" style="color:var(--accent);filter:brightness(.8)">You solved it</span>' +
      '<h1>' + esc(c.title) + '</h1><div class="rank">' + esc(MM.rank(c, g)) + '</div>' +
      '<div class="scoreboard"><div><b>' + sc + '</b><span>of ' + MM.maxScore(c) + ' points</span></div>' +
      '<div><b>' + MM.hintsUsed(g) + '</b><span>hints used</span></div>' +
      '<div><b>' + wrong + '</b><span>wrong answers</span></div></div>';
    c.solution.forEach(function (p) { h += '<p>' + esc(p) + '</p>'; });
    h += '<div class="actions">';
    if (nextCase) h += '<button class="btn" data-act="open" data-id="' + esc(nextCase.id) + '">Next case</button>';
    else if (EDITION.teasers && EDITION.teasers.length) h += '<button class="btn" data-act="home">More cases in the full pack</button>';
    h += '<button class="btn paper" data-act="replay" data-id="' + esc(c.id) + '">Play this case again</button>' +
      '<button class="btn ghost" data-act="home">Case files</button></div></div></div>';
    app.innerHTML = h;
    document.title = 'Case closed: ' + c.title;
  }

  // ---------- modal plumbing ----------
  var modalOpener = null;
  var sheetCtx = null;   // active clue sheet state
  function openModal(html, cls) {
    modalOpener = document.activeElement;
    modalRoot.innerHTML = '<div class="veil ' + (cls || '') + '" data-veil="1"><div class="sheet" role="dialog" aria-modal="true">' + html + '</div></div>';
    app.setAttribute('inert', '');
    app.setAttribute('aria-hidden', 'true');
    var first = modalRoot.querySelector('button');
    if (first) first.focus();
  }
  function closeModal(silent) {
    if (!modalRoot.firstChild) { sheetCtx = null; return; }
    modalRoot.innerHTML = '';
    sheetCtx = null;
    app.removeAttribute('inert');
    app.removeAttribute('aria-hidden');
    if (!silent && modalOpener && document.body.contains(modalOpener)) modalOpener.focus();
  }

  // ---------- clue sheet ----------
  function openClue(c, clueId) {
    var g = gameFor(c);
    var clue = MM.findClue(c, clueId);
    if (!clue) return;
    sheetCtx = { c: c, g: g, clue: clue, buf: '', msg: '', bad: false, shake: false, hintTexts: [], revealed: !!g.solved[clueId] };
    var p = MM.clueProgress(g, clueId);
    for (var i = 0; i < p.hints; i++) sheetCtx.hintTexts.push(clue.hints[i]);
    if (g.solved[clueId]) { sheetCtx.hintTexts = clue.hints.slice(0, g.solved[clueId].hints); }
    openModal(sheetHtml());
  }

  function padKeys() {
    var k = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '.', '0', '/'];
    return k.map(function (x) { return '<button type="button" data-key="' + x + '" aria-label="' + (x === '.' ? 'point' : x === '/' ? 'slash' : x) + '">' + x + '</button>'; }).join('');
  }

  function sheetHtml() {
    var s = sheetCtx, c = s.c, g = s.g, clue = s.clue;
    var idx = c.clues.indexOf(clue) + 1;
    var h = '<button class="close" data-sheet="close" aria-label="Close clue sheet">&times;</button>' +
      '<span class="label" style="color:var(--accent);filter:brightness(.8)">Clue ' + idx + ' of ' + c.clues.length + ' &middot; ' + esc(clue.skill) + '</span>' +
      '<h2>' + esc(clue.title) + '</h2>';
    if (s.revealed) {
      var sol = g.solved[clue.id];
      var out = MM.clearedBy(c, clue).filter(function (sid) { return g.cleared[sid] === clue.id; });
      h += '<div class="reveal"><span class="stamp">Solved +' + int(sol.points) + '</span>' +
        '<p class="prompt">' + esc(clue.prompt) + '<br><b>Answer: ' + esc(clue.answer) + (clue.unit ? ' ' + esc(clue.unit) : '') + '</b></p>' +
        '<div class="tag">' + esc(MM.fill(clue.tag, clue)) + '</div>';
      if (out.length) {
        h += '<span class="label">Cleared by this clue</span><ul>';
        out.forEach(function (sid) {
          var su = suspectById(c, sid);
          h += '<li><b>' + esc(su.name) + '</b>. ' + esc(MM.reasonFor(c, clue, su)) + '</li>';
        });
        h += '</ul>';
      } else {
        h += '<p>This evidence did not clear anyone new. Everyone it points away from was already cleared.</p>';
      }
      h += '<button class="btn" data-sheet="back" style="width:100%">Back to the case board</button></div>';
      return h;
    }
    h += '<p class="prompt">' + esc(clue.prompt) + '</p>' +
      '<div class="readout"><div class="screen' + (s.shake ? ' shake' : '') + '" id="screen" role="status" aria-label="Your answer">' +
      (s.buf ? esc(s.buf) : '') + '<span class="caret"></span></div>' +
      (clue.unit ? '<span class="unit">' + esc(clue.unit) + '</span>' : '') + '</div>' +
      '<div class="pad">' + padKeys() +
      '<button type="button" class="erase" data-key="back" aria-label="Delete last digit">&#9003;</button>' +
      '<button type="button" class="erase" data-key="clear" aria-label="Clear answer" style="grid-column: span 2; font-size:20px">Clear</button>' +
      '<button type="button" class="wide" data-sheet="check">Check my answer</button></div>';
    var p = MM.clueProgress(g, clue.id);
    h += '<div class="hints">' +
      '<button class="btn paper small" data-sheet="hint"' + (p.hints >= 2 ? ' disabled' : '') + '>' +
      (p.hints === 0 ? 'Hint 1 (costs ' + MM.SCORE.hint1 + ')' : p.hints === 1 ? 'Hint 2 (costs ' + MM.SCORE.hint2 + ')' : 'No more hints') + '</button></div>';
    s.hintTexts.forEach(function (t, i) { h += '<p class="hinttext"><b>Hint ' + (i + 1) + '.</b> ' + esc(t) + '</p>'; });
    h += '<p class="msg' + (s.bad ? ' bad' : '') + '" aria-live="polite">' + esc(s.msg) + '</p>';
    h += '<p class="label" style="margin:6px 0 0">This clue is worth ' + MM.clueWorth(p) + ' points right now</p>';
    return h;
  }

  function refreshSheet() {
    var sheet = modalRoot.querySelector('.sheet');
    if (!sheet || !sheetCtx) return;
    sheet.innerHTML = sheetHtml();
    sheet.style.animation = 'none';
    var scr = document.getElementById('screen');
    if (sheetCtx.shake && scr) {
      scr.classList.remove('shake'); void scr.offsetWidth; scr.classList.add('shake');
    }
    sheetCtx.shake = false;
  }

  function typeKey(k) {
    var s = sheetCtx;
    if (!s || s.revealed) return;
    if (k === 'back') s.buf = s.buf.slice(0, -1);
    else if (k === 'clear') s.buf = '';
    else if (s.buf.length < 10) s.buf += k;
    s.msg = ''; s.bad = false;
    var scr = document.getElementById('screen');
    if (scr) scr.innerHTML = esc(s.buf) + '<span class="caret"></span>';
    var m = modalRoot.querySelector('.msg');
    if (m) { m.textContent = ''; m.classList.remove('bad'); }
  }

  function checkClue() {
    var s = sheetCtx;
    if (!s || s.revealed) return;
    var before = Object.keys(s.g.cleared);
    var res = MM.submit(s.c, s.g, s.clue.id, s.buf);
    if (!res.ok) {
      s.msg = res.error === 'not a number' ? 'Type a number first, then press Check.' : 'That does not work right now.';
      s.bad = true; s.shake = true;
    } else if (res.correct) {
      s.revealed = true;
      s.hintTexts = s.clue.hints.slice(0, s.g.solved[s.clue.id].hints);
      view.fresh = res.cleared.slice();
      persist();
    } else {
      s.msg = 'Not quite. Look at the problem again and try once more. That costs ' + MM.SCORE.wrong + ' points.';
      s.bad = true; s.shake = true; s.buf = '';
      persist();
    }
    refreshSheet();
    if (s.revealed) { var b = modalRoot.querySelector('[data-sheet="back"]'); if (b) b.focus(); }
  }

  function takeHint() {
    var s = sheetCtx;
    if (!s) return;
    var res = MM.useHint(s.c, s.g, s.clue.id);
    if (res.ok) { s.hintTexts.push(res.text); persist(); }
    refreshSheet();
  }

  // ---------- accusation ----------
  function confirmAccuse(c, sid) {
    var su = suspectById(c, sid);
    openModal('<span class="label">Make an accusation</span><h2>Accuse ' + esc(su.name) + '?</h2>' +
      '<p style="font-size:18px;line-height:1.45">If you are right, the case is closed. If you are wrong, you lose ' + MM.SCORE.wrongAccuse + ' points and ' + esc(su.name) + ' is cleared.</p>' +
      '<div class="row"><button class="btn" data-confirm="yes" data-id="' + esc(sid) + '">Yes, accuse</button>' +
      '<button class="btn paper" data-confirm="no">Not yet</button></div>', 'confirm');
  }
  function doAccuse(c, sid) {
    var g = gameFor(c);
    var res = MM.accuse(c, g, sid);
    persist();
    if (!res.ok) { closeModal(); return; }
    if (res.correct) {
      var sc = MM.score(c, g);
      if (!store.best[c.id] || sc > store.best[c.id]) store.best[c.id] = sc;
      persist();
      go('win', c.id);
    } else {
      view.fresh = [sid];
      closeModal(true);
      renderBoard(c);
      openModal('<span class="stamp">Wrong suspect</span><h2>Not them.</h2>' +
        '<p style="font-size:18px;line-height:1.45">' + esc(suspectById(c, sid).name) + ' is cleared. You lost ' + MM.SCORE.wrongAccuse + ' points. Look at the evidence board again. Only one suspect is left standing.</p>' +
        '<button class="btn" data-confirm="no" style="width:100%">Back to the board</button>', 'confirm');
    }
  }

  // ---------- events ----------
  app.addEventListener('click', function (e) {
    var t = e.target.closest('[data-act]');
    if (!t) return;
    var act = t.getAttribute('data-act'), id = t.getAttribute('data-id');
    var byId = (act === 'open' || act === 'start' || act === 'replay');
    var c = byId ? caseById(id) : caseById(view.caseId);
    if (act === 'home') go('home');
    else if (act === 'open') {
      var g = store.games[id];
      if (g && !g.finished && Object.keys(g.solved).length) go('board', id); else go('intro', id);
    }
    else if (act === 'start') { gameFor(c); persist(); go('board', id); }
    else if (act === 'clue') openClue(c, id);
    else if (act === 'accuse') confirmAccuse(c, id);
    else if (act === 'replay') { store.games[id] = MM.newGame(c); persist(); go('intro', id); }
    else if (act === 'reset-all') {
      confirmReset();
    }
  });

  function confirmReset() {
    openModal('<span class="label">Erase progress</span><h2>Start over?</h2>' +
      '<p style="font-size:18px;line-height:1.45">This erases every saved case and best score on this device.</p>' +
      '<div class="row"><button class="btn" data-confirm="reset">Erase it</button><button class="btn paper" data-confirm="no">Keep it</button></div>', 'confirm');
  }

  modalRoot.addEventListener('click', function (e) {
    var key = e.target.closest('[data-key]');
    if (key) { typeKey(key.getAttribute('data-key')); return; }
    var sh = e.target.closest('[data-sheet]');
    if (sh) {
      var a = sh.getAttribute('data-sheet');
      if (a === 'check') checkClue();
      else if (a === 'hint') takeHint();
      else if (a === 'close' || a === 'back') { closeSheet(); }
      return;
    }
    var cf = e.target.closest('[data-confirm]');
    if (cf) {
      var v = cf.getAttribute('data-confirm');
      if (v === 'yes') { var c = caseById(view.caseId); closeModal(true); doAccuse(c, cf.getAttribute('data-id')); }
      else if (v === 'reset') { store = { games: {}, best: {} }; persist(); closeModal(true); go('home'); }
      else { closeModal(); }
      return;
    }
    if (e.target.getAttribute && e.target.getAttribute('data-veil')) { if (sheetCtx) closeSheet(); else closeModal(); }
  });
  function closeSheet() {
    closeModal(true);
    if (view.name === 'board') renderBoard(caseById(view.caseId));
  }

  document.addEventListener('keydown', function (e) {
    if (!modalRoot.firstChild) return;
    if (e.key === 'Escape') { if (sheetCtx) closeSheet(); else closeModal(); return; }
    if (!sheetCtx || sheetCtx.revealed) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target;
    if (/^[0-9./]$/.test(e.key)) { e.preventDefault(); typeKey(e.key); }
    else if (e.key === 'Backspace') { e.preventDefault(); typeKey('back'); }
    else if (e.key === 'Enter' && !(t && t.tagName === 'BUTTON' && t.getAttribute('data-key'))) { e.preventDefault(); checkClue(); }
  });

  // First screen. Resume nothing automatically: kids start at the case files.
  render();
  // Small test hook so scripted play-throughs can read state. Read-only copy.
  window.__mmState = function () { return JSON.parse(JSON.stringify({ view: view, store: store })); };
})();
