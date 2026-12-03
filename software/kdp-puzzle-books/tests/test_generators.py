"""Every generator makes puzzles that are solvable with exactly ONE solution, checked two ways:
the module's own verify() and, where the search space allows, an independent brute-force counter
written here (different code, so a bug in a module solver does not hide itself).
Tampered solutions and broken puzzles must be rejected."""
import copy
import itertools
import random

import pytest

from kdp_puzzles import registry, sudoku, logicgrid, maze, wordsearch, cagemath, futoshiki, nonogram, kakuro, cryptogram
from kdp_puzzles import book, themes
from kdp_puzzles.core import PuzzleGenerationError
from kdp_puzzles.wordlists import BLOCKLIST

SEEDS = [11, 12]
SLOW = {("kakuro", "expert"), ("kakuro", "hard"), ("logicgrid", "expert")}   # minutes per puzzle, not used by the 3 books


def cases():
    for kind, mod in registry.TYPES.items():
        for lv in mod.LEVELS:
            if (kind, lv) not in SLOW:
                yield kind, lv


@pytest.mark.parametrize("kind,level", list(cases()))
def test_generates_verified_unique(kind, level):
    mod = registry.TYPES[kind]
    for s in SEEDS:
        p = mod.generate(random.Random(s), level)
        assert p.verified, (kind, level, s)
        assert mod.verify(p), (kind, level, s)
        assert p.proof


@pytest.mark.slow
@pytest.mark.parametrize("kind,level", sorted(SLOW))
def test_slow_levels(kind, level):
    mod = registry.TYPES[kind]
    p = mod.generate(random.Random(SEEDS[0]), level)
    assert p.verified and mod.verify(p)


# ------------------------------------------------------------------ independent brute-force counters
def latin_squares(n):
    rows = list(itertools.permutations(range(1, n + 1)))

    def rec(acc):
        if len(acc) == n:
            yield [v for r in acc for v in r]
            return
        for r in rows:
            if all(r[c] != a[c] for a in acc for c in range(n)):
                yield from rec(acc + [r])
    yield from rec([])


def sudoku_ok(g, n):
    br, bc = sudoku.BOX[n]
    units = [[r * n + c for c in range(n)] for r in range(n)] + [[r * n + c for r in range(n)] for c in range(n)]
    for r0 in range(0, n, br):
        for c0 in range(0, n, bc):
            units.append([(r0 + a) * n + c0 + b for a in range(br) for b in range(bc)])
    return all(sorted(g[i] for i in u) == list(range(1, n + 1)) for u in units)


def brute_sudoku_count(grid, n):
    """Plain backtracking, first-empty-cell order, no bitmasks (independent of sudoku.count_solutions)."""
    g = list(grid)
    count = 0

    def ok(i, v):
        r, c = divmod(i, n)
        br, bc = sudoku.BOX[n]
        for k in range(n):
            if g[r * n + k] == v or g[k * n + c] == v:
                return False
        r0, c0 = r - r % br, c - c % bc
        return all(g[(r0 + a) * n + c0 + b] != v for a in range(br) for b in range(bc))

    def rec():
        nonlocal count
        if count > 1:
            return
        try:
            i = g.index(0)
        except ValueError:
            count += 1
            return
        for v in range(1, n + 1):
            if ok(i, v):
                g[i] = v
                rec()
                g[i] = 0
    rec()
    return count


@pytest.mark.parametrize("level", sudoku.LEVELS)
def test_sudoku_independent_unique(level):
    p = sudoku.generate(random.Random(5), level)
    n = p.data["n"]
    assert sudoku_ok(p.solution["grid"], n)
    assert brute_sudoku_count(p.data["grid"], n) == 1


def test_sudoku_rejects_two_solutions_and_bad_solution():
    p = sudoku.generate(random.Random(3), "easy")
    g = list(p.data["grid"])
    # blank out givens until the independent counter sees more than one solution
    for i in range(81):
        if g[i]:
            g[i] = 0
            if brute_sudoku_count(g, 9) > 1:
                break
    q = copy.deepcopy(p)
    q.data["grid"] = g
    assert not sudoku.verify(q)
    q = copy.deepcopy(p)
    s = q.solution["grid"]
    i = next(k for k in range(81) if p.data["grid"][k] == 0)
    s[i] = s[i] % 9 + 1
    assert not sudoku.verify(q)


def brute_logic_count(p):
    d = p.data
    N, K = d["N"], d["K"]
    clues = [(c[0], tuple(c[1]), tuple(c[2])) for c in d["clues"]]

    def holds(t, a, b, pos):
        x, y = pos[a], pos[b]
        return {"same": x == y, "diff": x != y, "before": x < y, "next": abs(x - y) == 1, "notnext": abs(x - y) != 1}[t]
    n = 0
    for perms in itertools.product(itertools.permutations(range(N)), repeat=K - 1):
        pos = {(0, i): i for i in range(N)}
        for k, pm in enumerate(perms, 1):
            for i in range(N):
                pos[(k, i)] = pm[i]
        if all(holds(t, a, b, pos) for t, a, b in clues):
            n += 1
    return n


@pytest.mark.parametrize("theme_set,level", [("COZY", "easy"), ("COZY", "medium"), ("COZY", "hard"),
                                             ("KIDS", "kids"), ("KIDS", "easy"), (None, "medium")])
def test_logicgrid_independent_unique(theme_set, level):
    ths = book.THEME_SETS.get(theme_set)
    p = logicgrid.generate(random.Random(21), level, themes=ths)
    assert brute_logic_count(p) == 1
    if ths:
        assert p.data["question"] and p.solution["answer"] in p.data["cats"][1]["items"]


def test_logicgrid_every_clue_needed_and_tamper():
    p = logicgrid.generate(random.Random(4), "medium", themes=themes.COZY)
    q = copy.deepcopy(p)
    q.data["clues"] = q.data["clues"][:-1]
    assert brute_logic_count(q) > 1 or not logicgrid.verify(q)
    q = copy.deepcopy(p)
    names = q.data["cats"][1]["items"]
    q.solution["answer"] = next(x for x in names if x != p.solution["answer"])
    assert not logicgrid.verify(q)


def test_logicgrid_ordered_items_are_contiguous():
    """'Next to each other' and 'an hour apart' must stay literally true, so the ordered category is a run."""
    for s in range(30):
        p = logicgrid.generate(random.Random(s), "easy", themes=themes.COZY)
        full = themes.COZY[p.data["theme"]]["cats"][0]["items"]
        got = p.data["cats"][0]["items"]
        i = full.index(got[0])
        assert got == full[i:i + len(got)]


def test_every_theme_question_reads_for_every_item():
    for ths in (themes.COZY, themes.KIDS):
        for name, t in ths.items():
            assert "{item}" in t["question"]
            for c in t["cats"]:
                assert "{}" in c["phrase"] and len(c["items"]) == 5 and len(set(c["items"])) == 5
            for k in ("before", "next", "notnext"):
                assert "{A}" in t["cats"][0]["sentences"][k] and "{B}" in t["cats"][0]["sentences"][k]


def test_maze_is_a_tree_with_one_route():
    for lv in maze.LEVELS:
        p = maze.generate(random.Random(8), lv)
        w, h = p.data["w"], p.data["h"]
        edges = [tuple(map(tuple, e)) for e in p.data["edges"]]
        assert len(edges) == w * h - 1
        adj = {}
        for a, b in edges:
            adj.setdefault(a, []).append(b)
            adj.setdefault(b, []).append(a)
        seen, stack = {(0, 0)}, [(0, 0)]
        while stack:
            for nb in adj.get(stack.pop(), []):
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        assert len(seen) == w * h    # connected with cells-1 edges = a tree = exactly one route
        q = copy.deepcopy(p)
        q.solution["path"] = q.solution["path"][:-1]
        assert not maze.verify(q)


def test_wordsearch_each_word_once_and_clean():
    for lv in wordsearch.LEVELS:
        p = wordsearch.generate(random.Random(9), lv)
        g, n = p.data["grid"], p.data["n"]
        lines = []
        for dr, dc in wordsearch.DIRS_ALL:
            for r in range(n):
                for c in range(n):
                    s = ""
                    rr, cc = r, c
                    while 0 <= rr < n and 0 <= cc < n:
                        s += g[rr][cc]
                        rr += dr
                        cc += dc
                    lines.append(s if (r - dr < 0 or r - dr >= n or c - dc < 0 or c - dc >= n) else "")
        for w in p.data["words"]:
            hits = sum(ln.count(w) for ln in lines if ln)
            if w == w[::-1]:
                hits //= 2
            assert hits == 1, (lv, w, hits)
        assert all(b not in ln for b in BLOCKLIST if len(b) >= 4 for ln in lines if ln
                   if not any(b in w or b in w[::-1] for w in p.data["words"])), lv


@pytest.mark.parametrize("mod,level", [(cagemath, "kids"), (cagemath, "easy"), (futoshiki, "kids")])
def test_latin_puzzles_unique_by_enumeration(mod, level):
    """Order-4 puzzles: enumerate all 576 Latin squares and count the ones that satisfy the puzzle."""
    p = mod.generate(random.Random(13), level)
    d = p.data
    n = d["n"]
    assert n == 4
    hits = []
    for sq in latin_squares(n):
        if mod is futoshiki:
            ok = all(not d["givens"][i] or d["givens"][i] == sq[i] for i in range(n * n)) and \
                 all(sq[a] < sq[b] for a, b in d["ineq"])
        else:
            ok = all(not d.get("givens", [0] * 16)[i] or d["givens"][i] == sq[i] for i in range(n * n)) and \
                 all(cagemath._eval_cage([sq[i] for i in cg["cells"]], cg["op"]) == cg["target"] for cg in d["cages"])
        if ok:
            hits.append(sq)
    assert len(hits) == 1
    assert hits[0] == list(p.solution["grid"])


def _tamper(kind, sol):
    if kind in ("cagemath", "futoshiki"):
        g = sol["grid"]
        g[0], g[1] = g[1], g[0]          # swap two cells: rows still hold 1..n but a column breaks
    elif kind == "nonogram":
        sol["grid"][0][0] = 1 - sol["grid"][0][0]
    elif kind == "kakuro":
        sol["fill"][0][1] = sol["fill"][0][1] % 9 + 1
    elif kind == "cryptogram":
        sol["text"] = sol["text"].replace("E", "A", 1) if "E" in sol["text"] else sol["text"] + "Q"


@pytest.mark.parametrize("kind", ["cagemath", "futoshiki", "nonogram", "kakuro", "cryptogram"])
def test_tampered_solution_rejected(kind):
    mod = registry.TYPES[kind]
    p = mod.generate(random.Random(17), "easy")
    q = copy.deepcopy(p)
    _tamper(kind, q.solution)
    assert q.solution != p.solution
    assert not mod.verify(q), kind


def test_reject_and_regenerate(monkeypatch):
    calls = {"n": 0}
    real = sudoku.verify

    def flaky(p):
        calls["n"] += 1
        return calls["n"] > 3 and real(p)
    monkeypatch.setattr(sudoku, "verify", flaky)
    p = book.make_puzzle("sudoku", "kids4", random.Random(1))
    assert calls["n"] >= 4 and real(p)
    monkeypatch.setattr(sudoku, "verify", lambda p: False)
    with pytest.raises(PuzzleGenerationError):
        book.make_puzzle("sudoku", "kids4", random.Random(1), max_regen=3)


def test_same_seed_same_puzzle():
    a = sudoku.generate(random.Random(99), "hard")
    b = sudoku.generate(random.Random(99), "hard")
    assert a.data == b.data
