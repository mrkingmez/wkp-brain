"""Cage-math arithmetic puzzle (Latin square + cages with target and operation)."""
from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B
from .futoshiki import latin_square

LEVELS_DEF = {  # level: (n, max cage size, ops)
    "kids": (4, 3, "+"),
    "easy": (4, 3, "+-x"),
    "medium": (5, 3, "+-x/"),
    "hard": (6, 4, "+-x/"),
    "expert": (6, 5, "+-x/"),
}
LEVELS = list(LEVELS_DEF)


def _eval_cage(vals, op):
    if op == "+":
        return sum(vals)
    if op == "x":
        r = 1
        for v in vals:
            r *= v
        return r
    if op == "-":
        return abs(vals[0] - vals[1])
    if op == "/":
        a, b = max(vals), min(vals)
        return a // b if a % b == 0 else -1
    return vals[0]


def count_solutions(n, cages, givens, limit=2):
    g = list(givens)
    cage_of = [None] * (n * n)
    for k, cg in enumerate(cages):
        for i in cg["cells"]:
            cage_of[i] = k
    fixed = [v != 0 for v in g]
    count = 0

    def cage_ok(k):
        cg = cages[k]
        vals = [g[i] for i in cg["cells"]]
        if all(vals):
            return _eval_cage(vals, cg["op"]) == cg["target"]
        part = [v for v in vals if v]
        if cg["op"] == "+" and sum(part) >= cg["target"]:
            return False
        if cg["op"] == "x":
            pr = 1
            for v in part:
                pr *= v
            if cg["target"] % pr:
                return False
        return True

    def ok(i, v):
        r, c = divmod(i, n)
        for k in range(n):
            if k != c and g[r * n + k] == v:
                return False
            if k != r and g[k * n + c] == v:
                return False
        return True

    def rec(i):
        nonlocal count
        if count >= limit:
            return
        if i == n * n:
            count += 1
            return
        cand = [g[i]] if fixed[i] else range(1, n + 1)
        for v in cand:
            keep = g[i]
            g[i] = 0
            good = ok(i, v)
            g[i] = keep
            if not good:
                continue
            g[i] = v
            if cage_ok(cage_of[i]):
                rec(i + 1)
            if not fixed[i]:
                g[i] = 0
    rec(0)
    return count


def _partition(rng, n, maxsize):
    owner = [-1] * (n * n)
    cages = []
    order = list(range(n * n))
    rng.shuffle(order)
    for s in order:
        if owner[s] != -1:
            continue
        k = len(cages)
        size = rng.choice([1, 2, 2, 2, 3, 3, 4, 5][:max(2, maxsize + 3)])
        size = min(size, maxsize)
        cells = [s]
        owner[s] = k
        while len(cells) < size:
            nb = []
            for i in cells:
                r, c = divmod(i, n)
                for rr, cc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= rr < n and 0 <= cc < n and owner[rr * n + cc] == -1:
                        nb.append(rr * n + cc)
            if not nb:
                break
            j = rng.choice(nb)
            owner[j] = k
            cells.append(j)
        cages.append(cells)
    return cages


def generate(rng, level):
    n, maxsize, ops = LEVELS_DEF[level]
    for _ in range(60):
        sol = latin_square(rng, n)
        cells_list = _partition(rng, n, maxsize)
        cages = []
        for cells in cells_list:
            vals = [sol[i] for i in cells]
            if len(cells) == 1:
                cages.append({"cells": cells, "op": "", "target": vals[0]})
                continue
            choices = []
            if "+" in ops:
                choices.append("+")
            if "x" in ops:
                choices.append("x")
            if len(cells) == 2:
                if "-" in ops:
                    choices.append("-")
                if "/" in ops and max(vals) % min(vals) == 0:
                    choices.append("/")
            op = rng.choice(choices)
            cages.append({"cells": sorted(cells), "op": op, "target": _eval_cage(vals, op)})
        givens = [0] * (n * n)
        for tries in range(25):
            if count_solutions(n, cages, givens) == 1:
                break
            # not unique: reveal one random cell and retest
            empties = [i for i in range(n * n) if not givens[i]]
            i = rng.choice(empties)
            givens[i] = sol[i]
        else:
            continue
        if sum(1 for x in givens if x) > max(2, n):
            continue
        p = Puzzle("cagemath", level, {"n": n, "cages": cages, "givens": givens}, {"grid": sol},
                   proof=f"exhaustive solver: exactly 1 solution; {len(cages)} cages; {sum(1 for x in givens if x)} extra givens")
        p.verified = verify(p)
        if p.verified:
            return p
    raise PuzzleGenerationError(f"cagemath {level}")


def simple_solvable(n, cages, givens):
    """Can a child finish it by looking at one row, column or cage at a time? No guessing."""
    import itertools
    giv = dict(givens) if isinstance(givens, dict) else {i: v for i, v in enumerate(givens) if v}
    dom = [{int(giv[i])} if i in giv else set(range(1, n + 1)) for i in range(n * n)]
    lines = [[r * n + c for c in range(n)] for r in range(n)] + [[r * n + c for r in range(n)] for c in range(n)]
    cons = [(ln, lambda t: len(set(t)) == n) for ln in lines]
    cons += [(cg["cells"], lambda t, cg=cg: _eval_cage(list(t), cg["op"]) == cg["target"]) for cg in cages]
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
    if p.level == "kids" and not simple_solvable(n, d["cages"], d["givens"]):
        return False
    s = p.solution["grid"]
    if count_solutions(n, d["cages"], d["givens"]) != 1:
        return False
    for cg in d["cages"]:
        if _eval_cage([s[i] for i in cg["cells"]], cg["op"]) != cg["target"]:
            return False
    return all(sorted(s[r * n:(r + 1) * n]) == list(range(1, n + 1)) and sorted(s[r::n]) == list(range(1, n + 1)) for r in range(n))


SYM = {"+": "+", "x": "×", "-": "-", "/": "÷", "": ""}


def draw(c, p, x, y, w, h, solution=False):
    d = p.data
    n = d["n"]
    cell = min(w, h) / n
    ox = x + (w - cell * n) / 2
    oy = y + (h - cell * n) / 2
    c.setStrokeGray(0)
    c.setFillGray(0)
    cage_of = {}
    for k, cg in enumerate(d["cages"]):
        for i in cg["cells"]:
            cage_of[i] = k
    c.setLineWidth(0.4)
    for r in range(n + 1):
        c.line(ox, oy + r * cell, ox + n * cell, oy + r * cell)
        c.line(ox + r * cell, oy, ox + r * cell, oy + n * cell)
    c.setLineWidth(2.4)
    for i in range(n * n):
        r, col = divmod(i, n)
        x0 = ox + col * cell
        y0 = oy + (n - 1 - r) * cell
        k = cage_of[i]
        if r == 0 or cage_of[i - n] != k:
            c.line(x0, y0 + cell, x0 + cell, y0 + cell)
        if r == n - 1 or cage_of[i + n] != k:
            c.line(x0, y0, x0 + cell, y0)
        if col == 0 or cage_of[i - 1] != k:
            c.line(x0, y0, x0, y0 + cell)
        if col == n - 1 or cage_of[i + 1] != k:
            c.line(x0 + cell, y0, x0 + cell, y0 + cell)
    for cg in d["cages"]:
        first = min(cg["cells"])
        r, col = divmod(first, n)
        c.setFont(FONT_B, cell * 0.26)
        label = f"{cg['target']}{SYM[cg['op']]}"
        c.drawString(ox + col * cell + cell * 0.07, oy + (n - r) * cell - cell * 0.27, label)
    for i in range(n * n):
        r, col = divmod(i, n)
        v = p.solution["grid"][i] if solution else d["givens"][i]
        if v:
            c.setFont(FONT_B if d["givens"][i] else FONT, cell * 0.5)
            c.drawCentredString(ox + col * cell + cell / 2, oy + (n - 1 - r) * cell + cell * 0.16, str(v))
    c.setLineWidth(1)


HOWTO = {
    "title": "Cage Math",
    "text": ["Fill the grid so every row and every column holds each number from 1 to the grid size exactly once.",
             "Heavy lines outline cages. The small number in the corner of a cage is its target and the sign tells how to combine the numbers inside: add, multiply, subtract (bigger minus smaller) or divide (bigger over smaller).",
             "Numbers may repeat inside a cage if they are not in the same row or column. A few boxes are filled in to start. Every puzzle has exactly one answer."],
}
