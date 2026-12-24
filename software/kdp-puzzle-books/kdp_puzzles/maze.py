"""Perfect mazes (spanning tree): exactly one path between any two cells. Verified by BFS."""
from collections import deque
from .core import Puzzle, PuzzleGenerationError, FONT_B

SIZES = {"kids": (7, 9), "easy": (12, 16), "medium": (18, 24), "hard": (24, 32), "expert": (30, 40)}  # cols, rows
LEVELS = list(SIZES)


def generate(rng, level):
    w, h = SIZES[level]
    seen = {(0, 0)}
    stack = [(0, 0)]
    edges = set()
    while stack:
        r, c = stack[-1]
        nb = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= r + dr < h and 0 <= c + dc < w and (r + dr, c + dc) not in seen]
        if not nb:
            stack.pop()
            continue
        n = rng.choice(nb)
        seen.add(n)
        edges.add(frozenset(((r, c), n)))
        stack.append(n)
    # entrance at top of (0, a), exit at bottom of (h-1, b), chosen far apart
    a = rng.randrange(w)
    b = rng.randrange(w)
    start, goal = (0, a), (h - 1, b)
    path = solve(w, h, edges, start, goal)
    p = Puzzle("maze", level, {"w": w, "h": h, "edges": sorted(tuple(sorted(e)) for e in edges), "start": start, "goal": goal},
               {"path": path}, proof=f"spanning tree ({len(edges)} passages for {w*h} cells), unique path of {len(path)} cells")
    p.verified = verify(p)
    if not p.verified:
        raise PuzzleGenerationError("maze verify failed")
    return p


def solve(w, h, edges, start, goal):
    adj = {}
    for e in edges:
        a, b = tuple(e)
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    prev = {start: None}
    q = deque([start])
    while q:
        u = q.popleft()
        if u == goal:
            break
        for v in adj.get(u, []):
            if v not in prev:
                prev[v] = u
                q.append(v)
    if goal not in prev:
        return []
    out = []
    u = goal
    while u is not None:
        out.append(u)
        u = prev[u]
    return out[::-1]


def count_simple_paths(w, h, edges, start, goal, limit=2):
    """Independent check: DFS counting simple paths start->goal (tree => exactly 1)."""
    adj = {}
    for e in edges:
        a, b = tuple(e)
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    cnt = 0
    seen = {start}
    stack = [(start, iter(adj.get(start, [])))]
    while stack:
        u, it = stack[-1]
        if u == goal:
            cnt += 1
            if cnt >= limit:
                return cnt
            stack.pop()
            seen.discard(u)
            continue
        nxt = next(it, None)
        if nxt is None:
            stack.pop()
            seen.discard(u)
        elif nxt not in seen:
            seen.add(nxt)
            stack.append((nxt, iter(adj.get(nxt, []))))
    return cnt


def verify(p):
    d = p.data
    w, h = d["w"], d["h"]
    edges = {frozenset(map(tuple, e)) for e in d["edges"]}
    if len(edges) != w * h - 1:
        return False
    path = solve(w, h, edges, tuple(d["start"]), tuple(d["goal"]))
    if not path or path != [tuple(x) for x in p.solution["path"]]:
        return False
    return count_simple_paths(w, h, edges, tuple(d["start"]), tuple(d["goal"])) == 1


LABEL_FS = 9  # START and FINISH; a large print book raises it


def draw(c, p, x, y, w, h, solution=False):
    d = p.data
    cols, rows = d["w"], d["h"]
    cell = min(w / cols, (h - 16 - 2 * LABEL_FS) / rows)   # room for the START and FINISH labels
    ox = x + (w - cell * cols) / 2
    oy = y + (h - cell * rows) / 2
    edges = {frozenset(map(tuple, e)) for e in d["edges"]}
    start, goal = tuple(d["start"]), tuple(d["goal"])
    lw = 1.6 if cell > 12 else 1.1
    c.setLineWidth(lw)
    c.setStrokeGray(0)
    c.setLineCap(2)
    for r in range(rows):
        for col in range(cols):
            x0 = ox + col * cell
            y0 = oy + (rows - 1 - r) * cell
            # top wall
            if r == 0:
                if (r, col) != start:
                    c.line(x0, y0 + cell, x0 + cell, y0 + cell)
            elif frozenset(((r, col), (r - 1, col))) not in edges:
                c.line(x0, y0 + cell, x0 + cell, y0 + cell)
            if r == rows - 1:
                if (r, col) != goal:
                    c.line(x0, y0, x0 + cell, y0)
            elif frozenset(((r, col), (r + 1, col))) not in edges:
                c.line(x0, y0, x0 + cell, y0)
            if col == 0 or frozenset(((r, col), (r, col - 1))) not in edges:
                c.line(x0, y0, x0, y0 + cell)
            if col == cols - 1:
                c.line(x0 + cell, y0, x0 + cell, y0 + cell)
    c.setFont(FONT_B, LABEL_FS)
    c.setFillGray(0)
    sx = ox + start[1] * cell + cell / 2
    gx = ox + goal[1] * cell + cell / 2
    c.drawCentredString(sx, oy + rows * cell + 4, "START")
    c.drawCentredString(gx, oy - LABEL_FS - 2, "FINISH")
    if solution:
        c.setLineWidth(max(1.2, cell * 0.28))
        c.setStrokeGray(0.55)
        pts = [(ox + cc * cell + cell / 2, oy + (rows - 1 - rr) * cell + cell / 2) for rr, cc in p.solution["path"]]
        pts = [(pts[0][0], oy + rows * cell)] + pts + [(pts[-1][0], oy)]
        for a, b in zip(pts, pts[1:]):
            c.line(a[0], a[1], b[0], b[1])
    c.setStrokeGray(0)
    c.setLineWidth(1)


HOWTO = {
    "title": "Mazes",
    "text": ["Start at the opening marked START and draw a path to the opening marked FINISH without crossing any wall.",
             "Every maze has exactly one route from START to FINISH. Dead ends are everywhere, so use a pencil and back up when you hit one.",
             "Tip: try working backward from FINISH when you get stuck."],
}
