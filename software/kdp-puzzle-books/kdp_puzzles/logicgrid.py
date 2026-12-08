"""Logic grid puzzles. Category 0 is the ordered 'row' category (e.g. days). Solutions are
permutations of the other categories against it. Clues are always true in the hidden solution; the
generator adds clues until an exhaustive solver finds exactly one solution, then removes any clue
that is not needed. Every printed clue is re-checked by verify()."""
import itertools
from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B

THEMES = {
    "Weekend Market": {
        "intro": "Five friends each ran a stall at the market. Use the clues to match each day, seller, item and booth color.",
        "cats": [
            {"name": "Day", "items": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "phrase": "the {} stall", "ordered": True, "before": "earlier in the week than"},
            {"name": "Seller", "items": ["Maya", "Ben", "Ivy", "Omar", "Lila"], "phrase": "{}"},
            {"name": "Item", "items": ["honey", "soap", "candles", "bread", "jam"], "phrase": "the seller of {}"},
            {"name": "Booth", "items": ["red", "blue", "green", "yellow", "purple"], "phrase": "the {} booth"},
            {"name": "Town", "items": ["Ashford", "Brook", "Cedar", "Dunmore", "Elm"], "phrase": "the seller from {}"},
        ]},
    "Pet Parade": {
        "intro": "Five children entered their pets in the parade. Use the clues to match each child, pet, ribbon and place in line.",
        "cats": [
            {"name": "Place in line", "items": ["1st", "2nd", "3rd", "4th", "5th"], "phrase": "the {} in line", "ordered": True, "before": "ahead of"},
            {"name": "Child", "items": ["Noah", "Ella", "Sam", "Zoe", "Max"], "phrase": "{}"},
            {"name": "Pet", "items": ["cat", "dog", "parrot", "rabbit", "turtle"], "phrase": "the child with the {}"},
            {"name": "Ribbon", "items": ["gold", "silver", "pink", "orange", "white"], "phrase": "the one wearing the {} ribbon"},
            {"name": "Treat", "items": ["carrot", "biscuit", "seed", "lettuce", "fish"], "phrase": "the one who brought {}"},
        ]},
    "Space Crew": {
        "intro": "Five astronauts are heading to different planets. Use the clues to match each launch day, astronaut, planet and ship.",
        "cats": [
            {"name": "Launch", "items": ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5"], "phrase": "the {} launch", "ordered": True, "before": "launched before"},
            {"name": "Astronaut", "items": ["Rhea", "Jonas", "Priya", "Eli", "Tamsin"], "phrase": "{}"},
            {"name": "Planet", "items": ["Mars", "Venus", "Saturn", "Jupiter", "Neptune"], "phrase": "the astronaut bound for {}"},
            {"name": "Ship", "items": ["Comet", "Falcon", "Nova", "Pioneer", "Voyager"], "phrase": "the pilot of the {}"},
            {"name": "Snack", "items": ["apples", "crackers", "granola", "pretzels", "raisins"], "phrase": "the one packing {}"},
        ]},
}
LEVEL_DEF = {  # level: (items per category N, number of categories, allow ordering clues)
    "kids": (3, 3, False),
    "easy": (4, 3, True),
    "medium": (4, 4, True),
    "hard": (5, 4, True),
    "expert": (5, 5, True),
}
LEVELS = list(LEVEL_DEF)


def _holds(clue, pos):
    t = clue[0]
    a, b = clue[1], clue[2]
    if t == "same":
        return pos[a] == pos[b]
    if t == "diff":
        return pos[a] != pos[b]
    if t == "before":     # cat0-ordered: position of a earlier than b
        return pos[a] < pos[b]
    if t == "next":
        return abs(pos[a] - pos[b]) == 1
    if t == "notnext":
        return abs(pos[a] - pos[b]) != 1
    raise ValueError(t)


def count_solutions(N, K, clues, limit=2):
    """pos maps (cat, item) -> position index (= item index of category 0). Category 0 is identity."""
    by_cat = [[] for _ in range(K)]
    for cl in clues:
        by_cat[max(cl[1][0], cl[2][0])].append(cl)
    pos = {(0, i): i for i in range(N)}
    perms = list(itertools.permutations(range(N)))
    cnt = 0

    def rec(k):
        nonlocal cnt
        if cnt >= limit:
            return
        if k == K:
            cnt += 1
            return
        for pm in perms:
            for i in range(N):
                pos[(k, i)] = pm[i]
            if all(_holds(cl, pos) for cl in by_cat[k]):
                rec(k + 1)
                if cnt >= limit:
                    return
    # clues entirely in cat 0 (e.g. before between cat0 items) are not generated
    rec(1)
    return cnt


def _phrase(theme, ref):
    cat = theme["cats"][ref[0]]
    return cat["phrase"].format(cat["items"][ref[1]])


def _cap(s):
    return s[0].upper() + s[1:]


def clue_text(theme, clue):
    t, a, b = clue
    A, B = _phrase(theme, a), _phrase(theme, b)
    ca = theme["cats"][0]
    sent = ca.get("sentences", {})
    if t in sent:   # theme-written sentence templates read more naturally than the generic ones
        return _cap(sent[t].format(A=A, B=B))
    if t == "same":
        return f"{_cap(A)} is {B}." if a[0] != 0 and b[0] != 0 else f"{_cap(A)} is {B}."
    if t == "diff":
        return f"{_cap(A)} is not {B}."
    if t == "before":
        return f"{_cap(A)} is {ca['before']} {B}."
    if t == "next":
        return f"{_cap(A)} and {B} are next to each other in the order."
    if t == "notnext":
        return f"{_cap(A)} and {B} are not next to each other in the order."
    raise ValueError(t)


def generate(rng, level, theme_name=None, max_tries=400, themes=None, max_clues=None):
    N, K, ordering = LEVEL_DEF[level]
    themes = themes or THEMES
    for _ in range(max_tries):
        tname = theme_name or rng.choice(sorted(themes))
        theme0 = themes[tname]
        # sub-select N items per category, K categories (cat 0 first)
        cats = []
        q_item, q_answer = theme0.get("q_item"), theme0.get("q_answer")
        for ci in range(K):
            c = dict(theme0["cats"][ci])
            if ci == 0:   # ordered category: a contiguous run, so "next to each other" and "an hour apart" stay literally true
                starts = [s for s in range(len(c["items"]) - N + 1)
                          if q_item is None or q_item in c["items"][s:s + N]]
                s0 = rng.choice(starts)
                if c["items"][0] in ("first", "1st", "Day 1", "night 1", "1"):
                    s0 = starts[0]      # never start a count at "second" with no first
                idx = list(range(s0, s0 + N))
            else:
                idx = rng.sample(range(len(c["items"])), N)
                if ci == 1 and q_answer is not None:
                    want = c["items"].index(q_answer)
                    if want not in idx:
                        idx[rng.randrange(N)] = want
            c["items"] = [c["items"][i] for i in idx]
            cats.append(c)
        theme = {"intro": theme0["intro"], "cats": cats}
        sol = {(0, i): i for i in range(N)}
        for k in range(1, K):
            pm = list(range(N))
            rng.shuffle(pm)
            for i in range(N):
                sol[(k, i)] = pm[i]
        if q_item is not None:      # a case closer: the story fixes the time and the culprit
            slot = cats[0]["items"].index(q_item)
            who = cats[1]["items"].index(q_answer)
            other = next(i for i in range(N) if sol[(1, i)] == slot)
            sol[(1, other)], sol[(1, who)] = sol[(1, who)], slot
        refs = [(k, i) for k in range(K) for i in range(N)]

        def random_clue():
            while True:
                a, b = rng.sample(refs, 2)
                if a[0] == b[0]:
                    continue
                if a[0] == 0 and b[0] == 0:
                    continue
                kinds = ["same", "diff", "diff"]
                if ordering:
                    # ordering clues only make sense between items of non-0 categories (positions)
                    kinds += ["before", "next", "notnext"]
                t = rng.choice(kinds)
                if t == "same" and sol[a] != sol[b]:
                    continue
                if t == "diff" and sol[a] == sol[b]:
                    continue
                if t == "before" and not sol[a] < sol[b]:
                    continue
                if t == "next" and abs(sol[a] - sol[b]) != 1:
                    continue
                if t == "notnext" and abs(sol[a] - sol[b]) == 1:
                    continue
                if t in ("before", "next", "notnext") and (a[0] == 0 or b[0] == 0):
                    continue   # keep 'before' clues between the non-ordered categories for variety
                return (t, a, b)
        clues = []
        for _ in range(400):
            cl = random_clue()
            if cl in clues:
                continue
            clues.append(cl)
            if count_solutions(N, K, clues) == 1:
                break
        else:
            continue
        # prune redundant clues
        for cl in list(clues):
            rest = [x for x in clues if x != cl]
            if count_solutions(N, K, rest) == 1:
                clues = rest
        if len(clues) < N + 1:
            continue
        if max_clues and len(clues) > max_clues:
            continue
        if not solvable_by_deduction(N, K, clues):
            continue
        data = {"N": N, "K": K, "theme": tname, "intro": theme["intro"], "cats": cats,
                "clues": [list(map(lambda v: list(v) if isinstance(v, tuple) else v, cl)) for cl in clues]}
        solution = {"pos": {f"{k},{i}": v for (k, i), v in sol.items()}}
        if theme0.get("question"):
            qi = rng.randrange(N)                       # a cat-0 slot; its cat-1 match is the answer
            if q_item is not None:
                qi = cats[0]["items"].index(q_item)
            if gives_away(N, clues, qi):
                continue
            data["question"] = theme0["question"].format(item=cats[0]["items"][qi])
            data["question_slot"] = qi
            solution["answer"] = next(cats[1]["items"][i] for i in range(N) if sol[(1, i)] == qi)
        if theme0.get("sub"):
            data["sub"] = theme0["sub"]
        if theme0.get("closing"):
            data["closing"] = theme0["closing"]
        p = Puzzle("logicgrid", level, data, solution,
                   proof=f"exhaustive solver: exactly 1 solution; {len(clues)} clues, each needed")
        p.verified = verify(p)
        if p.verified:
            return p
    raise PuzzleGenerationError(f"logicgrid {level}")


def _clues(p):
    return [(c[0], tuple(c[1]), tuple(c[2])) for c in p.data["clues"]]


def verify(p):
    N, K = p.data["N"], p.data["K"]
    clues = _clues(p)
    pos = {tuple(map(int, k.split(","))): v for k, v in p.solution["pos"].items()}
    if not all(_holds(c, pos) for c in clues):
        return False
    if "question_slot" in p.data:
        qi = p.data["question_slot"]
        names = p.data["cats"][1]["items"]
        if p.solution.get("answer") not in names or pos[(1, names.index(p.solution["answer"]))] != qi:
            return False
    if count_solutions(N, K, clues) != 1:
        return False
    if not solvable_by_deduction(N, K, clues):
        return False
    # every clue necessary
    for cl in clues:
        if count_solutions(N, K, [x for x in clues if x != cl]) == 1:
            return False
    return True


def solvable_by_deduction(N, K, clues):
    """True if a person can finish the grid with no guessing: cross out what each clue forbids, use the
    one-per-row rule and carry matches across blocks. No trial and error anywhere."""
    cand = {(k, i): set(range(N)) for k in range(K) for i in range(N)}
    for i in range(N):
        cand[(0, i)] = {i}

    def ok(t, x, y):
        return {"same": x == y, "diff": x != y, "before": x < y, "next": abs(x - y) == 1,
                "notnext": abs(x - y) != 1}[t]
    changed = True
    while changed:
        changed = False
        for t, a, b in clues:            # one clue at a time
            for u, v, flip in ((a, b, False), (b, a, True)):
                keep = {x for x in cand[u]
                        if any((ok(t, y, x) if flip else ok(t, x, y)) and (t == "same" or x != y or u[0] != v[0]) for y in cand[v])}
                if keep != cand[u]:
                    cand[u] = keep
                    changed = True
        for k in range(1, K):
            for i in range(N):           # a settled item takes its slot away from the others
                if len(cand[(k, i)]) == 1:
                    for j in range(N):
                        if j != i and cand[(k, i)] <= cand[(k, j)]:
                            cand[(k, j)] -= cand[(k, i)]
                            changed = True
            for s in range(N):           # a slot only one item can take
                spots = [i for i in range(N) if s in cand[(k, i)]]
                if len(spots) == 1 and len(cand[(k, spots[0])]) > 1:
                    cand[(k, spots[0])] = {s}
                    changed = True
        if any(not v for v in cand.values()):
            return False
    return all(len(v) == 1 for v in cand.values())


def _pair_holds(t, va, vb):
    if t == "same":
        return va == vb
    if t == "diff":
        return va != vb
    if t == "before":
        return va < vb
    return (abs(va - vb) == 1) == (t == "next")


def gives_away(N, clues, qi):
    """True if any one or two clues, on their own, already force the answer to the question
    (which category-1 item sits at slot qi). Every grid is tested, whatever its size."""
    perms = list(itertools.permutations(range(N)))
    for pair in itertools.combinations(clues, 2):
        other = sorted({r[0] for cl in pair for r in cl[1:]} - {0, 1})
        if len(other) > 1:
            continue        # two clues spread over two other categories cannot pin category 1
        base = {(0, i): i for i in range(N)}
        found = set()
        for p1 in perms:
            for i in range(N):
                base[(1, i)] = p1[i]
            for p2 in (perms if other else [None]):
                if p2:
                    for i in range(N):
                        base[(other[0], i)] = p2[i]
                if all(_pair_holds(t, base[tuple(a)], base[tuple(b)]) for t, a, b in pair):
                    found.add(p1.index(qi))
                    break
            if len(found) > 1:
                break
        if len(found) == 1:
            return True
    return False


def text_height(p, w, fs=10):
    """Height in points the intro, clues and question need at font size fs and width w."""
    from reportlab.lib.utils import simpleSplit
    d = p.data
    lead = fs * (1.19 if fs >= 16 else 1.28)
    n = len(simpleSplit(d["intro"], FONT, fs, w)) * lead + 4 + lead * 1.1
    theme = {"cats": d["cats"]}
    for k, cl in enumerate(_clues(p), 1):
        n += len(simpleSplit(f"{k}. " + clue_text(theme, cl), FONT, fs, w - fs)) * lead
    if d.get("question"):
        n += 6 + len(simpleSplit("Question: " + d["question"], FONT_B, fs, w)) * lead
    return n


def grid_size(p, fs_label=7.5, cell=22):
    """(width, height) of the grid block including labels."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    d = p.data
    N, K, cats = d["N"], d["K"], d["cats"]
    lab_w = max(stringWidth(str(it), FONT, fs_label) for k in range(1, K) for it in cats[k]["items"]) + 6
    lab_h = max(stringWidth(str(it), FONT, fs_label) for k in range(0, K - 1) for it in cats[k]["items"]) + 6
    return lab_w + (K - 1) * N * cell, lab_h + (K - 1) * N * cell, lab_w, lab_h


def draw(c, p, x, y, w, h, solution=False, fs=10, fs_label=7.5, max_cell=22, parts="all"):
    """Draw inside the box (x, y, w, h), y is the bottom. parts: all, text (intro and clues only) or grid."""
    from reportlab.lib.utils import simpleSplit
    d = p.data
    N, K = d["N"], d["K"]
    cats = d["cats"]
    sol = {tuple(map(int, k.split(","))): v for k, v in p.solution["pos"].items()}
    theme = {"cats": cats}
    lead = fs * (1.19 if fs >= 16 else 1.28)
    c.setFillGray(0)
    yy = y + h - fs
    if not solution and parts in ("all", "text"):
        c.setFont(FONT, fs)
        for ln in simpleSplit(d["intro"], FONT, fs, w):
            c.drawString(x, yy, ln)
            yy -= lead
        yy -= 4
        c.setFont(FONT_B, fs * 1.05)
        c.drawString(x, yy, "Clues")
        yy -= lead * 1.1
        c.setFont(FONT, fs)
        for k, cl in enumerate(_clues(p), 1):
            for j, ln in enumerate(simpleSplit(f"{k}. " + clue_text(theme, cl), FONT, fs, w - fs)):
                c.drawString(x + (0 if j == 0 else fs), yy, ln)
                yy -= lead
        if d.get("question"):
            yy -= 6
            c.setFont(FONT_B, fs)
            for ln in simpleSplit("Question: " + d["question"], FONT_B, fs, w):
                c.drawString(x, yy, ln)
                yy -= lead
            c.setFont(FONT, fs)
        yy -= 8
    if parts == "text":
        if yy + 8 < y - 2:
            raise ValueError(f"clue list does not fit: {p.level} {len(d['clues'])} clues, short by {y - yy - 10:.0f} pt, box {h:.0f}")
        return
    if solution and d.get("question"):
        c.setFont(FONT_B, fs)
        c.drawString(x, y + 2, "Answer: " + p.solution["answer"])
        y += lead + 4
    _, _, lab_w, lab_h = grid_size(p, fs_label, 1)
    top = yy + fs if solution or parts == "grid" else yy
    avail_h = top - y
    cell = min((w - lab_w) / ((K - 1) * N), (avail_h - lab_h) / ((K - 1) * N), max_cell)
    if cell < max(9, fs_label * 1.1):
        raise ValueError("logic grid does not fit its box")
    gw = lab_w + (K - 1) * N * cell
    gx = x + (w - gw) / 2 + lab_w
    gy_top = top - lab_h
    c.setStrokeGray(0)
    c.setFont(FONT, fs_label)
    for cb in range(K - 1):
        for i in range(N):
            cx = gx + (cb * N + i) * cell + cell / 2
            c.saveState()
            c.translate(cx + fs_label * 0.35, gy_top + 3)
            c.rotate(90)
            c.drawString(0, 0, str(cats[cb]["items"][i]))
            c.restoreState()
    for rb in range(1, K):
        for i in range(N):
            ry = gy_top - ((rb - 1) * N + i) * cell - cell / 2 - fs_label * 0.35
            c.drawRightString(gx - 3, ry, str(cats[rb]["items"][i]))
    for rb in range(1, K):
        for cb in range(0, rb):
            bx = gx + cb * N * cell
            by = gy_top - (rb - 1) * N * cell - N * cell
            for i in range(N + 1):
                c.setLineWidth(1.4 if i in (0, N) else 0.4)
                c.line(bx, by + i * cell, bx + N * cell, by + i * cell)
                c.line(bx + i * cell, by, bx + i * cell, by + N * cell)
            if solution:
                for ri in range(N):
                    for ci in range(N):
                        if sol[(rb, ri)] == sol[(cb, ci)]:
                            c.setLineWidth(1.6)
                            c.circle(bx + ci * cell + cell / 2, by + (N - 1 - ri) * cell + cell / 2, cell * 0.3)
                        elif d.get("show_x"):
                            ox, oy = bx + ci * cell + cell * 0.3, by + (N - 1 - ri) * cell + cell * 0.3
                            c.setLineWidth(0.9)
                            c.line(ox, oy, ox + cell * 0.4, oy + cell * 0.4)
                            c.line(ox, oy + cell * 0.4, ox + cell * 0.4, oy)
    c.setLineWidth(1)



HOWTO = {
    "title": "Logic Grid Puzzles",
    "text": ["Each puzzle tells a short story and gives clues. Use the clues to work out who goes with what.",
             "Use the grid: put an X in a box when two things can NOT go together and an O when they DO. When you mark an O, every other box in that row and column of that block must get an X.",
             "Everything you need is in the clues. Every puzzle has exactly one answer and no guessing is needed. Day or place-in-line items are listed in order, so clues like 'earlier' and 'next to each other' refer to that order. The answers in the back show every match."],
}
