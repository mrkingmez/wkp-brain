"""Kakuro. Layout random, fill random, then uniqueness enforced by an exhaustive solver:
given digits (shown in white cells) are revealed from the answer until the solver finds exactly one
solution. Level controls grid size and the share of revealed digits allowed."""
from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B

# level: (rows, cols, max run, black density, max givens ratio)
LEVEL_DEF = {
    "kids": (6, 6, 4, 0.20, 0.40),
    "easy": (7, 7, 4, 0.22, 0.30),
    "medium": (7, 7, 5, 0.24, 0.25),
    "hard": (8, 8, 6, 0.25, 0.20),
    "expert": (9, 9, 7, 0.26, 0.15),
}
LEVELS = list(LEVEL_DEF)


def _runs(white, R, C):
    """Return list of runs (cells list, 'a' across or 'd' down) of length >= 2 and the set of lone white cells."""
    runs = []
    lone = set()
    for r in range(R):
        c = 0
        while c < C:
            if white[r][c]:
                s = c
                while c < C and white[r][c]:
                    c += 1
                if c - s >= 2:
                    runs.append(([(r, k) for k in range(s, c)], "a"))
                else:
                    lone.add((r, s))
            else:
                c += 1
    for c in range(C):
        r = 0
        while r < R:
            if white[r][c]:
                s = r
                while r < R and white[r][c]:
                    r += 1
                if r - s >= 2:
                    runs.append(([(k, c) for k in range(s, r)], "d"))
                else:
                    lone.add((s, c))
            else:
                r += 1
    return runs, lone


def _layout(rng, R, C, maxrun, dens):
    for _ in range(200):
        white = [[(r > 0 and c > 0 and rng.random() > dens) for c in range(C)] for r in range(R)]
        # break long runs
        for _ in range(8):
            changed = False
            runs, lone = _runs(white, R, C)
            for cells, _d in runs:
                if len(cells) > maxrun:
                    r, c = cells[rng.randrange(1, len(cells) - 1)] if len(cells) > 2 else cells[0]
                    white[r][c] = False
                    changed = True
            for (r, c) in lone:
                white[r][c] = False
                changed = True
            if not changed:
                break
        runs, lone = _runs(white, R, C)
        if lone or any(len(cs) > maxrun for cs, _ in runs):
            continue
        whites = sum(1 for r in range(R) for c in range(C) if white[r][c])
        if whites < R * C * 0.45:
            continue
        # every white cell must be in both an across and a down run
        inA = set(); inD = set()
        for cs, d in runs:
            (inA if d == "a" else inD).update(cs)
        if all(((r, c) in inA and (r, c) in inD) for r in range(R) for c in range(C) if white[r][c]):
            return white, runs
    return None, None


def _fill(rng, white, runs, R, C):
    cells = [(r, c) for r in range(R) for c in range(C) if white[r][c]]
    run_of = {}
    for ri, (cs, d) in enumerate(runs):
        for cell in cs:
            run_of.setdefault(cell, []).append(ri)
    g = {}

    def ok(cell, v):
        for ri in run_of[cell]:
            if any(g.get(o) == v for o in runs[ri][0]):
                return False
        return True

    def rec(i):
        if i == len(cells):
            return True
        cell = cells[i]
        vals = list(range(1, 10))
        rng.shuffle(vals)
        for v in vals:
            if ok(cell, v):
                g[cell] = v
                if rec(i + 1):
                    return True
                del g[cell]
        return False
    import sys
    sys.setrecursionlimit(5000)
    return g if rec(0) else None


def count_solutions(white_cells, runs, sums, givens, limit=2):
    """white_cells: list of cell; runs: list of cell-lists; sums: matching targets; givens: dict cell->digit."""
    run_of = {}
    for ri, cs in enumerate(runs):
        for cell in cs:
            run_of.setdefault(cell, []).append(ri)
    g = dict(givens)
    cnt = 0
    used = [0] * len(runs)       # bitmask of digits
    tot = [0] * len(runs)
    left = [len(cs) for cs in runs]
    for cell, v in g.items():
        for ri in run_of[cell]:
            if used[ri] >> v & 1:
                return 0
            used[ri] |= 1 << v
            tot[ri] += v
            left[ri] -= 1
    order = [c for c in white_cells if c not in g]

    def feasible(ri):
        if tot[ri] > sums[ri]:
            return False
        if left[ri] == 0:
            return tot[ri] == sums[ri]
        rem = sums[ri] - tot[ri]
        avail = [d for d in range(1, 10) if not used[ri] >> d & 1]
        if len(avail) < left[ri]:
            return False
        lo = sum(avail[:left[ri]])
        hi = sum(avail[-left[ri]:])
        return lo <= rem <= hi

    for ri in range(len(runs)):
        if not feasible(ri):
            return 0

    def rec(i):
        nonlocal cnt
        if cnt >= limit:
            return
        if i == len(order):
            cnt += 1
            return
        # MRV-lite: choose the remaining cell with the fewest candidates
        best, bv = None, None
        for j in range(i, len(order)):
            cell = order[j]
            vs = [v for v in range(1, 10) if all(not used[ri] >> v & 1 for ri in run_of[cell])]
            if bv is None or len(vs) < len(bv):
                best, bv, bj = cell, vs, j
                if len(vs) <= 1:
                    break
        if not bv:
            return
        order[i], order[bj] = order[bj], order[i]
        cell = order[i]
        for v in bv:
            good = True
            for ri in run_of[cell]:
                used[ri] |= 1 << v
                tot[ri] += v
                left[ri] -= 1
            if all(feasible(ri) for ri in run_of[cell]):
                g[cell] = v
                rec(i + 1)
                del g[cell]
            for ri in run_of[cell]:
                used[ri] &= ~(1 << v)
                tot[ri] -= v
                left[ri] += 1
            if cnt >= limit:
                break
        order[i], order[bj] = order[bj], order[i]
    rec(0)
    return cnt


def generate(rng, level, max_tries=300):
    R, C, maxrun, dens, gv = LEVEL_DEF[level]
    for _ in range(max_tries):
        white, runs = _layout(rng, R, C, maxrun, dens)
        if not white:
            continue
        fill = _fill(rng, white, runs, R, C)
        if not fill:
            continue
        run_cells = [cs for cs, _ in runs]
        sums = [sum(fill[c] for c in cs) for cs in run_cells]
        wc = [(r, c) for r in range(R) for c in range(C) if white[r][c]]
        givens = dict(fill)
        order = wc[:]
        rng.shuffle(order)
        for cell in order:           # strip digits while the answer stays unique
            keep = givens.pop(cell)
            if count_solutions(wc, run_cells, sums, givens) != 1:
                givens[cell] = keep
        extra = {"kids": 0.30, "easy": 0.18, "medium": 0.10, "hard": 0.04, "expert": 0.0}[level]
        spare = [c for c in wc if c not in givens]
        rng.shuffle(spare)
        for cell in spare[:int(extra * len(wc))]:
            givens[cell] = fill[cell]
        if len(givens) > gv * len(wc) + 2:
            continue
        # clue cells
        clues = {}
        for (cs, d), sm in zip(runs, sums):
            r0, c0 = cs[0]
            key = (r0, c0 - 1) if d == "a" else (r0 - 1, c0)
            clues.setdefault(key, {})["a" if d == "a" else "d"] = sm
        data = {"R": R, "C": C, "white": [[int(v) for v in row] for row in white],
                "clues": [[list(k), v.get("a"), v.get("d")] for k, v in sorted(clues.items())],
                "givens": [[list(k), v] for k, v in sorted(givens.items())]}
        p = Puzzle("kakuro", level, data, {"fill": [[list(k), v] for k, v in sorted(fill.items())]},
                   proof=f"exhaustive solver: exactly 1 solution with {len(givens)} revealed digits of {len(wc)} cells")
        p.verified = verify(p)
        if p.verified:
            return p
    raise PuzzleGenerationError(f"kakuro {level}")


def _rebuild(p):
    d = p.data
    R, C = d["R"], d["C"]
    white = [[bool(v) for v in row] for row in d["white"]]
    runs, lone = _runs(white, R, C)
    return white, runs, lone


def verify(p):
    d = p.data
    white, runs, lone = _rebuild(p)
    if lone:
        return False
    fill = {tuple(k): v for k, v in p.solution["fill"]}
    givens = {tuple(k): v for k, v in d["givens"]}
    clue = {tuple(k): (a, dn) for k, a, dn in d["clues"]}
    run_cells = [cs for cs, _ in runs]
    sums = []
    for cs, dr in runs:
        r0, c0 = cs[0]
        key = (r0, c0 - 1) if dr == "a" else (r0 - 1, c0)
        s = clue[key][0] if dr == "a" else clue[key][1]
        sums.append(s)
        vals = [fill[c] for c in cs]
        if len(set(vals)) != len(vals) or sum(vals) != s:
            return False
    wc = sorted(fill)
    if any(fill[k] != v for k, v in givens.items()):
        return False
    return count_solutions(wc, run_cells, sums, givens) == 1


def draw(c, p, x, y, w, h, solution=False):
    d = p.data
    R, C = d["R"], d["C"]
    cell = min(w / C, h / R)
    ox = x + (w - cell * C) / 2
    oy = y + (h - cell * R) / 2
    white = d["white"]
    clue = {tuple(k): (a, dn) for k, a, dn in d["clues"]}
    givens = {tuple(k): v for k, v in d["givens"]}
    fill = {tuple(k): v for k, v in p.solution["fill"]}
    c.setStrokeGray(0)
    c.setFillGray(0)
    for r in range(R):
        for col in range(C):
            x0 = ox + col * cell
            y0 = oy + (R - 1 - r) * cell
            if white[r][col]:
                c.setLineWidth(0.8)
                c.setFillGray(1)
                c.rect(x0, y0, cell, cell, stroke=1, fill=1)
                c.setFillGray(0)
                v = fill[(r, col)] if solution else givens.get((r, col))
                if v:
                    c.setFont(FONT_B if (r, col) in givens else FONT, cell * 0.55)
                    c.drawCentredString(x0 + cell / 2, y0 + cell * 0.27, str(v))
            else:
                c.setFillGray(0.12)
                c.rect(x0, y0, cell, cell, stroke=1, fill=1)
                a_dn = clue.get((r, col))
                if a_dn:
                    c.setStrokeGray(1)
                    c.setLineWidth(0.8)
                    c.line(x0, y0 + cell, x0 + cell, y0)
                    c.setStrokeGray(0)
                    c.setFillGray(1)
                    c.setFont(FONT_B, cell * 0.30)
                    if a_dn[0]:
                        c.drawRightString(x0 + cell - 2, y0 + cell * 0.66, str(a_dn[0]))
                    if a_dn[1]:
                        c.drawString(x0 + 2, y0 + cell * 0.10, str(a_dn[1]))
                    c.setFillGray(0)
    c.setLineWidth(1)


HOWTO = {
    "title": "Kakuro",
    "text": ["Kakuro is a crossword made of numbers. Fill each white box with a digit from 1 to 9.",
             "The number above the slash in a dark box is the total for the run of white boxes to its right. The number below the slash is the total for the run of white boxes below it.",
             "No digit may repeat inside one run. Some digits are given to start. Every puzzle has exactly one answer."],
}
