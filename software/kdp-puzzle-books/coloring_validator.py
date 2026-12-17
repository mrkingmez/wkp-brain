"""Check a built COLORING book interior against KDP rules and against its manifest.

    python coloring_validator.py <interior.pdf> [manifest.json] [--allow-placeholders]

Reads everything back out of the finished PDF with pymupdf (it does not trust the builder):
  - page count equals the plan (84 for the Scripture book) and KDP limits; page size is the trim, no bleed
  - odd/even rule: every picture is on an odd (right-hand) page, one picture per page, the page behind it exists
  - every picture: 8 bit DeviceGray or 1 bit, lossless, only the pixel values 0 and 255, at least 300 dpi
    effective (computed from pixels and printed size, the PDF's own xres is not trusted), inside the art box,
    and different from every other picture
  - blank backs are truly blank (no text, no drawing, no image, and a render that is all white)
  - every mark (text, drawing, picture) inside the margins in the manifest and the KDP minimums
  - fonts embedded, no text under 7 pt, black ink only, no transparency, not encrypted
  - page numbers: pages 2 to the last scene show their own number, blank backs follow blank_back mode
  - each verse and its reference come back out of the PDF word for word
  - no PLACEHOLDER text and an author name present (unless --allow-placeholders, which turns them into warnings)
A missing or unreadable manifest is a FAIL, never a skip.
"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import pymupdf as fitz  # noqa: E402

from kdp_puzzles import specs  # noqa: E402

PT = 72.0
TOL = 0.5      # points


def _gray(col):
    if col is None:
        return True
    if isinstance(col, int):
        r, g, b = (col >> 16) & 255, (col >> 8) & 255, col & 255
        return r == g == b
    if len(col) == 1:
        return True
    if len(col) == 3:
        return abs(col[0] - col[1]) < 0.003 and abs(col[1] - col[2]) < 0.003
    return False


def _norm(s):
    return re.sub(r"\s+", " ", s.replace(" ", " ")).strip()


def _live_box(man, no, W, H):
    m = man["margins_pt"]
    left = m["inside"] if no % 2 == 1 else m["outside"]
    right = m["outside"] if no % 2 == 1 else m["inside"]
    return left, m["top"], W - right, H - m["bottom"]      # x0, y0 (top edge), x1, y1 in top-left page coordinates


def validate(pdf_path, manifest_path=None, allow_placeholders=False):
    errs, warns, info = [], [], {}

    def fail(msg):
        errs.append(msg)

    def result():
        return {"ok": not errs, "errors": errs, "warnings": warns, "info": info, "pdf": pdf_path}

    if not manifest_path or not os.path.exists(manifest_path):
        fail("manifest.json is missing: the coloring checks cannot run (build writes it beside interior.pdf)")
        return result()
    try:
        with open(manifest_path, encoding="utf-8") as f:
            man = json.load(f)
        assert man.get("mode") == "coloring" and isinstance(man.get("scenes"), list) and man["scenes"]
        trim = man["trim"]
        n_expect = int(man["pages"])
        nsc = int(man["scene_count"])
        front = int(man["front_pages"])
        tw, th = specs.TRIMS[trim]
        for k in ("inside", "outside", "top", "bottom"):
            float(man["margins_pt"][k])
        box_in = man["art_box_in"]
        dpi_need = float(man.get("dpi", 300))
    except Exception as e:  # noqa: BLE001
        fail(f"manifest unreadable or not a coloring manifest: {type(e).__name__}: {e}")
        return result()
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:  # noqa: BLE001
        fail(f"PDF unreadable: {e}")
        return result()
    n = doc.page_count
    info["pages"] = n
    info["trim"] = trim
    if doc.is_encrypted:
        fail("PDF is encrypted")
    try:
        specs.check_page_count(n, trim)
    except ValueError as e:
        fail(str(e))
    if n != n_expect:
        fail(f"PDF has {n} pages, manifest says {n_expect}")
    if man.get("target_pages") and n != man["target_pages"]:
        fail(f"PDF has {n} pages, config target is {man['target_pages']}")
    if n != front + 2 * nsc:
        fail(f"{n} pages is not {front} front pages + 2 x {nsc} scenes = {front + 2 * nsc}")
    if len(man["scenes"]) != nsc:
        fail(f"manifest lists {len(man['scenes'])} scenes, needs {nsc}")
    if n > 110:
        warns.append(f"{n} pages is over 110: KDP's flat print cost ends at 110 pages (KDP-SPECS.md section 6)")
    if n % 2:
        warns.append(f"{n} pages is odd: KDP will add a blank page")
    W, H = tw * PT, th * PT
    inside_min = specs.gutter(n) * PT
    out_min = specs.OUTSIDE_MIN_NO_BLEED * PT
    tb_min = specs.TOP_BOTTOM_MIN_NO_BLEED * PT
    mg = man["margins_pt"]
    smallest = {"inside": 1e9, "outside": 1e9, "top": 1e9, "bottom": 1e9}
    for k, need in (("inside", inside_min), ("outside", out_min), ("top", tb_min), ("bottom", tb_min)):
        if mg[k] < need - TOL:
            fail(f"manifest margin {k} {mg[k] / PT:.3f} in is below the KDP minimum {need / PT:.3f} in")

    texts, img_pages, hashes, fonts = [], [], {}, {}
    min_font = 1e9
    back_mode = man.get("blank_back", "none")
    scene_pages = {s["page"]: s for s in man["scenes"]}
    for i in range(n):
        no = i + 1
        pg = doc[i]
        r = pg.rect
        if abs(r.width - W) > TOL or abs(r.height - H) > TOL:
            fail(f"page {no}: size {r.width:.1f} x {r.height:.1f} pt, trim needs {W:.0f} x {H:.0f}")
        for f in pg.get_fonts(full=True):
            fonts[f[3]] = f[1]
            if f[1] in ("n/a", "", None):
                fail(f"page {no}: font {f[3]} is not embedded")
        d = pg.get_text("dict")
        spans = [s for b in d["blocks"] for ln in b.get("lines", []) for s in ln["spans"] if s["text"].strip()]
        boxes = [fitz.Rect(s["bbox"]) for s in spans]
        for s in spans:
            min_font = min(min_font, s["size"])
            if s["size"] < specs.MIN_FONT_PT - 0.01:
                fail(f"page {no}: text '{s['text'][:20]}' is {s['size']:.1f} pt, KDP minimum is 7")
            if not _gray(s["color"]):
                fail(f"page {no}: colored text '{s['text'][:20]}'")
        drawings = pg.get_drawings()
        for dr in drawings:
            rr = fitz.Rect(dr["rect"])
            w2 = (dr.get("width") or 0) / 2
            boxes.append(fitz.Rect(rr.x0 - w2, rr.y0 - w2, rr.x1 + w2, rr.y1 + w2))
            for key in ("color", "fill"):
                if not _gray(dr.get(key)):
                    fail(f"page {no}: colored drawing ({key} {dr.get(key)})")
                    break
            for key in ("stroke_opacity", "fill_opacity"):
                v = dr.get(key)
                if v is not None and v < 0.999:
                    fail(f"page {no}: transparency in a drawing")
                    break
        imgs = pg.get_images(full=True)
        infos = pg.get_image_info()
        for ii in infos:
            boxes.append(fitz.Rect(ii["bbox"]))
        if boxes:
            u = fitz.Rect(boxes[0])
            for b in boxes[1:]:
                u |= b
            left, right, top, bottom = u.x0, W - u.x1, u.y0, H - u.y1
            ins, outs = (left, right) if no % 2 == 1 else (right, left)
            for name, val, need_kdp, need_cfg in (("inside", ins, inside_min, mg["inside"]), ("outside", outs, out_min, mg["outside"]),
                                                   ("top", top, tb_min, mg["top"]), ("bottom", bottom, tb_min, mg["bottom"])):
                smallest[name] = min(smallest[name], val)
                if val < need_kdp - TOL:
                    fail(f"page {no}: {name} margin {val / PT:.3f} in, KDP minimum {need_kdp / PT:.3f} in")
                elif val < need_cfg - TOL:
                    fail(f"page {no}: {name} margin {val / PT:.3f} in, the book's own margin is {need_cfg / PT:.3f} in")
        texts.append(pg.get_text())
        if imgs:
            img_pages.append(no)
            if no % 2 != 1:
                fail(f"page {no}: picture on an even (left-hand) page")
            if len(imgs) != 1 or len(infos) != 1:
                fail(f"page {no}: has {len(imgs)} pictures, a scene page has exactly one")
                continue
            xref = imgs[0][0]
            ii = infos[0]
            cs = imgs[0][5]
            bpc = imgs[0][4]
            flt = str(doc.xref_get_key(xref, "Filter")[1])
            if "DCT" in flt or "JPX" in flt:
                fail(f"page {no}: picture is lossy (JPEG) compressed")
            if cs != "DeviceGray" and bpc != 1:
                fail(f"page {no}: picture colorspace {cs} at {bpc} bits: black ink needs DeviceGray or 1 bit")
            if doc.xref_get_key(xref, "SMask")[0] != "null":
                fail(f"page {no}: picture has a soft mask (transparency)")
            pix = fitz.Pixmap(doc, xref)
            if pix.n - pix.alpha != 1 or pix.alpha:
                fail(f"page {no}: picture has {pix.n} channels (alpha {pix.alpha}): must be one gray channel")
            a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.stride)[:, :pix.w * pix.n]
            vals = np.unique(a)
            if bpc != 1 and not set(vals.tolist()) <= {0, 255}:
                fail(f"page {no}: picture has gray values besides 0 and 255 ({len(vals)} levels, e.g. {vals[:6].tolist()})")
            h = hash(a.tobytes())
            if h in hashes:
                fail(f"page {no}: picture is identical to the one on page {hashes[h]}")
            hashes[h] = no
            bw_in = (ii["bbox"][2] - ii["bbox"][0]) / PT
            bh_in = (ii["bbox"][3] - ii["bbox"][1]) / PT
            eff = min(ii["width"] / bw_in, ii["height"] / bh_in)
            if eff < dpi_need - 0.5:
                fail(f"page {no}: picture is {eff:.0f} dpi at print size, KDP needs {dpi_need:.0f}")
            elif eff > 600:
                warns.append(f"page {no}: picture is {eff:.0f} dpi, more than KDP's 600 dpi recommendation (bigger file only)")
            # art box: centered in the live area, top aligned
            x0, y0, x1, y1 = _live_box(man, no, W, H)
            aw, ah = box_in[0] * PT, box_in[1] * PT
            ax = x0 + ((x1 - x0) - aw) / 2
            ay = y0
            b = ii["bbox"]
            if b[0] < ax - TOL or b[2] > ax + aw + TOL or b[1] < ay - TOL or b[3] > ay + ah + TOL:
                fail(f"page {no}: picture {b[2] - b[0]:.0f} x {b[3] - b[1]:.0f} pt sits outside the {box_in[0]} x {box_in[1]} in art box")
            if b[0] < x0 - TOL or b[2] > x1 + TOL or b[1] < y0 - TOL or b[3] > y1 + TOL:
                fail(f"page {no}: picture outside the live margins")
    info["fonts"] = fonts
    info["smallest_margins_in"] = {k: (round(v / PT, 3) if v < 1e8 else None) for k, v in smallest.items()}
    info["smallest_font_pt"] = round(min_font, 2) if min_font < 1e8 else None
    info["spine_in_white"] = specs.spine_width(n, "white")
    info["pictures"] = len(img_pages)

    # ------------------------------------------------------------ odd/even rule and blank backs
    want_scenes = [front + 2 * k + 1 for k in range(nsc)]
    if img_pages != want_scenes:
        miss = sorted(set(want_scenes) - set(img_pages))
        extra = sorted(set(img_pages) - set(want_scenes))
        fail(f"picture pages are wrong: missing on {miss[:8]}, unexpected on {extra[:8]}")
    if sorted(scene_pages) != want_scenes:
        fail("manifest scene pages do not follow the odd page rule")
    for no in range(front + 1, n + 1):
        if no % 2 == 0:
            pg = doc[no - 1]
            if pg.get_images() or pg.get_drawings():
                fail(f"page {no}: blank back has a picture or drawing")
            t = _norm(texts[no - 1])
            if back_mode == "none":
                if t:
                    fail(f"page {no}: blank back has text '{t[:30]}'")
            elif back_mode == "number":
                if t != str(no):
                    fail(f"page {no}: blank back should show only its number, found '{t[:30]}'")
            elif back_mode == "line":
                if not t.startswith(str(no)) and not t.endswith(str(no)):
                    fail(f"page {no}: blank back does not show its number")
            else:
                fail(f"unknown blank_back mode '{back_mode}'")
            pm = pg.get_pixmap(dpi=36, colorspace=fitz.csGRAY)
            arr = np.frombuffer(pm.samples, dtype=np.uint8)
            if back_mode == "none" and arr.min() < 250:
                fail(f"page {no}: blank back does not render all white")
    # ------------------------------------------------------------ page numbers
    for no in range(2, n + 1):
        if no > front and no % 2 == 0 and back_mode == "none":
            continue
        if not re.search(rf"(?m)^\s*{no}\s*$", texts[no - 1]):
            fail(f"page {no}: its page number is not on the page")
    if re.search(r"(?m)^\s*1\s*$", texts[0]):
        fail("page 1 (title page) shows a page number")
    # ------------------------------------------------------------ verses round trip
    flat = [_norm(t) for t in texts]
    for s in man["scenes"]:
        p = s["page"]
        if not (1 <= p <= n):
            fail(f"scene {s['n']}: page {p} outside the PDF")
            continue
        t = flat[p - 1]
        if _norm(s["verse"]) not in t:
            fail(f"scene {s['n']} (page {p}): the verse did not come back out of the PDF word for word")
        if _norm(s["ref"]) not in t:
            fail(f"scene {s['n']} (page {p}): the reference '{s['ref']}' is not on the page")
        for w in (s.get("art") or {}).get("warnings", []):
            warns.append(f"scene {s['n']}: {w}")
    # ------------------------------------------------------------ translations named on the copyright page
    names = {"WEB": "World English Bible", "KJV": "King James"}
    used = sorted({s.get("translation") for s in man["scenes"] if s.get("translation")})
    info["translations_used"] = used
    cp = flat[1] if len(flat) > 1 else ""
    for t in used:
        if t not in names:
            fail(f"unknown translation '{t}' in the manifest")
        elif names[t].lower() not in cp.lower():
            (warns if allow_placeholders else errs).append(
                f"verses from the {names[t]} ({t}) are used but the copyright page (page 2) does not name it")
    # ------------------------------------------------------------ placeholders and author
    ph = [i + 1 for i, t in enumerate(flat) if "PLACEHOLDER" in t]
    if ph:
        (warns if allow_placeholders else errs).append(f"PLACEHOLDER text still on pages {ph[:12]}{' ...' if len(ph) > 12 else ''}")
    if not man.get("author") or not re.search(re.escape(man["author"]), flat[0] if flat else ""):
        (warns if allow_placeholders else errs).append("no author name on the title page (run 'Put my name in the books' first)")
    if not man.get("title") or _norm(man["title"]) not in (flat[0] if flat else ""):
        fail("the title is not on the title page")
    return result()


def print_report(rep):
    print(("PASS" if rep["ok"] else "FAIL") + f"  {rep['pdf']}")
    for k, v in rep["info"].items():
        print(f"  {k}: {v}")
    for w in rep["warnings"][:40]:
        print("  WARNING: " + w)
    if len(rep["warnings"]) > 40:
        print(f"  ... {len(rep['warnings']) - 40} more warnings")
    for e in rep["errors"][:60]:
        print("  ERROR: " + e)
    if len(rep["errors"]) > 60:
        print(f"  ... {len(rep['errors']) - 60} more errors")


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    allow = "--allow-placeholders" in argv
    if not args:
        print(__doc__)
        return 2
    pdf = args[0]
    mf = args[1] if len(args) > 1 else os.path.join(os.path.dirname(os.path.abspath(pdf)), "manifest.json")
    try:
        rep = validate(pdf, mf, allow)
    except Exception as e:  # noqa: BLE001  damaged PDF: say so in one line
        print(f"FAIL  {pdf}")
        print(f"  ERROR: could not check the file: {type(e).__name__}: {e}")
        return 1
    print_report(rep)
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
