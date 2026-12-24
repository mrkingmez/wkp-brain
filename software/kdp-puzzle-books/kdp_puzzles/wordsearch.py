"""Word search. Each listed word must occur exactly once in the finished grid (all 8 directions
checked); filler letters are re-rolled if they form a blocklisted string."""
import random
import string
from .core import Puzzle, PuzzleGenerationError, FONT, FONT_B
from .wordlists import THEMES, BLOCKLIST, EXTRA_BLOCK

ALL_BLOCKED = BLOCKLIST + EXTRA_BLOCK

# level: (size, word count, directions, min word length, max word length)
DIRS_ALL = [(0, 1), (1, 0), (1, 1), (-1, 1), (0, -1), (-1, 0), (-1, -1), (1, -1)]
LEVEL_DEF = {
    "kids": (10, 7, DIRS_ALL[:2], 3, 6),
    "easy": (12, 9, DIRS_ALL[:2], 4, 8),
    "medium": (15, 12, DIRS_ALL[:4], 4, 10),
    "hard": (18, 16, DIRS_ALL, 5, 12),
    "expert": (21, 22, DIRS_ALL, 5, 14),
}
LEVELS = list(LEVEL_DEF)


def clean_theme(words):
    out = []
    for w in words:
        if not any(b in w or b in w[::-1] for b in BLOCKLIST) and w.isalpha():
            if w not in out:
                out.append(w)
    return out


def all_occurrences(grid, n, word):
    """Count occurrences of word in the grid over all 8 directions (a palindrome counts both ways once)."""
    cnt = 0
    L = len(word)
    for r in range(n):
        for c in range(n):
            for dr, dc in DIRS_ALL:
                er, ec = r + dr * (L - 1), c + dc * (L - 1)
                if not (0 <= er < n and 0 <= ec < n):
                    continue
                if all(grid[r + dr * k][c + dc * k] == word[k] for k in range(L)):
                    cnt += 1
    return cnt


def _bad_hit(grid, n, blocked=BLOCKLIST):
    """Cells of the first blocklisted string found reading in any of the 8 directions, else None."""
    for r in range(n):
        for c in range(n):
            for dr, dc in DIRS_ALL:
                for b in blocked:
                    L = len(b)
                    er, ec = r + dr * (L - 1), c + dc * (L - 1)
                    if not (0 <= er < n and 0 <= ec < n):
                        continue
                    if all(grid[r + dr * k][c + dc * k] == b[k] for k in range(L)):
                        return [(r + dr * k, c + dc * k) for k in range(L)]
    return None


def _bad_fill(grid, n, protected):
    return _bad_hit(grid, n) is not None


def _polish(g2, grid, n, words):
    """Clear every blocked string by changing filler letters only, using a private random source so the
    book's other puzzles stay exactly as they were. Returns the grid, or None if it cannot be cleared."""
    own = random.Random("".join("".join(row) for row in g2))
    out = [row[:] for row in g2]
    for _ in range(3000):
        hit = _bad_hit(out, n, ALL_BLOCKED)
        if not hit:
            if all(all_occurrences(out, n, w) == 1 for w in words):
                return out
            hit = [(a, b) for a in range(n) for b in range(n) if out[a][b] != g2[a][b]]
        free = [(a, b) for a, b in hit if not grid[a][b]]
        if not free:
            return None
        for a, b in free:
            out[a][b] = own.choice(string.ascii_uppercase)
    return None


def generate(rng, level, theme=None, max_tries=200):
    n, count, dirs, lo, hi = LEVEL_DEF[level]
    names = list(THEMES)
    for attempt in range(max_tries):
        tname = theme or rng.choice(names)
        pool = [w for w in clean_theme(THEMES[tname]) if lo <= len(w) <= min(hi, n)]
        if len(pool) < count:
            pool = [w for w in clean_theme(THEMES[tname]) if len(w) <= min(hi, n)]
        if len(pool) < count:
            raise PuzzleGenerationError(f"theme {tname} has too few words for {level}")
        rng.shuffle(pool)
        words = []
        for w in pool:
            if all(w not in o and o not in w and w[::-1] not in o and o[::-1] not in w for o in words):
                words.append(w)
            if len(words) == count:
                break
        if len(words) < count:
            continue
        words.sort(key=len, reverse=True)
        grid = [[""] * n for _ in range(n)]
        placed = {}
        ok = True
        for w in words:
            done = False
            for _ in range(300):
                dr, dc = rng.choice(dirs)
                r = rng.randrange(n)
                c = rng.randrange(n)
                er, ec = r + dr * (len(w) - 1), c + dc * (len(w) - 1)
                if not (0 <= er < n and 0 <= ec < n):
                    continue
                cells = [(r + dr * k, c + dc * k) for k in range(len(w))]
                if all(grid[a][b] in ("", w[k]) for k, (a, b) in enumerate(cells)):
                    for k, (a, b) in enumerate(cells):
                        grid[a][b] = w[k]
                    placed[w] = cells
                    done = True
                    break
            if not done:
                ok = False
                break
        if not ok:
            continue
        for fill_try in range(40):
            g2 = [row[:] for row in grid]
            for r in range(n):
                for c in range(n):
                    if not g2[r][c]:
                        g2[r][c] = rng.choice(string.ascii_uppercase)
            for _ in range(500):          # re-roll only the filler letters inside a bad string
                hit = _bad_hit(g2, n)
                free = [(a, b) for a, b in hit or [] if not grid[a][b]]
                if not free:
                    break
                for a_, b_ in free:
                    g2[a_][b_] = rng.choice(string.ascii_uppercase)
            if _bad_fill(g2, n, placed):
                continue
            if all(all_occurrences(g2, n, w) == 1 for w in words):
                clean = _polish(g2, grid, n, words)
                if clean is None:
                    raise PuzzleGenerationError(f"wordsearch {level}: blocked string inside the placed words")
                g = ["".join(row) for row in clean]
                p = Puzzle("wordsearch", level, {"n": n, "grid": g, "words": sorted(words), "theme": tname},
                           {"cells": {w: placed[w] for w in words}},
                           proof="each word occurs exactly once in all 8 directions; no blocklisted string in the grid")
                p.verified = verify(p)
                if p.verified:
                    return p
    raise PuzzleGenerationError(f"wordsearch {level}")


def verify(p):
    n = p.data["n"]
    g = p.data["grid"]
    grid = [list(r) for r in g]
    if _bad_hit(grid, n, ALL_BLOCKED):
        return False
    for w in p.data["words"]:
        if all_occurrences(grid, n, w) != 1:
            return False
        cells = p.solution["cells"][w]
        if "".join(grid[a][b] for a, b in cells) != w:
            return False
    return not _bad_fill(grid, n, None)


LIST_FS = 13  # word list type size; a large print book raises it


def draw(c, p, x, y, w, h, solution=False):
    d = p.data
    n = d["n"]
    words = d["words"]
    wl_cols = 3 if len(words) > 8 else 2
    rows_w = -(-len(words) // wl_cols)
    lf = LIST_FS
    lead = lf + 6
    wl_h = 0 if solution else rows_w * lead + lf + 17
    gridsz = min(w, h - wl_h)
    cell = gridsz / n
    ox = x + (w - gridsz) / 2
    oy = y + h - gridsz
    c.setFillGray(0)
    hl = set()
    if solution:
        for cells in p.solution["cells"].values():
            hl.update(tuple(t) for t in cells)
    c.setStrokeGray(0)
    c.setLineWidth(0.6)
    c.rect(ox, oy, gridsz, gridsz)
    fs = cell * 0.62
    for r in range(n):
        for col in range(n):
            if (r, col) in hl:
                c.setFillGray(0.78)
                c.rect(ox + col * cell, oy + (n - 1 - r) * cell, cell, cell, stroke=0, fill=1)
                c.setFillGray(0)
                c.setFont(FONT_B, fs)
            else:
                c.setFont(FONT if solution else FONT_B, fs)
            c.drawCentredString(ox + col * cell + cell / 2, oy + (n - 1 - r) * cell + cell / 2 - fs * 0.35, d["grid"][r][col])
    if solution:
        return
    c.setFont(FONT_B, lf)
    c.drawString(x, oy - lead, "Find these words:")
    c.setFont(FONT, lf)
    colw = w / wl_cols
    for i, wd in enumerate(words):
        cc, rr = divmod(i, rows_w)
        c.drawString(x + cc * colw, oy - 2 * lead - rr * lead, wd)


HOWTO = {
    "title": "Word Search",
    "text": ["Find every word in the list. Words are hidden in straight lines in the grid and every word appears exactly once.",
             "Kids and Easy levels: words run left to right or top to bottom. Medium: they can also run diagonally down and diagonally up. Hard and Expert: words can run in any of the 8 directions, including backward.",
             "Circle each word when you find it. Letters can be shared by two words."],
}
