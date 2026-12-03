"""Nonograms (picross). Uniqueness proof: line-logic propagation alone must solve the grid to the
end. Propagation is sound, so a grid it completes has exactly one solution. Grids that need
guessing are discarded (so every puzzle can also be solved by pure logic)."""
from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B

LEVEL_DEF = {"kids": (5, 0.62), "easy": (10, 0.58), "medium": (15, 0.56), "hard": (20, 0.55), "expert": (25, 0.55)}
LEVELS = list(LEVEL_DEF)


def clues_of(line):
    out, run = [], 0
    for v in line:
        if v:
            run += 1
        elif run:
            out.append(run)
            run = 0
    if run:
        out.append(run)
    return out or [0]


def solve_line(clue, cells):
    """cells: list of -1 unknown, 0 white, 1 black. Returns refined list, or None if contradiction."""
    n = len(cells)
    blocks = [b for b in clue if b > 0]
    k = len(blocks)
    ext = list(cells) + [0]   # virtual white cell at the end
    m = n + 1
    F = [[False] * (k + 1) for _ in range(m + 2)]
    F[0][0] = True
    for i in range(m):
        for j in range(k + 1):
            if not F[i][j]:
                continue
            if ext[i] != 1:
                F[i + 1][j] = True
            if j < k:
                L = blocks[j]
                if i + L < m and all(ext[t] != 0 for t in range(i, i + L)) and ext[i + L] != 1:
                    F[i + L + 1][j + 1] = True
    if not F[m][k]:
        return None
    B = [[False] * (k + 1) for _ in range(m + 2)]
    B[m][k] = True
    for i in range(m - 1, -1, -1):
        for j in range(k + 1):
            ok = False
            if ext[i] != 1 and B[i + 1][j]:
                ok = True
            if not ok and j < k:
                L = blocks[j]
                if i + L < m and all(ext[t] != 0 for t in range(i, i + L)) and ext[i + L] != 1 and B[i + L + 1][j + 1]:
                    ok = True
            B[i][j] = ok
    can_w = [False] * n
    can_b = [False] * n
    for i in range(n):
        for j in range(k + 1):
            if F[i][j] and ext[i] != 1 and B[i + 1][j]:
                can_w[i] = True
    for i in range(m):
        for j in range(k):
            L = blocks[j]
            if F[i][j] and i + L < m and all(ext[t] != 0 for t in range(i, i + L)) and ext[i + L] != 1 and B[i + L + 1][j + 1]:
                for t in range(i, i + L):
                    if t < n:
                        can_b[t] = True
                if i + L < n:
                    can_w[i + L] = True
    out = []
    for i in range(n):
        if can_w[i] and can_b[i]:
            out.append(-1)
        elif can_b[i]:
            out.append(1)
        elif can_w[i]:
            out.append(0)
        else:
            return None
    return out


def logic_solve(rowc, colc):
    n_r, n_c = len(rowc), len(colc)
    g = [[-1] * n_c for _ in range(n_r)]
    changed = True
    while changed:
        changed = False
        for r in range(n_r):
            res = solve_line(rowc[r], g[r])
            if res is None:
                return None
            if res != g[r]:
                g[r] = res
                changed = True
        for c in range(n_c):
            col = [g[r][c] for r in range(n_r)]
            res = solve_line(colc[c], col)
            if res is None:
                return None
            if res != col:
                for r in range(n_r):
                    g[r][c] = res[r]
                changed = True
    return g


def _smooth(rng, n, dens):
    g = [[1 if rng.random() < dens else 0 for _ in range(n)] for _ in range(n)]
    for _ in range(2):
        h = [row[:] for row in g]
        for r in range(n):
            for c in range(n):
                tot = 0
                cnt = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        rr, cc = r + dr, c + dc
                        if 0 <= rr < n and 0 <= cc < n:
                            tot += g[rr][cc]
                            cnt += 1
                h[r][c] = 1 if tot * 2 > cnt or (tot * 2 == cnt and rng.random() < 0.5) else 0
        g = h
    # a little noise keeps lines varied (pure blobs have trivial clues)
    for r in range(n):
        for c in range(n):
            if rng.random() < 0.08:
                g[r][c] ^= 1
    return g


def generate(rng, level, max_tries=3000):
    n, dens = LEVEL_DEF[level]
    for _ in range(max_tries):
        g = _smooth(rng, n, dens) if n >= 10 else [[1 if rng.random() < dens else 0 for _ in range(n)] for _ in range(n)]
        rowc = [clues_of(r) for r in g]
        colc = [clues_of([g[r][c] for r in range(n)]) for c in range(n)]
        if any(rc == [0] for rc in rowc) or any(cc == [0] for cc in colc):
            continue
        s = logic_solve(rowc, colc)
        if s is not None and all(v != -1 for row in s for v in row):
            if [list(r) for r in s] != g:
                continue
            p = Puzzle("nonogram", level, {"n": n, "rows": rowc, "cols": colc}, {"grid": g},
                       proof="solved completely by line-logic propagation (sound), hence unique")
            p.verified = verify(p)
            if p.verified:
                return p
    raise PuzzleGenerationError(f"nonogram {level}")


def verify(p):
    d = p.data
    s = logic_solve(d["rows"], d["cols"])
    if s is None or any(v == -1 for row in s for v in row):
        return False
    g = p.solution["grid"]
    return s == g and [clues_of(r) for r in g] == d["rows"]


def draw(c, p, x, y, w, h, solution=False):
    d = p.data
    n = d["n"]
    maxr = 0 if solution else max(len(r) for r in d["rows"])
    maxc = 0 if solution else max(len(cc) for cc in d["cols"])
    cell = min(w / (n + maxr * 0.62), h / (n + maxc * 0.62))
    cell = min(cell, 34)
    fs = max(7.0, min(12, cell * 0.5))
    lw = maxr * fs * 1.25
    lh = maxc * fs * 1.25
    gw = cell * n
    ox = x + (w - (lw + gw)) / 2 + lw
    oy = y + (h - (lh + gw)) / 2
    top = oy + gw
    c.setStrokeGray(0)
    c.setFillGray(0)
    g = p.solution["grid"]
    for r in range(n):
        for col in range(n):
            if solution and g[r][col]:
                c.rect(ox + col * cell, oy + (n - 1 - r) * cell, cell, cell, stroke=0, fill=1)
    for k in range(n + 1):
        c.setLineWidth(1.6 if k % 5 == 0 else 0.4)
        c.line(ox, oy + k * cell, ox + gw, oy + k * cell)
        c.line(ox + k * cell, oy, ox + k * cell, oy + gw)
    c.setFont(FONT_B, fs)
    for r in range(0 if solution else n):
        cl = d["rows"][r]
        for i, v in enumerate(reversed(cl)):
            c.drawRightString(ox - 3 - i * fs * 1.25, oy + (n - 1 - r) * cell + cell / 2 - fs * 0.35, str(v))
    for col in range(0 if solution else n):
        cl = d["cols"][col]
        for i, v in enumerate(reversed(cl)):
            c.drawCentredString(ox + col * cell + cell / 2, top + 3 + i * fs * 1.25 + 1, str(v))
    c.setLineWidth(1)


HOWTO = {
    "title": "Nonograms (Picross)",
    "text": ["Each number outside the grid tells the length of a run of filled squares in that row or column. 3 2 means a run of 3 filled squares, at least one blank, then a run of 2.",
             "Fill squares that must be filled and mark squares that must stay blank. When the grid is done, the filled squares make a picture or pattern.",
             "Every puzzle can be solved by logic alone and has exactly one answer. The answer key shows the filled squares in black."],
}
