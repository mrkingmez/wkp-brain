"""Book builder: config -> verified puzzles -> page plan -> interior PDF plus a manifest.

Page rules (KDP-SPECS.md): no-bleed trim size page, mirrored margins (inside = gutter side), every
margin at or above the KDP minimum for the page count, sequential page numbers (none drawn on page 1),
black ink only (DeviceGray), Bitstream Vera fonts embedded (TrueType subsets).
"""
import json
import math
import os
import random

from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas as rl_canvas

from . import registry, specs, themes
from .core import FONT, FONT_B, FONT_I, PuzzleGenerationError, register_fonts

PT = 72.0
THEME_SETS = {"COZY": themes.COZY, "KIDS": themes.KIDS}


# ----------------------------------------------------------------------------------------- puzzles
def make_puzzle(kind, level, rng, opts=None, max_regen=25):
    """Generate one puzzle and accept it only if an independent verify() pass says it is solvable with
    exactly one solution. Anything else is thrown away and regenerated."""
    mod = registry.TYPES[kind]
    opts = opts or {}
    last = None
    for _ in range(max_regen):
        try:
            if kind == "logicgrid":
                p = mod.generate(rng, level, themes=THEME_SETS[opts.get("themes", "COZY")],
                                 theme_name=opts.get("theme"), max_clues=opts.get("max_clues"))
            elif kind == "wordsearch" and opts.get("theme"):
                p = mod.generate(rng, level, theme=opts["theme"])
            else:
                p = mod.generate(rng, level)
        except PuzzleGenerationError as e:
            last = e
            continue
        if p.verified and mod.verify(p):
            return p
    raise PuzzleGenerationError(f"{kind} {level}: no verified puzzle after {max_regen} tries ({last})")


def _jsonable(o):
    if isinstance(o, dict):
        return {str(k): _jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple, set, frozenset)):
        return [_jsonable(v) for v in o]
    return o


# ------------------------------------------------------------------------------------------ layout
class Geometry:
    def __init__(self, cfg, pages):
        tw, th = specs.TRIMS[cfg["trim"]]
        if cfg.get("bleed"):
            raise ValueError("bleed interiors are not supported: puzzle pages print nothing to the edge")
        self.W, self.H = tw * PT, th * PT
        m = cfg.get("margins_in", {})
        self.inside = max(m.get("inside", 0.75), specs.gutter(pages)) * PT
        self.outside = max(m.get("outside", 0.5), specs.OUTSIDE_MIN_NO_BLEED) * PT
        self.top = max(m.get("top", 0.5), specs.TOP_BOTTOM_MIN_NO_BLEED) * PT
        self.bottom = max(m.get("bottom", 0.5), specs.TOP_BOTTOM_MIN_NO_BLEED) * PT
        self.folio_h = 22.0  # room for the page number inside the bottom margin line

    def box(self, page_no):
        """Live area for content (x, y, w, h). Odd pages are right-hand pages: the gutter is on the left."""
        left = self.inside if page_no % 2 == 1 else self.outside
        right = self.outside if page_no % 2 == 1 else self.inside
        x = left
        y = self.bottom + self.folio_h
        return x, y, self.W - left - right, self.H - self.top - y

    def folio_xy(self, page_no):
        x, _, w, _ = self.box(page_no)
        return x + w / 2, self.bottom + 4


def para(c, text, x, y, w, font=FONT, size=12, lead=None, gray=0):
    """Draw a wrapped paragraph starting at baseline y. Returns the next baseline."""
    lead = lead or size * 1.32
    c.setFont(font, size)
    c.setFillGray(gray)
    for ln in simpleSplit(text, font, size, w):
        c.drawString(x, y, ln)
        y -= lead
    return y


def centered(c, text, cx, y, font, size, w=None):
    c.setFont(font, size)
    lines = simpleSplit(text, font, size, w) if w else [text]
    for ln in lines:
        c.drawCentredString(cx, y, ln)
        y -= size * 1.25
    return y


# --------------------------------------------------------------------------------------- page kinds
def page_title(c, g, n, cfg, _):
    x, y, w, h = g.box(n)
    cx = x + w / 2
    yy = y + h * 0.68
    yy = centered(c, cfg["title"], cx, yy, FONT_B, cfg.get("title_size", 34), w)
    yy -= 14
    if cfg.get("subtitle"):
        yy = centered(c, cfg["subtitle"], cx, yy, FONT, 16, w * 0.85)
    c.setLineWidth(1.2)
    c.line(cx - 90, yy - 6, cx + 90, yy - 6)
    yy -= 40
    if cfg.get("series"):
        yy = centered(c, cfg["series"], cx, yy, FONT_I, 14, w)
    if cfg.get("author"):
        centered(c, cfg["author"], cx, y + h * 0.18, FONT, 16, w)


def page_copyright(c, g, n, cfg, _):
    x, y, w, h = g.box(n)
    holder = cfg["copyright_holder"]
    lines = [cfg["title"] + (": " + cfg["subtitle"] if cfg.get("subtitle") else ""),
             cfg.get("series", ""),
             "",
             f"Copyright © {cfg['year']} {holder}. All rights reserved.",
             "No part of this book may be copied, stored or shared in any form without written permission from the copyright holder, "
             "except short quotations in a review. You may photocopy puzzle pages for your own personal use.",
             "",
             "Every puzzle in this book was made by a computer program and then checked by a second program to make sure it has "
             "exactly one solution. The answers are in the back of the book.",
             "",
             "Set in Bitstream Vera. Copyright © 2003 by Bitstream, Inc. All Rights Reserved. Bitstream Vera is a trademark of Bitstream, Inc.",
             "",
             cfg.get("edition", "First edition"),
             "Independently published"]
    yy = y + h * 0.42
    for ln in lines:
        if not ln:
            yy -= 9
            continue
        yy = para(c, ln, x, yy, w, FONT, 10, 13.5)


def page_text(c, g, n, cfg, item):
    """A plain text page: heading plus paragraphs (welcome page, story pages)."""
    x, y, w, h = g.box(n)
    size = item.get("size", cfg.get("body_size", 13))
    yy = y + h - 30
    if item.get("kicker"):
        c.setFont(FONT_I, 13)
        c.drawString(x, yy, item["kicker"])
        yy -= 26
    yy = para(c, item["title"], x, yy, w, FONT_B, item.get("title_size", 24), 30)
    c.setLineWidth(1)
    c.line(x, yy + 12, x + w, yy + 12)
    yy -= 18
    for pgh in item["body"]:
        yy = para(c, pgh, x, yy, w, FONT, size, size * 1.45) - size * 0.7
    if yy < y:
        raise ValueError(f"text page '{item['title']}' overflows")


def page_howto(c, g, n, cfg, item):
    x, y, w, h = g.box(n)
    size = item.get("size", cfg.get("body_size", 13))
    yy = y + h - 30
    yy = para(c, item.get("title", "How to Play"), x, yy, w, FONT_B, 24, 30)
    c.setLineWidth(1)
    c.line(x, yy + 12, x + w, yy + 12)
    yy -= 14
    for kind in item["types"]:
        mod = registry.TYPES[kind]
        override = cfg.get("howto_text", {}).get(kind)
        title = (override or mod.HOWTO)["title"] if (override or {}).get("title") else mod.HOWTO["title"]
        text = (override or {}).get("text") or mod.HOWTO["text"]
        yy = para(c, title, x, yy, w, FONT_B, size + 4, (size + 4) * 1.3) - 2
        for t in text:
            yy = para(c, t, x, yy, w, FONT, size, size * 1.38) - size * 0.4
        levels = item.get("levels", {}).get(kind)
        if levels:
            yy -= 2
            yy = para(c, "Levels in this book", x, yy, w, FONT_B, size, size * 1.38)
            for lv in levels:
                desc = cfg.get("level_desc", {}).get(kind, {}).get(lv) or registry.LEVEL_DESC[kind][lv]
                yy = para(c, f"{registry.LEVEL_LABEL[lv]}: {desc}", x + 12, yy, w - 12, FONT, max(size - 1, cfg.get("min_size", 0)), max(size - 1, cfg.get("min_size", 0)) * 1.36)
        yy -= size
    if yy < y:
        raise ValueError(f"how-to page {item['types']} overflows")


def page_example(c, g, n, cfg, item):
    """A solved sample logic grid, so a first-time solver can see what a finished grid looks like."""
    x, y, w, h = g.box(n)
    p = item["_puzzle"]
    p.data["show_x"] = item.get("show_x", False)
    size = item.get("size", cfg.get("body_size", 13))
    yy = y + h - 30
    yy = para(c, item["title"], x, yy, w, FONT_B, 24, 30)
    c.line(x, yy + 12, x + w, yy + 12)
    yy -= 14
    for t in item["body"]:
        yy = para(c, t, x, yy, w, FONT, size, size * 1.38) - size * 0.4
    mod = registry.TYPES[p.kind]
    fs = max(size - 1, cfg.get("min_size", 0))
    need = mod.text_height(p, w, fs)
    half = yy - y - need - 22
    if half < 150:
        raise ValueError("solved example does not fit its page")
    mod.draw(c, p, x, y + half, w, yy - y - half, solution=False, fs=fs, parts="text")
    mod.draw(c, p, x, y, w, half - 6, solution=True, fs=fs, fs_label=max(11, cfg.get("min_size", 0)), max_cell=30, parts="grid")


def page_notes(c, g, n, cfg, item):
    x, y, w, h = g.box(n)
    yy = y + h - 30
    para(c, item.get("title", "Notes"), x, yy, w, FONT_B, 22, 28)
    c.setLineWidth(0.5)
    c.setStrokeGray(0.55)
    ly = yy - 40
    while ly > y + 10:
        c.line(x, ly, x + w, ly)
        ly -= 30
    c.setStrokeGray(0)


def header(c, g, n, cfg, label, right, sub=None):
    x, y, w, h = g.box(n)
    top = y + h
    c.setFillGray(0)
    c.setFont(FONT_B, 17)
    c.drawString(x, top - 17, label)
    hs = cfg.get("head_size", 13)       # 16 in the large print books
    c.setFont(FONT, hs)
    c.drawRightString(x + w, top - 16, right)
    c.setLineWidth(0.8)
    c.line(x, top - 25, x + w, top - 25)
    if sub:
        c.setFont(FONT_I, hs)
        c.drawString(x, top - 44, sub)
        return top - 54
    return top - 33


def page_puzzles(c, g, n, cfg, item):
    """item: {'slots': [puzzle entries], 'per_page': k, 'part': None|'text'|'grid'}"""
    x, y, w, h = g.box(n)
    ents = item["slots"]
    style = item.get("style", {})
    word = cfg.get("label", "Puzzle")
    if len(ents) == 1:
        e = ents[0]
        sub = (e["puzzle"].data.get("sub") or e["puzzle"].data.get("theme")) if e["kind"] == "logicgrid" else None
        if item.get("part") == "grid":
            sub = (sub + ", the grid") if sub else None
        top = header(c, g, n, cfg, f"{word} {e['num']}", _right(cfg, e), sub)
        _draw(c, e, x, y, w, top - y - 6, False, style, item.get("part"))
        return
    # several puzzles: a grid of cells, each with its own label line
    k = len(ents)
    cols = 2 if item["per_page"] >= 4 else 1   # two per page stack top and bottom: bigger grids
    rows = math.ceil(item["per_page"] / cols)
    top = y + h
    cw, ch = w / cols, h / rows
    for i, e in enumerate(ents):
        r, col = divmod(i, cols)
        cx, cy = x + col * cw, top - (r + 1) * ch
        c.setFont(FONT_B, cfg.get("cell_label_fs", 13))
        c.setFillGray(0)
        c.drawString(cx + 6, cy + ch - 15, f"{word} {e['num']}")
        c.setFont(FONT, cfg.get("cell_sub_fs", 11))
        c.drawRightString(cx + cw - 6, cy + ch - 15, _right(cfg, e))
        _draw(c, e, cx + 10, cy + 10, cw - 20, ch - 34, False, style, None)


def _right(cfg, e):
    lv = registry.LEVEL_LABEL[e["level"]]
    return f"{registry.NAMES[e['kind']]}, {lv}" if cfg.get("show_type") else lv


def _draw(c, e, x, y, w, h, solution, style, part):
    mod = registry.TYPES[e["kind"]]
    if e["kind"] == "logicgrid":
        kw = dict(fs=style.get("fs", 12), fs_label=style.get("fs_label", 9), max_cell=style.get("max_cell", 26))
        if part:
            kw["parts"] = part
        if part == "grid" and not solution:
            gw, gh, _, _ = mod.grid_size(e["puzzle"], kw["fs_label"], kw["max_cell"])
            mod.draw(c, e["puzzle"], x, y + max(0, h - gh - 20), w, min(h, gh + 20), solution=False, **kw)
            notes_top = y + max(0, h - gh - 20) - 24
            if notes_top - y < 58:          # no room for at least two ruled lines: no bare heading
                return
            c.setFont(FONT_B, 13)
            c.drawString(x, notes_top, "Notes")
            c.setLineWidth(0.5)
            c.setStrokeGray(0.55)
            ly = notes_top - 26
            while ly > y + 6:
                c.line(x, ly, x + w, ly)
                ly -= 26
            c.setStrokeGray(0)
            return
        mod.draw(c, e["puzzle"], x, y, w, h, solution=solution, **kw)
    else:
        mod.draw(c, e["puzzle"], x, y, w, h, solution=solution)


def logic_key(c, p, x, y, w, h, fs=10):
    """Answer table: one row per person (category 1), one column per other category."""
    d = p.data
    N, K, cats = d["N"], d["K"], d["cats"]
    pos = {tuple(map(int, k.split(","))): v for k, v in p.solution["pos"].items()}
    order = [1] + [k for k in range(K) if k != 1]
    table = [[cats[k]["name"] for k in order]]
    for i in range(N):
        slot = pos[(1, i)]
        table.append([str(next(cats[k]["items"][t] for t in range(N) if pos[(k, t)] == slot)) for k in order])
    while True:      # shrink only if the widest words cannot sit side by side
        widths = [max(stringWidth(r[j], FONT_B if n == 0 else FONT, fs) for n, r in enumerate(table)) for j in range(K)]
        if sum(widths) + 7 * (K - 1) <= w or fs <= 8:
            break
        fs -= 0.5
    gap = min(30, (w - sum(widths)) / max(1, K - 1))
    xs = [x + sum(widths[:j]) + gap * j for j in range(K)]
    lead = fs * 1.4
    yy = y + h - fs
    for n, row in enumerate(table):
        c.setFont(FONT_B if n == 0 else FONT, fs)
        for j, t in enumerate(row):
            c.drawString(xs[j], yy, t)
        if n == 0:
            c.setLineWidth(0.5)
            c.line(x, yy - 4, x + w, yy - 4)
            yy -= 4
        yy -= lead
    if d.get("question"):
        c.setFont(FONT_B, fs)
        c.drawString(x, yy - 2, "Answer: " + p.solution["answer"])
        yy -= lead
    if d.get("closing"):
        yy = para(c, d["closing"], x, yy - 2, w, FONT_I, fs, fs * 1.25)
    if yy + fs * 1.4 < y - 4:
        raise ValueError("answer table does not fit its box")


def page_keys(c, g, n, cfg, item):
    x, y, w, h = g.box(n)
    word = cfg.get("label", "Puzzle")
    top = header(c, g, n, cfg, item["title"], item.get("right", ""))
    ents = item["slots"]
    cols, rows = item["grid"]
    cw, ch = w / cols, (top - y) / rows
    for i, e in enumerate(ents):
        r, col = divmod(i, cols)
        cx, cy = x + col * cw, top - (r + 1) * ch
        c.setFont(FONT_B, cfg.get("key_head_fs", 11))
        c.setFillGray(0)
        c.drawString(cx + 4, cy + ch - 13, f"{word} {e['num']}")
        c.setFont(FONT, cfg.get("key_page_fs", 9))
        c.drawRightString(cx + cw - 4, cy + ch - 13, f"page {e['page']}")
        bx, by, bw, bh = cx + 8, cy + 6, cw - 16, ch - 26 - max(0, cfg.get("key_head_fs", 11) - 11)
        if e["kind"] == "logicgrid":
            logic_key(c, e["puzzle"], bx, by, bw, bh, fs=item.get("fs", 10))
        else:
            _draw(c, e, bx, by, bw, bh, True, {}, None)


KINDS = {"title": page_title, "copyright": page_copyright, "text": page_text, "howto": page_howto,
         "example": page_example, "notes": page_notes, "puzzles": page_puzzles, "keys": page_keys}


# ------------------------------------------------------------------------------------------ planning
KEY_GRID = {  # (kind, level) or kind -> (cols, rows) of answer slots on a key page
    ("sudoku", "kids4"): (4, 4), ("sudoku", "kids6"): (3, 3), "sudoku": (4, 4),
    "logicgrid": (2, 4), "maze": (2, 2), "wordsearch": (2, 2), "cagemath": (4, 4), "futoshiki": (4, 4),
    "kakuro": (3, 3), "nonogram": (3, 3), "cryptogram": (1, 6),
}


def key_grid(kind, level, cfg):
    ov = cfg.get("key_grid", {})
    for k in (f"{kind}:{level}", kind):
        if k in ov:
            return tuple(ov[k])
    return KEY_GRID.get((kind, level)) or KEY_GRID[kind]


def expand_sections(cfg):
    """'sections' as written, or one section per entry of 'cases' built from 'case_blocks'. A block whose
    opts.theme is '$case' takes the case's theme, so each case's logic grids tell that case's story."""
    if "cases" not in cfg:
        return cfg["sections"]
    out = []
    for case in cfg["cases"]:
        story = {"page": "text", "kicker": case.get("kicker"), "title": case["title"], "body": case["body"],
                 "size": case.get("size", cfg.get("body_size", 13))}
        blocks = []
        for b in cfg["case_blocks"]:
            b = json.loads(json.dumps(b))
            th = b.get("opts", {}).get("theme", "")
            if th.startswith("$case:"):            # logic grid file number N of this case
                b["opts"]["theme"] = case["files"][int(th[6:]) - 1]
            elif th == "$words":
                b["opts"]["theme"] = case["words"]
            blocks.append(b)
        out.append({"pages": [story], "blocks": blocks})
    return out


def _deal(cfg, blk, count, rng):
    """Deal logic grid stories so every story is used once before any story comes back."""
    opts = blk.get("opts") or {}
    if blk["type"] != "logicgrid" or opts.get("theme") or not cfg.get("deal_themes"):
        return [opts] * count
    names = sorted(THEME_SETS[opts.get("themes", "COZY")])
    random.Random(cfg["seed"] + 11).shuffle(names)
    start = cfg.setdefault("_dealt", 0)
    cfg["_dealt"] = start + count
    return [dict(opts, theme=names[(start + i) % len(names)]) for i in range(count)]


def plan_book(cfg, log=print):
    """Return (pages, entries). pages: list of page dicts in order. entries: puzzle entries."""
    register_fonts()
    cfg = dict(cfg)
    cfg.pop("_dealt", None)
    rng = random.Random(cfg["seed"])
    pages, entries = [], []
    asked = set()      # (story, question, answer) already printed
    num = 0

    def add(pg):
        pages.append(pg)
        return len(pages)

    for item in cfg["front"]:
        it = dict(item)
        if it["page"] == "example":
            it["_puzzle"] = make_puzzle(it["type"], it["level"], random.Random(cfg["seed"] + 7), it.get("opts"))
        add(it)
    for sec in expand_sections(cfg):
        for st in sec.get("pages", []):
            add(dict(st))
        for blk in sec["blocks"]:
            kind, level, count = blk["type"], blk["level"], blk["count"]
            per = blk.get("per_page", 1)
            spread = blk.get("spread", False)
            made = []
            for opts in _deal(cfg, blk, count, rng):
                num += 1
                for _ in range(40):
                    p = make_puzzle(kind, level, rng, opts)
                    qa = (p.data.get("theme"), p.data.get("question"), p.solution.get("answer")) if kind == "logicgrid" else None
                    if qa is None or qa not in asked or p.data.get("closing"):
                        break
                else:
                    raise PuzzleGenerationError(f"{kind} {level}: could not avoid a repeated question and answer")
                asked.add(qa)
                e = {"num": num, "kind": kind, "level": level, "puzzle": p}
                entries.append(e)
                made.append(e)
            if spread:
                for e in made:
                    if (len(pages) + 1) % 2 == 1:   # next page is a right-hand page: spreads must start on the left
                        add({"page": "notes", "title": "Notes"})
                    e["page"] = add({"page": "puzzles", "slots": [e], "per_page": 1, "part": "text", "style": blk.get("style", {})})
                    add({"page": "puzzles", "slots": [e], "per_page": 1, "part": "grid", "style": blk.get("style", {})})
            else:
                for i in range(0, len(made), per):
                    chunk = made[i:i + per]
                    pg = add({"page": "puzzles", "slots": chunk, "per_page": per, "style": blk.get("style", {})})
                    for e in chunk:
                        e["page"] = pg
    # answer keys, grouped by puzzle type in first-appearance order, puzzle order inside each group
    groups = []
    for e in entries:
        gk = (e["kind"], e["level"] if e["kind"] == "sudoku" and e["level"] in ("kids4", "kids6") else "")
        if gk not in groups:
            groups.append(gk)
    first_key = True
    for gk in groups:
        ents = [e for e in entries if (e["kind"], e["level"] if e["kind"] == "sudoku" and e["level"] in ("kids4", "kids6") else "") == gk]
        cols, rows = key_grid(gk[0], ents[0]["level"], cfg)
        per = cols * rows
        name = registry.NAMES[gk[0]] + (f" {registry.LEVEL_LABEL[gk[1]].split()[-1]}" if gk[1] else "")
        for i in range(0, len(ents), per):
            chunk = ents[i:i + per]
            pg = add({"page": "keys", "slots": chunk, "grid": (cols, rows), "title": "Answers",
                      "right": name, "fs": cfg.get("key_fs", 10)})
            first_key = False
            for e in chunk:
                e["key_page"] = pg
    target = cfg.get("target_pages")
    if target:
        while len(pages) < target and len(pages) - target > -3:
            add({"page": "notes", "title": "Notes"})
        if len(pages) != target:
            raise ValueError(f"plan has {len(pages)} pages, config target is {target}: change block counts")
    specs.check_page_count(len(pages), cfg["trim"])
    return pages, entries


def render(cfg, pages, out_pdf):
    register_fonts()
    g = Geometry(cfg, len(pages))
    c = rl_canvas.Canvas(out_pdf, pagesize=(g.W, g.H), pageCompression=1, invariant=1,
                         initialFontName=FONT, initialFontSize=11)
    c.setTitle(cfg["title"])
    c.setAuthor(cfg.get("author") or cfg["copyright_holder"])
    c.setSubject(cfg.get("subtitle", ""))
    c.setCreator("kdp-puzzle-books build_book.py")
    for n, pg in enumerate(pages, 1):
        c.setFillGray(0)
        c.setStrokeGray(0)
        KINDS[pg["page"]](c, g, n, cfg, pg)
        if n > 1 and pg["page"] != "title":
            fx, fy = g.folio_xy(n)
            c.setFillGray(0)
            c.setFont(FONT, cfg.get("folio_size", 11))
            c.drawCentredString(fx, fy, str(n))
        c.showPage()
    c.save()
    return g


def manifest(cfg, pages, entries, g):
    return {
        "name": cfg["name"], "title": cfg["title"], "trim": cfg["trim"], "bleed": False,
        "pages": len(pages), "page_kinds": [p["page"] for p in pages],
        "margins_pt": {"inside": g.inside, "outside": g.outside, "top": g.top, "bottom": g.bottom},
        "label": cfg.get("label", "Puzzle"),
        "spine_in_white": specs.spine_width(len(pages), "white"),
        "puzzles": [{"num": e["num"], "kind": e["kind"], "level": e["level"], "page": e["page"],
                     "key_page": e["key_page"], "proof": e["puzzle"].proof,
                     "data": _jsonable(e["puzzle"].data), "solution": _jsonable(e["puzzle"].solution)}
                    for e in entries],
    }


def build(cfg, out_dir, log=print):
    os.makedirs(out_dir, exist_ok=True)
    pages, entries = plan_book(cfg, log)
    pdf = os.path.join(out_dir, cfg.get("output_name", "interior.pdf"))
    g = render(cfg, pages, pdf)
    man = manifest(cfg, pages, entries, g)
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(man, f, indent=1)
    return pdf, man
