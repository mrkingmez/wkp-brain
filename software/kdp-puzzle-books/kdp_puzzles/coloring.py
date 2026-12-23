"""Coloring book mode: cleaned black and white scene art + typed verse, blank backs, one config.

Page plan (config "scenes" = N, "front_pages" = F):
    pages 1..F      title, copyright, how to use, color test page
    then, for each scene i = 1..N:  a right-hand (odd) page with the picture and its verse,
                                     and an even page behind it, left blank (stops marker bleed-through)
    total pages = F + 2N   (4 + 80 = 84 for the Scripture book)
Page 1 is a right-hand page, so with F even every scene page lands on an odd page. The planner asserts it.

Pictures: Zac drops <art_dir>/Scripture-NN.png. Each one is flattened on white, resampled with Lanczos to
exactly the size it prints at 300 dpi (fit, never crop, centered in the art box), thresholded to pure black
and white, cleaned of specks, and embedded as 8 bit DeviceGray holding only the values 0 and 255 (lossless
Flate). reportlab turns a real 1 bit image into RGB, so two level gray is the safe form: pure black ink.
"""
import hashlib
import json
import math
import os
import re

import numpy as np
from PIL import Image
from reportlab import rl_config
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont  # noqa: F401  (fonts are registered in core)
from scipy import ndimage

from . import specs
from .book import Geometry, centered, page_title, para
from .core import FONT, FONT_B, FONT_I, register_fonts

PT = 72.0
VERA_NOTICE = ("Set in Bitstream Vera. Copyright © 2003 by Bitstream, Inc. All Rights Reserved. "
               "Bitstream Vera is a trademark of Bitstream, Inc.")
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # repo folder (kdp-puzzle-books)


# ------------------------------------------------------------------------------------------ files
def resolve(path):
    """Config paths may be relative to the kdp-puzzle-books folder."""
    return path if os.path.isabs(path) else os.path.join(HERE, path)


def art_path(art_dir, cfg, n):
    return os.path.join(art_dir, cfg.get("art_pattern", "Scripture-{nn}.png").format(nn=f"{n:02d}", n=n))


def load_copy(cfg):
    with open(resolve(cfg["copy_file"]), encoding="utf-8-sig") as f:
        c = json.load(f)
    for k in ("howto", "testpage", "copyright_lines", "back_cover"):
        if k not in c:
            raise ValueError(f"copy file is missing '{k}'")
    return c


# ----------------------------------------------------------------------------------------- verses
def _clean_cell(s):
    s = re.sub(r"\*\*|__|`", "", s).strip()
    return s.strip("*_ ").strip()


def _md_verses(text):
    """Read a markdown table whose header names a number column, a reference column and a verse text column."""
    rows, cols = {}, None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            cols = None if rows and cols and not line.strip() else cols
            continue
        cells = [_clean_cell(c) for c in line.strip().strip("|").split("|")]
        low = [c.lower() for c in cells]
        if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c):
            continue
        ref_i = next((i for i, c in enumerate(low) if "ref" in c or "citation" in c), None)
        txt_i = next((i for i, c in enumerate(low) if i != ref_i and ("text" in c or "verse" in c or "quote" in c)), None)
        tr_i = next((i for i, c in enumerate(low) if "kjv" in c or "translation" in c), None)
        num_i = next((i for i, c in enumerate(low) if c in ("#", "n", "no", "no.", "num", "number", "page", "scene #", "scene no", "scene no.")), None)
        if ref_i is not None and txt_i is not None and num_i is not None and not low[num_i].isdigit():
            cols = (num_i, ref_i, txt_i, tr_i)
            continue
        if cols and len(cells) > max(c for c in cols if c is not None) and cells[cols[0]].isdigit():
            n = int(cells[cols[0]])
            ref, vt = cells[cols[1]], cells[cols[2]].strip("“”\"")
            if ref and vt and n not in rows:
                tr = cells[cols[3]].strip().upper() if cols[3] is not None else ""
                if cols[3] is not None and tr not in ("WEB", "KJV"):
                    raise ValueError(f"scene {n}: translation column says '{tr}', only WEB or KJV are allowed")
                rows[n] = {"n": n, "ref": ref, "text": vt, "tr": tr if tr in ("WEB", "KJV") else ""}
    return [rows[k] for k in sorted(rows)]


def load_verses(path, count):
    """JSON list of {n, ref, text} (keys reference/verse also accepted), or fact-research's markdown table."""
    path = resolve(path)
    if not os.path.exists(path):
        raise ValueError(f"verse file not found: {path}")
    with open(path, encoding="utf-8-sig") as f:
        raw = f.read()
    if path.lower().endswith(".json"):
        data = json.loads(raw)
        data = data.get("verses", data) if isinstance(data, dict) else data
        items = [{"n": int(d["n"]), "ref": d.get("ref") or d["reference"], "text": d.get("text") or d["verse"], "tr": str(d.get("tr", "")).upper()} for d in data]
    else:
        items = _md_verses(raw)
    by = {v["n"]: v for v in items}
    missing = [n for n in range(1, count + 1) if n not in by]
    if missing:
        raise ValueError(f"verse file has no entry for scene(s) {missing[:10]} (needs 1..{count}): {path}")
    out = []
    for n in range(1, count + 1):
        text = " ".join(by[n]["text"].split())
        if text and text[-1].isalnum():          # the page plan cut some verses mid-sentence: end them with a period
            text += "."
        out.append({"n": n, "ref": by[n]["ref"].strip(), "text": text, "tr": by[n].get("tr", "")})
    return out


def glyph_problems(strings):
    """Characters Bitstream Vera cannot draw. reportlab would silently print an empty box for them."""
    register_fonts()
    face = pdfmetrics.getFont(FONT).face
    bad = {}
    for s in strings:
        for ch in s:
            if ch in "\n\t":
                continue
            if ord(ch) not in face.charToGlyph:
                bad.setdefault(ch, 0)
                bad[ch] += 1
    return bad


# ------------------------------------------------------------------------------------ art cleanup
def otsu(gray):
    hist = np.bincount(gray.ravel(), minlength=256).astype(float)
    total = hist.sum()
    sum_all = np.dot(np.arange(256), hist)
    wb = sb = 0.0
    best, thr = -1.0, 128
    for t in range(256):
        wb += hist[t]
        if wb == 0:
            continue
        wf = total - wb
        if wf == 0:
            break
        sb += t * hist[t]
        mb, mf = sb / wb, (sum_all - sb) / wf
        between = wb * wf * (mb - mf) ** 2
        if between > best:
            best, thr = between, t
    return thr


def fitted_px(src_w, src_h, box_w_in, box_h_in, dpi):
    """Largest size with the picture's shape that fits the art box, in whole pixels at exactly `dpi`.
    The placed size is tw/dpi by th/dpi inches, so the effective resolution is exactly dpi and the
    picture never pokes out of the box (floor, not round)."""
    fw = min(box_w_in, box_h_in * src_w / src_h)
    fh = fw * src_h / src_w
    return max(1, int(math.floor(fw * dpi + 1e-6))), max(1, int(math.floor(fh * dpi + 1e-6)))


def clean_art(path, box_in=(7.0, 8.0), dpi=300, min_speck=25, threshold=None):
    """Flatten, resample, threshold, de-speck. Returns (PIL image mode L holding only 0 and 255, report)."""
    im = Image.open(path)
    im.load()
    if im.mode in ("RGBA", "LA", "PA") or (im.mode == "P" and "transparency" in im.info):
        rgba = im.convert("RGBA")
        bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        im = Image.alpha_composite(bg, rgba)
    gray = im.convert("L")
    sw, sh = gray.size
    tw, th = fitted_px(sw, sh, box_in[0], box_in[1], dpi)
    fw_in = tw / dpi
    src_dpi = sw / fw_in
    rep = {"file": os.path.basename(path), "src_px": [sw, sh], "src_effective_dpi": round(src_dpi, 1),
           "placed_in": [round(tw / dpi, 4), round(th / dpi, 4)], "placed_px": [tw, th], "resample": "lanczos"}
    if (sw, sh) != (tw, th):
        gray = gray.resize((tw, th), Image.LANCZOS)
    rep["scaled"] = "up" if tw > sw else ("down" if tw < sw else "none")
    rep["scale_factor"] = round(tw / sw, 3)
    arr = np.asarray(gray, dtype=np.uint8)
    thr = threshold if threshold is not None else int(min(180, max(100, otsu(arr))))
    rep["threshold"] = thr
    black = arr < thr
    st = ndimage.generate_binary_structure(2, 2)
    lab, nlab = ndimage.label(black, structure=st)
    removed = 0
    if nlab:
        sizes = np.bincount(lab.ravel())
        small = sizes < min_speck
        small[0] = False
        removed = int(small.sum())
        if removed:
            black = black & ~small[lab]
    rep["specks_removed"] = removed
    ink = float(black.mean() * 100)
    rep["ink_percent"] = round(ink, 2)
    warns = []
    if black.any():
        edt = ndimage.distance_transform_edt(black)
        ridge = (edt >= 1) & (edt == ndimage.maximum_filter(edt, size=3))
        widths = 2 * edt[ridge] - 1
        rep["line_weight_pt_median"] = round(float(np.median(widths)) * PT / dpi, 2)
        rep["line_weight_pt_p10"] = round(float(np.percentile(widths, 10)) * PT / dpi, 2)
        e = 2
        edge = black[:e, :].any() or black[-e:, :].any() or black[:, :e].any() or black[:, -e:].any()
        rep["touches_art_box_edge"] = bool(edge)
        rep["edge_ink_pixels"] = int(black[:e, :].sum() + black[-e:, :].sum() + black[:, :e].sum() + black[:, -e:].sum())
        if edge:
            warns.append("ink touches the edge of the picture (it may look cut off)")
        if rep["line_weight_pt_median"] < 0.75:
            warns.append(f"thin lines (median {rep['line_weight_pt_median']} pt): may print faint")
    else:
        rep["line_weight_pt_median"] = rep["line_weight_pt_p10"] = 0.0
        rep["touches_art_box_edge"] = False
        rep["edge_ink_pixels"] = 0
    if ink < 0.5:
        warns.append("picture is almost empty after cleanup")
    if ink > 25:
        warns.append(f"{ink:.0f} percent of the picture is black ink: large filled areas?")
    if src_dpi < 150:
        warns.append(f"source is only {src_dpi:.0f} dpi at print size: edges will look soft")
    rep["warnings"] = warns
    out = Image.fromarray(np.where(black, 0, 255).astype(np.uint8), "L")
    rep["empty"] = not black.any()
    return out, rep


# ----------------------------------------------------------------------------------------- plan
def plan(cfg, verses):
    """List of page dicts. Asserts the parity rule instead of trusting it."""
    n_sc, front = cfg.get("scenes", 40), cfg.get("front_pages", 4)
    if front % 2:
        raise ValueError(f"front_pages is {front}: scene pages would land on even (left-hand) pages")
    pages = [{"page": "title"}, {"page": "copyright"}, {"page": "howto"}, {"page": "testpage"}][:front]
    if len(pages) != front:
        raise ValueError("front_pages must be 4 for the Scripture book")
    for i in range(1, n_sc + 1):
        pages.append({"page": "scene", "scene": i, "verse": verses[i - 1]})
        pages.append({"page": "blank", "behind": i})
    for no, pg in enumerate(pages, 1):
        if pg["page"] == "scene" and no % 2 != 1:
            raise AssertionError(f"scene {pg['scene']} landed on even page {no}")
        if pg["page"] == "blank" and (no % 2 != 0 or pages[no - 2]["page"] != "scene"):
            raise AssertionError(f"blank page {no} is not the back of a scene page")
    target = cfg.get("target_pages")
    if target and len(pages) != target:
        raise ValueError(f"plan has {len(pages)} pages, config target is {target}")
    specs.check_page_count(len(pages), cfg["trim"])
    return pages


# ------------------------------------------------------------------------------------ geometry
def art_rect(g, page_no, box_in):
    """(x, y, w, h) in points of the art box: centered across the live area, top aligned with it."""
    x, y, w, h = g.box(page_no)
    aw, ah = box_in[0] * PT, box_in[1] * PT
    return x + (w - aw) / 2, y + h - ah, aw, ah


# ---------------------------------------------------------------------------------------- pages
def page_copyright_coloring(c, g, n, cfg, copy):
    x, y, w, h = g.box(n)
    sub = {"title": cfg["title"], "subtitle": cfg.get("subtitle", ""), "year": cfg["year"],
           "holder": cfg["copyright_holder"], "author": cfg.get("author", "")}
    lines = [cfg["title"] + (": " + cfg["subtitle"] if cfg.get("subtitle") else ""), ""]
    lines += [ln.format(**sub) if ln else "" for ln in copy["copyright_lines"]]
    lines += ["", VERA_NOTICE, "", cfg.get("edition", "First edition"), "Independently published"]
    yy = y + h * 0.5
    for ln in lines:
        if not ln:
            yy -= 9
            continue
        yy = para(c, ln, x, yy, w, FONT, 10, 13.5)


def page_text_block(c, g, n, cfg, item, extra=None):
    x, y, w, h = g.box(n)
    size = item.get("size", 13)
    yy = y + h - 30
    yy = para(c, item["title"], x, yy, w, FONT_B, 24, 30)
    c.setLineWidth(1)
    c.line(x, yy + 12, x + w, yy + 12)
    yy -= 18
    for pgh in item["body"]:
        yy = para(c, pgh, x, yy, w, FONT, size, size * 1.45) - size * 0.7
    if yy < y:
        raise ValueError(f"text page '{item['title'][:30]}' overflows")
    return yy, x, y, w


def page_testpage(c, g, n, cfg, item):
    """How-to text, then rows of empty outlines to test markers on (black outlines only)."""
    yy, x, y, w = page_text_block(c, g, n, cfg, item)
    c.setLineWidth(1.2)
    c.setStrokeGray(0)
    cols, gap = 4, 18.0
    inset = 1.5                      # stroke half width plus a little: the outline stays inside the margins
    x, w = x + inset, w - 2 * inset
    cell = (w - gap * (cols - 1)) / cols
    top = yy - 10
    r = 0
    while top - cell - r * (cell + gap) >= y + 4 and r < 3:
        for i in range(cols):
            cx = x + i * (cell + gap)
            cy = top - cell - r * (cell + gap)
            if (i + r) % 2 == 0:
                c.rect(cx, cy, cell, cell)
            else:
                c.circle(cx + cell / 2, cy + cell / 2, cell / 2)
        r += 1
    if r == 0:
        raise ValueError("color test page: no room for the test shapes")


def page_scene(c, g, n, cfg, item, art):
    ax, ay, aw, ah = art_rect(g, n, cfg.get("art_box_in", [7.0, 8.0]))
    img, rep = art
    pw, ph = rep["placed_px"][0] / cfg.get("dpi", 300) * PT, rep["placed_px"][1] / cfg.get("dpi", 300) * PT
    px_ = ax + (aw - pw) / 2
    py_ = ay + (ah - ph) / 2
    c.drawImage(ImageReader(img), px_, py_, pw, ph)
    # verse below the art box
    x, y, w, h = g.box(n)
    v = item["verse"]
    tw = w * 0.94
    top = ay - 16
    avail = top - (y + 2)
    size = cfg.get("verse_size", 14)
    floor = max(cfg.get("min_verse_size", 10), specs.MIN_FONT_PT)
    ref_size = cfg.get("ref_size", 11)
    while True:
        lines = simpleSplit(v["text"], FONT_I, size, tw)
        need = len(lines) * size * 1.35 + 6 + ref_size * 1.3
        if need <= avail or size <= floor:
            break
        size -= 0.5
    if need > avail:
        raise ValueError(f"scene {v['n']}: verse needs {need:.0f} pt at {size} pt, only {avail:.0f} pt free "
                         f"({len(v['text'])} characters): shorten it")
    cx = x + w / 2
    c.setFillGray(0)
    c.setFont(FONT_I, size)
    yy = top - size
    for ln in lines:
        c.drawCentredString(cx, yy, ln)
        yy -= size * 1.35
    c.setFont(FONT_B, ref_size)
    c.drawCentredString(cx, yy - 2, v["ref"])
    return {"verse_size_pt": size, "verse_lines": len(lines)}


# --------------------------------------------------------------------------------------- build
def build(cfg, out_dir, art_dir=None, log=print):
    """Returns (pdf path, manifest dict). Raises ValueError with a plain message on any problem."""
    register_fonts()
    copy = load_copy(cfg)
    count = cfg.get("scenes", 40)
    verses = load_verses(cfg["verses_file"], count)
    bad = glyph_problems([v["text"] + v["ref"] for v in verses] + [cfg["title"], cfg.get("subtitle", ""), cfg.get("author", "")]
                         + [copy["howto"]["title"]] + copy["howto"]["body"] + [copy["testpage"]["title"]] + copy["testpage"]["body"]
                         + copy["copyright_lines"])
    if bad:
        raise ValueError("these characters are not in the embedded font and would print as empty boxes: "
                         + ", ".join(f"{ch!r} U+{ord(ch):04X} x{k}" for ch, k in bad.items()))
    art_dir = art_dir or cfg.get("art_dir") or os.path.join(out_dir, "art")
    missing = [n for n in range(1, count + 1) if not os.path.exists(art_path(art_dir, cfg, n))]
    if missing:
        raise ValueError(f"missing pictures in {art_dir}: " + ", ".join(os.path.basename(art_path(art_dir, cfg, n)) for n in missing[:8])
                         + (f" ... and {len(missing) - 8} more" if len(missing) > 8 else ""))
    pages = plan(cfg, verses)
    os.makedirs(out_dir, exist_ok=True)
    g = Geometry(cfg, len(pages))
    art = {}
    for n in range(1, count + 1):
        p = art_path(art_dir, cfg, n)
        img, rep = clean_art(p, tuple(cfg.get("art_box_in", [7.0, 8.0])), cfg.get("dpi", 300),
                             cfg.get("min_speck_px", 25), cfg.get("threshold"))
        with open(p, "rb") as f:
            rep["source_sha256"] = hashlib.sha256(f.read()).hexdigest()
        if rep["empty"]:
            raise ValueError(f"{rep['file']}: no black lines found after cleanup (blank or all-dark picture)")
        art[n] = (img, rep)
    pdf = os.path.join(out_dir, cfg.get("output_name", "interior.pdf"))
    old_a85 = rl_config.useA85
    rl_config.useA85 = 0          # Flate only: smaller files, still lossless
    try:
        c = rl_canvas.Canvas(pdf, pagesize=(g.W, g.H), pageCompression=1, invariant=1,
                             initialFontName=FONT, initialFontSize=11)
        c.setTitle(cfg["title"])
        c.setAuthor(cfg.get("author") or cfg["copyright_holder"])
        c.setSubject(cfg.get("subtitle", ""))
        c.setCreator("kdp-puzzle-books build_book.py (coloring mode)")
        info = {}
        back_mode = cfg.get("blank_back", "none")
        for n, pg in enumerate(pages, 1):
            c.setFillGray(0)
            c.setStrokeGray(0)
            kind = pg["page"]
            if kind == "title":
                page_title(c, g, n, cfg, None)
            elif kind == "copyright":
                page_copyright_coloring(c, g, n, cfg, copy)
            elif kind == "howto":
                page_text_block(c, g, n, cfg, copy["howto"])
            elif kind == "testpage":
                page_testpage(c, g, n, cfg, copy["testpage"])
            elif kind == "scene":
                info[pg["scene"]] = page_scene(c, g, n, cfg, pg, art[pg["scene"]])
            if kind != "title" and (kind != "blank" or back_mode in ("number", "line")):
                fx, fy = g.folio_xy(n)
                c.setFillGray(0)
                c.setFont(FONT, cfg.get("folio_size", 11))
                c.drawCentredString(fx, fy, str(n))
            if kind == "blank" and back_mode == "line" and copy.get("back_line"):
                x, y, w, h = g.box(n)
                c.setFont(FONT_I, 9)
                c.drawCentredString(x + w / 2, y + h - 20, copy["back_line"])
            c.showPage()
        c.save()
    finally:
        rl_config.useA85 = old_a85
    scenes = []
    for n in range(1, count + 1):
        v, (_, rep) = verses[n - 1], art[n]
        scenes.append({"n": n, "page": cfg.get("front_pages", 4) + 2 * n - 1, "ref": v["ref"],
                       "verse": v["text"], "translation": v.get("tr", ""), "art": rep, "typeset": info[n]})
    man = {
        "mode": "coloring", "name": cfg["name"], "title": cfg["title"], "subtitle": cfg.get("subtitle", ""),
        "author": cfg.get("author", ""), "trim": cfg["trim"], "bleed": False, "pages": len(pages),
        "target_pages": cfg.get("target_pages"), "front_pages": cfg.get("front_pages", 4), "scene_count": count,
        "page_kinds": [p["page"] for p in pages], "blank_back": back_mode,
        "back_line": copy.get("back_line", "") if back_mode == "line" else "",
        "art_box_in": cfg.get("art_box_in", [7.0, 8.0]), "dpi": cfg.get("dpi", 300),
        "margins_pt": {"inside": g.inside, "outside": g.outside, "top": g.top, "bottom": g.bottom},
        "spine_in_white": specs.spine_width(len(pages), "white"),
        "translations_used": sorted({v.get("tr") for v in verses if v.get("tr")}),
        "scenes": scenes, "art_dir": art_dir,
    }
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(man, f, indent=1)
    return pdf, man
