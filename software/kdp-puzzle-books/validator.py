"""Check a built interior PDF against the KDP rules in KDP-SPECS.md and against its manifest.

    python validator.py <interior.pdf> [manifest.json]

Checks: page count (KDP min and max, matches manifest), page size equals the trim (no bleed), every mark
on every page inside the KDP minimum margins (inside margin from the gutter table, mirrored for left and
right pages), all fonts embedded, no text under 7 pt, black ink only (gray values, no color, no images, no
transparency), not encrypted, every puzzle shows its label on its own page and on a later answer page,
and every puzzle re-verified from the manifest data (exactly one solution).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import pymupdf as fitz  # noqa: E402

from kdp_puzzles import registry, specs  # noqa: E402
from kdp_puzzles.core import Puzzle  # noqa: E402

PT = 72.0
TOL = 0.5  # points


def _gray(col):
    if col is None:
        return True
    if isinstance(col, int):
        r, g, b = (col >> 16) & 255, (col >> 8) & 255, col & 255
        return r == g == b
    if len(col) == 1:
        return True
    if len(col) == 3:
        return abs(col[0] - col[1]) < 0.003 and abs(col[1] - col[2]) < 0.003   # gray read back as RGB has rounding
    return False  # 4 components (CMYK) or anything else is not plain black ink


def page_marks(page):
    """Bounding boxes of every text span and every drawing on the page."""
    boxes = []
    d = page.get_text("dict")
    spans = []
    for b in d["blocks"]:
        for ln in b.get("lines", []):
            for s in ln["spans"]:
                if s["text"].strip():
                    boxes.append(fitz.Rect(s["bbox"]))
                    spans.append(s)
    drawings = page.get_drawings()
    for dr in drawings:
        r = fitz.Rect(dr["rect"])
        w = (dr.get("width") or 0) / 2
        boxes.append(fitz.Rect(r.x0 - w, r.y0 - w, r.x1 + w, r.y1 + w))
    return boxes, spans, drawings


def validate(pdf_path, manifest_path=None):
    errs, warns, info = [], [], {}
    doc = fitz.open(pdf_path)
    man = None
    if manifest_path:
        try:
            with open(manifest_path, encoding="utf-8") as f:
                man = json.load(f)
        except (OSError, ValueError) as e:
            return {"ok": False, "errors": [f"manifest unreadable: {e}"], "warnings": [], "info": {}, "pdf": pdf_path}
        if not isinstance(man, dict) or not isinstance(man.get("puzzles"), list) or not man["puzzles"]:
            return {"ok": False, "errors": ["manifest has no puzzle list: puzzle checks cannot run"], "warnings": [],
                    "info": {}, "pdf": pdf_path}
    else:
        warns.append("no manifest given: puzzle and answer-key checks were NOT run")
    n = doc.page_count
    info["pages"] = n
    trim = (man or {}).get("trim", "8.5x11")
    info["trim"] = trim
    if doc.is_encrypted:
        errs.append("PDF is encrypted")
    try:
        specs.check_page_count(n, trim)
    except ValueError as e:
        errs.append(str(e))
    if n % 2:
        warns.append(f"{n} pages is odd: KDP will add a blank page at the end")
    if man and man["pages"] != n:
        errs.append(f"manifest says {man['pages']} pages, PDF has {n}")
    tw, th = specs.TRIMS[trim]
    W, H = tw * PT, th * PT
    inside_min = specs.gutter(n) * PT
    out_min = specs.OUTSIDE_MIN_NO_BLEED * PT
    tb_min = specs.TOP_BOTTOM_MIN_NO_BLEED * PT
    fonts = {}
    smallest = {"inside": 1e9, "outside": 1e9, "top": 1e9, "bottom": 1e9}
    min_font = 1e9
    texts = []
    for i in range(n):
        pg = doc[i]
        no = i + 1
        r = pg.rect
        if abs(r.width - W) > TOL or abs(r.height - H) > TOL:
            errs.append(f"page {no}: size {r.width:.1f} x {r.height:.1f} pt, trim needs {W:.0f} x {H:.0f}")
        for f in pg.get_fonts(full=True):
            xref, ext, ftype, base = f[0], f[1], f[2], f[3]
            fonts[base] = ext
            if ext in ("n/a", "", None):
                errs.append(f"page {no}: font {base} is not embedded")
        if pg.get_images():
            errs.append(f"page {no}: has an image (interiors are vector and black ink only)")
        boxes, spans, drawings = page_marks(pg)
        for s in spans:
            min_font = min(min_font, s["size"])
            if s["size"] < specs.MIN_FONT_PT - 0.01:
                errs.append(f"page {no}: text '{s['text'][:20]}' is {s['size']:.1f} pt, KDP minimum is 7")
            if not _gray(s["color"]):
                errs.append(f"page {no}: colored text '{s['text'][:20]}'")
        for dr in drawings:
            for key in ("color", "fill"):
                if not _gray(dr.get(key)):
                    errs.append(f"page {no}: colored drawing ({key} {dr.get(key)})")
                    break
            for key in ("stroke_opacity", "fill_opacity"):
                v = dr.get(key)
                if v is not None and v < 0.999:
                    errs.append(f"page {no}: transparency in a drawing")
                    break
        if boxes:
            u = fitz.Rect(boxes[0])
            for b in boxes[1:]:
                u |= b
            left, right, top, bottom = u.x0, W - u.x1, u.y0, H - u.y1
            ins, outs = (left, right) if no % 2 == 1 else (right, left)
            for name, val, need in (("inside", ins, inside_min), ("outside", outs, out_min),
                                    ("top", top, tb_min), ("bottom", bottom, tb_min)):
                smallest[name] = min(smallest[name], val)
                if val < need - TOL:
                    errs.append(f"page {no}: {name} margin {val / PT:.3f} in, KDP minimum {need / PT:.3f} in")
        texts.append(pg.get_text())
    info["fonts"] = fonts
    info["smallest_margins_in"] = {k: round(v / PT, 3) for k, v in smallest.items()}
    info["kdp_min_margins_in"] = {"inside": specs.gutter(n), "outside": specs.OUTSIDE_MIN_NO_BLEED,
                                  "top": specs.TOP_BOTTOM_MIN_NO_BLEED, "bottom": specs.TOP_BOTTOM_MIN_NO_BLEED}
    info["smallest_font_pt"] = round(min_font, 2)
    info["spine_in_white"] = specs.spine_width(n, "white")
    # page numbers: every page after the first shows its own number
    missing_folio = [i + 1 for i in range(1, n) if not re.search(rf"(?m)^\s*{i + 1}\s*$", texts[i])]
    if missing_folio:
        errs.append(f"pages without their page number: {missing_folio[:10]}")
    if man:
        label = man.get("label", "Puzzle")
        nums = [p["num"] for p in man["puzzles"]]
        if nums != list(range(1, len(nums) + 1)):
            errs.append("puzzle numbers are not 1..N in order")
        bad = 0
        for p in man["puzzles"]:
            if not (1 <= p.get("page", 0) <= n and 1 <= p.get("key_page", 0) <= n):
                errs.append(f"{label} {p.get('num')}: page numbers outside the PDF")
                continue
            pat = re.compile(rf"\b{label} {p['num']}\b(?!\d)")
            if not pat.search(texts[p["page"] - 1]):
                errs.append(f"{label} {p['num']}: label not found on its page {p['page']}")
            if p["key_page"] <= p["page"]:
                errs.append(f"{label} {p['num']}: answer page {p['key_page']} is not after the puzzle")
            elif not pat.search(texts[p["key_page"] - 1]):
                errs.append(f"{label} {p['num']}: no answer found on key page {p['key_page']}")
            mod = registry.TYPES[p["kind"]]
            pz = Puzzle(p["kind"], p["level"], p["data"], p["solution"])
            if not mod.verify(pz):
                bad += 1
                errs.append(f"{label} {p['num']}: re-verify FAILED (not exactly one solution)")
        info["puzzles"] = len(nums)
        info["puzzles_reverified"] = len(nums) - bad
    return {"ok": not errs, "errors": errs, "warnings": warns, "info": info, "pdf": pdf_path}


def print_report(rep):
    print(("PASS" if rep["ok"] else "FAIL") + f"  {rep['pdf']}")
    for k, v in rep["info"].items():
        print(f"  {k}: {v}")
    for w in rep["warnings"]:
        print("  WARNING: " + w)
    for e in rep["errors"][:60]:
        print("  ERROR: " + e)
    if len(rep["errors"]) > 60:
        print(f"  ... {len(rep['errors']) - 60} more errors")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    pdf = sys.argv[1]
    mf = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(pdf), "manifest.json")
    try:
        rep = validate(pdf, mf)
    except Exception as e:  # damaged PDF or manifest: say so in one line
        print(f"FAIL  {pdf}")
        print(f"  ERROR: could not check the file: {e}")
        sys.exit(1)
    print_report(rep)
    sys.exit(0 if rep["ok"] else 1)
