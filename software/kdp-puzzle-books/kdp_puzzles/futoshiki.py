"""Futoshiki: Latin square with inequality signs between neighbours plus optional givens."""
from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B

LEVELS_DEF = {  # level: (n, min_givens, remove_givens_first, min_signs)
    "kids": (4, 4, False, 12),
    "easy": (5, 3, False, 16),
    "medium": (5, 1, True, 11),
    "hard": (6, 2, True, 28),
    "expert": (5, 0, True, 9),
}
LEVELS = list(LEVELS_DEF)


def latin_square(rng, n):
    g = [0] * (n * n)

    def rec(i):
        if i == n * n:
            return True
        r, c = divmod(i, n)
        vals = list(range(1, n + 1))
        rng.shuffle(vals)
        for v in vals:
            if all(g[r * n + k] != v for k in range(c)) and all(g[k * n + c] != v for k in range(r)):
                g[i] = v
                if rec(i + 1):
                    return True
        g[i] = 0
        return False
    rec(0)
    return g


def count_solutions(n, givens, ineq, limit=2):
    """ineq: list of (a, b) meaning cell a < cell b (flat indexes)."""
    g = list(givens)
    lt_after = {}   # cell -> list of (other, other_is_greater?) constraints checked when both set
    cons = [[] for _ in range(n * n)]
    for a, b in ineq:
        cons[max(a, b)].append((a, b))   # checked when the later (row-major) cell is placed
    count = 0
    fixed = [v != 0 for v in g]

    def ok(i, v):
        r, c = divmod(i, n)
        for k in range(n):
            if k != c and g[r * n + k] == v:
                return False
            if k != r and g[k * n + c] == v:
                return False
        for a, b in cons[i]:
            va = v if a == i else g[a]
            vb = v if b == i else g[b]
            if va and vb and not va < vb:
                return False
        return True

    # givens must be consistent
    for i in range(n * n):
        if fixed[i]:
            v = g[i]
            g[i] = 0
            if not ok(i, v):
                return 0
            g[i] = v

    def rec(i):
        nonlocal count
        if count >= limit:
            return
        if i == n * n:
            count += 1
            return
        if fixed[i]:
            # the constraints at i against earlier cells were verified when placed? check now
            v = g[i]
            g[i] = 0
            good = ok(i, v)
            g[i] = v
            if good:
                rec(i + 1)
            return
        for v in range(1, n + 1):
            if ok(i, v):
                g[i] = v
                rec(i + 1)
                g[i] = 0
    rec(0)
    return count


def generate(rng, level):
    n, min_g, giv_first, min_signs = LEVELS_DEF[level]
    for _ in range(50):
        sol = latin_square(rng, n)
        ineq = []
        for r in range(n):
            for c in range(n):
                i = r * n + c
                if c + 1 < n:
                    ineq.append((i, i + 1) if sol[i] < sol[i + 1] else (i + 1, i))
                if r + 1 < n:
                    ineq.append((i, i + n) if sol[i] < sol[i + n] else (i + n, i))
        givens = [0] * (n * n)
        if count_solutions(n, givens, ineq) != 1:
            cells = list(range(n * n))
            rng.shuffle(cells)
            for i in cells:
                givens[i] = sol[i]
                if count_solutions(n, givens, ineq) == 1:
                    break
            else:
                continue
        while sum(1 for x in givens if x) < min_g:
            i = rng.randrange(n * n)
            givens[i] = sol[i]
        # removal pass
        items = [("i", k) for k in range(len(ineq))] + [("g", i) for i in range(n * n) if givens[i]]
        rng.shuffle(items)
        if giv_first:
            items.sort(key=lambda t: 0 if t[0] == "g" else 1)
        ineq_on = [True] * len(ineq)
        for kind, k in items:
            if kind == "g":
                if sum(1 for x in givens if x) <= min_g:
                    continue
                keep = givens[k]
                givens[k] = 0
                cur = [ineq[j] for j in range(len(ineq)) if ineq_on[j]]
                if count_solutions(n, givens, cur) != 1:
                    givens[k] = keep
            else:
                if sum(ineq_on) <= min_signs:
                    continue
                ineq_on[k] = False
                cur = [ineq[j] for j in range(len(ineq)) if ineq_on[j]]
                if count_solutions(n, givens, cur) != 1:
                    ineq_on[k] = True
        final = [ineq[j] for j in range(len(ineq)) if ineq_on[j]]
        p = Puzzle("futoshiki", level, {"n": n, "givens": givens, "ineq": final}, {"grid": sol},
                   proof=f"exhaustive solver: exactly 1 solution; {sum(1 for x in givens if x)} givens, {len(final)} signs")
        p.verified = verify(p)
        if p.verified:
            return p
    raise PuzzleGenerationError(f"futoshiki {level}")


def simple_solvable(n, givens, ineq):
    """Can a child finish it by looking at one row, column or sign at a time? No guessing."""
    import itertools
    dom = [{givens[i]} if givens[i] else set(range(1, n + 1)) for i in range(n * n)]
    lines = [[r * n + c for c in range(n)] for r in range(n)] + [[r * n + c for r in range(n)] for c in range(n)]
    cons = [(ln, lambda t: len(set(t)) == n) for ln in lines]
    cons += [([a, b], lambda t: t[0] < t[1]) for a, b in ineq]
    changed = True
    while changed:
        changed = False
        for cells, ok in cons:
            sup = [set() for _ in cells]
            for t in itertools.product(*[dom[i] for i in cells]):
                if ok(t):
                    for k, v in enumerate(t):
                        sup[k].add(v)
            for k, i in enumerate(cells):
                if sup[k] != dom[i]:
                    dom[i] = sup[k]
                    changed = True
    return all(len(x) == 1 for x in dom)


def verify(p):
    d = p.data
    n = d["n"]
    s = p.solution["grid"]
    if p.level == "kids" and not simple_solvable(n, d["givens"], d["ineq"]):
        return False
    if count_solutions(n, d["givens"], d["ineq"]) != 1:
        return False
    if any(d["givens"][i] and d["givens"][i] != s[i] for i in range(n * n)):
        return False
    return all(s[a] < s[b] for a, b in d["ineq"]) and all(
        sorted(s[r * n:(r + 1) * n]) == list(range(1, n + 1)) and
        sorted(s[c::n]) == list(range(1, n + 1)) for r in range(n) for c in range(n))


def draw(c, p, x, y, w, h, solution=False):
    d = p.data
    n = d["n"]
    gap = 0.38
    cell = min(w, h) / (n + gap * (n - 1))
    pitch = cell * (1 + gap)
    total = cell * n + cell * gap * (n - 1)
    ox = x + (w - total) / 2
    oy = y + (h - total) / 2

    def cxy(i):
        r, col = divmod(i, n)
        return ox + col * pitch, oy + (n - 1 - r) * pitch
    c.setStrokeGray(0)
    c.setFillGray(0)
    s = p.solution["grid"]
    for i in range(n * n):
        px, py = cxy(i)
        c.setLineWidth(1.4)
        c.rect(px, py, cell, cell)
        v = s[i] if solution else d["givens"][i]
        if v:
            c.setFont(FONT_B if d["givens"][i] else FONT, cell * 0.6)
            c.drawCentredString(px + cell / 2, py + cell / 2 - cell * 0.21, str(v))
    for a, b in d["ineq"]:
        ax, ay = cxy(a)
        bx, by = cxy(b)
        # sign points toward the smaller cell: draw a small wedge '<' between a(smaller) and b
        mx, my = (ax + bx) / 2 + cell / 2, (ay + by) / 2 + cell / 2
        t = cell * 0.17
        c.setLineWidth(1.6)
        if ay == by:   # horizontal neighbours
            if ax < bx:   # a left of b, a < b : "<"
                c.line(mx + t, my + t, mx - t, my)
                c.line(mx - t, my, mx + t, my - t)
            else:         # a right of b, a < b : b < a read left to right: ">"
                c.line(mx - t, my + t, mx + t, my)
                c.line(mx + t, my, mx - t, my - t)
        else:         # vertical: a above b (higher y) with a < b : small end up -> "^" opening down
            if ay > by:
                c.line(mx - t, my - t, mx, my + t)
                c.line(mx, my + t, mx + t, my - t)
            else:
                c.line(mx - t, my + t, mx, my - t)
                c.line(mx, my - t, mx + t, my + t)
    c.setLineWidth(1)


HOWTO = {
    "title": "Futoshiki",
    "text": ["Fill the grid so every row and every column holds each number from 1 to the grid size exactly once.",
             "The signs between boxes point to the smaller number. A sign that opens toward a box means that box is the bigger one.",
             "Some boxes already hold a number. Every puzzle has exactly one answer."],
}
