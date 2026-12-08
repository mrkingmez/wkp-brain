"""Sudoku 4x4, 6x6 (kids) and 9x9 (easy..expert). Unique by exhaustive solver.

Difficulty = hardest technique the logic solver needs:
 1 naked singles, 2 + hidden singles, 3 + naked pairs / pointing pairs,
 4 + box-line, hidden pairs, triples, X-wing, XY-wing (still no guessing), 5 = needs guessing.
"""
from itertools import combinations

from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B

BOX = {4: (2, 2), 6: (2, 3), 9: (3, 3)}   # box rows, box cols
SIZE_LEVELS = {  # level -> (n, target_grade, min_clues, max_clues)
    "kids4": (4, 1, 6, 10),
    "kids6": (6, 1, 14, 22),
    "easy": (9, 1, 34, 46),
    "medium": (9, 2, 28, 37),
    "hard": (9, 3, 23, 32),
    "expert": (9, 4, 17, 28),
}
LEVELS = list(SIZE_LEVELS)

_UCACHE = {}


def units(n):
    if n not in _UCACHE:
        br, bc = BOX[n]
        rows = [[r * n + c for c in range(n)] for r in range(n)]
        cols = [[r * n + c for r in range(n)] for c in range(n)]
        boxes = []
        for r0 in range(0, n, br):
            for c0 in range(0, n, bc):
                boxes.append([(r0 + dr) * n + c0 + dc for dr in range(br) for dc in range(bc)])
        peers = [set() for _ in range(n * n)]
        for u in rows + cols + boxes:
            for i in u:
                peers[i].update(u)
        for i in range(n * n):
            peers[i].discard(i)
        _UCACHE[n] = (rows, cols, boxes, peers)
    return _UCACHE[n]


def count_solutions(grid, n, limit=2):
    """Number of solutions (capped at limit). grid: flat list, 0 = empty."""
    rows, cols, boxes, peers = units(n)
    full = (1 << (n + 1)) - 2
    g = list(grid)
    box_of = [0] * (n * n)
    for bi, b in enumerate(boxes):
        for i in b:
            box_of[i] = bi
    R = [0] * n
    C = [0] * n
    B = [0] * n
    for i, v in enumerate(g):
        if v:
            r, c = divmod(i, n)
            bit = 1 << v
            if (R[r] | C[c] | B[box_of[i]]) & bit:
                return 0
            R[r] |= bit
            C[c] |= bit
            B[box_of[i]] |= bit
    count = 0

    def rec():
        nonlocal count
        best = -1
        bm = 0
        bk = 99
        for i in range(n * n):
            if g[i] == 0:
                r, c = divmod(i, n)
                m = full & ~(R[r] | C[c] | B[box_of[i]])
                k = bin(m).count("1")
                if k < bk:
                    bk, best, bm = k, i, m
                    if k == 0:
                        return
        if best < 0:
            count += 1
            return
        r, c = divmod(best, n)
        b = box_of[best]
        while bm and count < limit:
            bit = bm & -bm
            bm ^= bit
            g[best] = bit.bit_length() - 1
            R[r] |= bit
            C[c] |= bit
            B[b] |= bit
            rec()
            R[r] &= ~bit
            C[c] &= ~bit
            B[b] &= ~bit
            g[best] = 0
    rec()
    return count


def solve_one(grid, n, rng=None):
    """Return one solution (random value order if rng given) or None."""
    rows, cols, boxes, peers = units(n)
    g = list(grid)

    def ok_vals(i):
        used = {g[p] for p in peers[i]}
        return [v for v in range(1, n + 1) if v not in used]

    def rec():
        best, bv = -1, None
        for i in range(n * n):
            if g[i] == 0:
                vs = ok_vals(i)
                if bv is None or len(vs) < len(bv):
                    best, bv = i, vs
                    if not vs:
                        return False
        if best < 0:
            return True
        if rng:
            rng.shuffle(bv)
        for v in bv:
            g[best] = v
            if rec():
                return True
        g[best] = 0
        return False
    return g if rec() else None


def _advanced(n, g, cand):
    """One round of the Expert methods. True if any candidate was removed."""
    rows, cols, boxes, peers = units(n)
    prog = False

    def drop(cells, mask):
        nonlocal prog
        for j in cells:
            if g[j] == 0 and cand[j] & mask:
                cand[j] &= ~mask
                prog = True
    for u in rows + cols:                       # box-line reduction
        for v in range(1, n + 1):
            spots = [i for i in u if g[i] == 0 and cand[i] >> v & 1]
            for b in boxes:
                if len(spots) > 1 and all(i in b for i in spots):
                    drop([j for j in b if j not in u], 1 << v)
    for u in rows + cols + boxes:
        empt = [i for i in u if g[i] == 0]
        for k in (2, 3):
            for cells in combinations(empt, k):  # naked pairs and triples
                m = 0
                for i in cells:
                    m |= cand[i]
                if bin(m).count("1") == k:
                    drop([j for j in empt if j not in cells], m)
            vals = [v for v in range(1, n + 1) if any(cand[i] >> v & 1 for i in empt)]
            for vs in combinations(vals, k):     # hidden pairs and triples
                m = sum(1 << v for v in vs)
                cells = [i for i in empt if cand[i] & m]
                if len(cells) == k:
                    for i in cells:
                        if cand[i] & ~m:
                            cand[i] &= m
                            prog = True
    for lines, across in ((rows, cols), (cols, rows)):   # X-wing
        for v in range(1, n + 1):
            pos = [tuple(k for k, i in enumerate(ln) if g[i] == 0 and cand[i] >> v & 1) for ln in lines]
            for a, b in combinations(range(n), 2):
                if len(pos[a]) == 2 and pos[a] == pos[b]:
                    for k in pos[a]:
                        drop([j for j in across[k] if j not in lines[a] and j not in lines[b]], 1 << v)
    bi = [i for i in range(n * n) if g[i] == 0 and bin(cand[i]).count("1") == 2]
    for p in bi:                                 # XY-wing
        for q, r in combinations([i for i in bi if i in peers[p]], 2):
            z = cand[q] & cand[r]
            if (bin(z).count("1") == 1 and not z & cand[p] and bin(cand[p] & cand[q]).count("1") == 1
                    and bin(cand[p] & cand[r]).count("1") == 1 and cand[p] & cand[q] != cand[p] & cand[r]):
                drop([j for j in peers[q] & peers[r] if j not in (p, q, r)], z)
    return prog


def grade(grid, n):
    """Hardest technique level (1..5) needed; 5 means logic alone gets stuck."""
    rows, cols, boxes, peers = units(n)
    full = (1 << (n + 1)) - 2
    g = list(grid)
    cand = [0] * (n * n)
    for i in range(n * n):
        if g[i] == 0:
            m = full
            for p in peers[i]:
                if g[p]:
                    m &= ~(1 << g[p])
            cand[i] = m

    def place(i, v):
        g[i] = v
        cand[i] = 0
        for p in peers[i]:
            cand[p] &= ~(1 << v)
    hardest = 1
    while True:
        if all(g):
            return hardest
        prog = False
        for i in range(n * n):
            if g[i] == 0:
                if cand[i] == 0:
                    return 5
                if cand[i] & (cand[i] - 1) == 0:
                    place(i, cand[i].bit_length() - 1)
                    prog = True
        if prog:
            continue
        hardest = max(hardest, 2)
        for u in rows + cols + boxes:
            for v in range(1, n + 1):
                bit = 1 << v
                spots = [i for i in u if g[i] == 0 and cand[i] & bit]
                if len(spots) == 1:
                    place(spots[0], v)
                    prog = True
        if prog:
            continue
        hardest = max(hardest, 3)
        for u in rows + cols + boxes:
            empt = [i for i in u if g[i] == 0]
            for a in range(len(empt)):
                ia = empt[a]
                if bin(cand[ia]).count("1") != 2:
                    continue
                for b in range(a + 1, len(empt)):
                    ib = empt[b]
                    if cand[ib] == cand[ia]:
                        for j in empt:
                            if j != ia and j != ib and cand[j] & cand[ia]:
                                cand[j] &= ~cand[ia]
                                prog = True
        for b in boxes:
            for v in range(1, n + 1):
                bit = 1 << v
                spots = [i for i in b if g[i] == 0 and cand[i] & bit]
                if len(spots) < 2:
                    continue
                if len({i // n for i in spots}) == 1:
                    for j in rows[spots[0] // n]:
                        if j not in b and cand[j] & bit:
                            cand[j] &= ~bit
                            prog = True
                if len({i % n for i in spots}) == 1:
                    for j in cols[spots[0] % n]:
                        if j not in b and cand[j] & bit:
                            cand[j] &= ~bit
                            prog = True
        if prog:
            continue
        hardest = 4
        if _advanced(n, g, cand):
            continue
        return 5


def generate(rng, level, max_tries=1500):
    n, target, lo, hi = SIZE_LEVELS[level]
    for _ in range(max_tries):
        sol = solve_one([0] * (n * n), n, rng)
        g = list(sol)
        order = list(range(n * n))
        rng.shuffle(order)
        for i in order:
            if sum(1 for x in g if x) <= lo:
                break
            keep = g[i]
            g[i] = 0
            if count_solutions(g, n) != 1 or grade(g, n) > target:
                g[i] = keep
        clues = sum(1 for x in g if x)
        gr = grade(g, n)
        if gr == target and lo <= clues <= hi:
            p = Puzzle("sudoku", level, {"n": n, "grid": g, "grade": gr, "clues": clues}, {"grid": sol},
                       proof=f"exhaustive solver: exactly 1 solution; logic grade {gr}; {clues} clues")
            p.verified = verify(p)
            if p.verified:
                return p
    raise PuzzleGenerationError(f"sudoku {level}: no puzzle in {max_tries} tries")


def verify(p):
    n = p.data["n"]
    g = p.data["grid"]
    s = p.solution["grid"]
    if count_solutions(g, n) != 1:
        return False
    if any(g[i] and g[i] != s[i] for i in range(n * n)):
        return False
    return solve_one(g, n) == s


def draw(c, p, x, y, w, h, solution=False):
    n = p.data["n"]
    br, bc = BOX[n]
    cell = min(w, h) / n
    ox = x + (w - cell * n) / 2
    oy = y + (h - cell * n) / 2
    g = p.data["grid"]
    s = p.solution["grid"]
    c.setStrokeGray(0)
    for k in range(n + 1):
        c.setLineWidth(2.2 if k % br == 0 else 0.5)
        c.line(ox, oy + k * cell, ox + n * cell, oy + k * cell)
        c.setLineWidth(2.2 if k % bc == 0 else 0.5)
        c.line(ox + k * cell, oy, ox + k * cell, oy + n * cell)
    fs = cell * 0.62
    c.setFillGray(0)
    for i in range(n * n):
        r, cc = divmod(i, n)
        v = s[i] if solution else g[i]
        if not v:
            continue
        given = g[i] != 0
        c.setFont(FONT_B if (given or not solution) else FONT, fs)
        c.drawCentredString(ox + cc * cell + cell / 2, oy + (n - 1 - r) * cell + cell / 2 - fs * 0.35, str(v))
    c.setLineWidth(1)


HOWTO = {
    "title": "Sudoku",
    "text": ["Fill every empty box with a number so that each row, each column and each outlined box holds every number exactly once.",
             "4x4 grids use 1 to 4. 6x6 grids use 1 to 6 (outlined boxes are 2 rows by 3 columns). 9x9 grids use 1 to 9.",
             "Every puzzle has exactly one answer and it can be found by reasoning. You never need to guess."],
}
