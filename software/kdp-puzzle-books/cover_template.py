"""Paperback cover wrap guide (back + spine + front), sized from the KDP spine formula.

    python cover_template.py --pages 110 --out D:\\WKP\\KDP\\books\\brass-key
    python cover_template.py --manifest D:\\WKP\\KDP\\books\\brass-key\\manifest.json

Writes cover-guide.pdf (vector guides at the exact wrap size) and cover-guide.png (same layout at 300 dpi,
the canvas size for the art), and prints the numbers. The guide lines must NOT be in the uploaded cover:
put the art on a layer above the guide and hide the guide before exporting.

Numbers (KDP-SPECS.md section 4, COV): spine = pages x 0.002252 in (white paper) or x 0.0025 (cream);
full width = bleed + trim width + spine + trim width + bleed; height = bleed + trim height + bleed;
bleed 0.125 in; keep text 0.25 in inside the trim; barcode box 2 x 1.2 in on the back, at least 0.25 in
from the spine and the trim; spine text only at 79 pages or more.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from reportlab.lib.colors import Color  # noqa: E402
from reportlab.pdfgen import canvas as rl_canvas  # noqa: E402

from kdp_puzzles import specs  # noqa: E402
from kdp_puzzles.core import FONT, FONT_B, register_fonts  # noqa: E402

PT = 72.0
SAFE = 0.25


def wrap_size(pages, trim="8.5x11", paper="white"):
    specs.check_page_count(pages, trim)
    tw, th = specs.TRIMS[trim]
    spine = pages * specs.SPINE_PER_PAGE[paper]
    return {"pages": pages, "trim": trim, "paper": paper, "spine_in": round(spine, 4),
            "width_in": round(2 * specs.BLEED + 2 * tw + spine, 4), "height_in": round(2 * specs.BLEED + th, 4),
            "trim_w_in": tw, "trim_h_in": th, "bleed_in": specs.BLEED,
            "spine_text_ok": pages >= specs.SPINE_TEXT_MIN_PAGES,
            "px_300dpi": (round((2 * specs.BLEED + 2 * tw + spine) * 300), round((2 * specs.BLEED + th) * 300))}


def draw_guide(c, s, title=""):
    b, tw, th, sp = s["bleed_in"] * PT, s["trim_w_in"] * PT, s["trim_h_in"] * PT, s["spine_in"] * PT
    W, H = s["width_in"] * PT, s["height_in"] * PT
    red, blue, green, gray = Color(0.85, 0.1, 0.1), Color(0.1, 0.3, 0.85), Color(0.1, 0.6, 0.2), Color(0.5, 0.5, 0.5)
    back_x, spine_x, front_x = b, b + tw, b + tw + sp
    c.setFillColor(Color(1, 1, 1))
    c.rect(0, 0, W, H, stroke=0, fill=1)
    # bleed area tint
    c.setFillColor(Color(1, 0.9, 0.9))
    c.rect(0, 0, W, b, stroke=0, fill=1)
    c.rect(0, H - b, W, b, stroke=0, fill=1)
    c.rect(0, 0, b, H, stroke=0, fill=1)
    c.rect(W - b, 0, b, H, stroke=0, fill=1)
    # trim line
    c.setStrokeColor(red)
    c.setLineWidth(1)
    c.rect(b, b, W - 2 * b, H - 2 * b)
    # spine
    c.setStrokeColor(blue)
    c.line(spine_x, 0, spine_x, H)
    c.line(front_x, 0, front_x, H)
    # safe zones (text stays inside)
    c.setStrokeColor(green)
    c.setDash(6, 4)
    sz = SAFE * PT
    c.rect(back_x + sz, b + sz, tw - 2 * sz, th - 2 * sz)
    c.rect(front_x + sz, b + sz, tw - 2 * sz, th - 2 * sz)
    c.setDash()
    # barcode box, bottom right of the back cover, 0.25 in clear of the spine and the bottom trim
    bw, bh = specs.BARCODE["suggested"][0] * PT, specs.BARCODE["suggested"][1] * PT
    gap = specs.BARCODE["clear_of_edges"] * PT
    bx, by = spine_x - gap - bw, b + gap
    c.setStrokeColor(gray)
    c.setFillColor(Color(0.93, 0.93, 0.93))
    c.rect(bx, by, bw, bh, stroke=1, fill=1)
    c.setFillColor(gray)
    c.setFont(FONT, 8)
    c.drawCentredString(bx + bw / 2, by + bh / 2 + 4, "BARCODE AREA (KDP adds it)")
    c.drawCentredString(bx + bw / 2, by + bh / 2 - 8, "2 x 1.2 in, keep clear, white")
    # labels
    c.setFillColor(gray)
    c.setFont(FONT_B, 28)
    c.drawCentredString(back_x + tw / 2, b + th / 2, "BACK")
    c.drawCentredString(front_x + tw / 2, b + th / 2, "FRONT")
    c.setFont(FONT, 10)
    lines = [title, f"Full wrap {s['width_in']} x {s['height_in']} in  ({s['px_300dpi'][0]} x {s['px_300dpi'][1]} px at 300 dpi)",
             f"{s['pages']} pages, {s['paper']} paper, spine {s['spine_in']} in, trim {s['trim']}, bleed {s['bleed_in']} in",
             "Red = trim. Pink = bleed (art must fill it). Blue = spine. Green dashed = keep text inside.",
             "Hide this guide layer before you export the cover PDF."]
    yy = b + th / 2 - 40
    for ln in lines:
        if ln:
            c.drawCentredString(front_x + tw / 2, yy, ln)
            yy -= 14
    c.saveState()
    c.translate(spine_x + sp / 2 + 3, b + th / 2)
    c.rotate(90)
    c.setFont(FONT, 6 if sp < 20 else 8)
    c.drawCentredString(0, 0, "SPINE" + (" (text allowed, 79+ pages)" if s["spine_text_ok"] else " (no text under 79 pages)"))
    c.restoreState()


def build(pages, out_dir, trim="8.5x11", paper="white", title="", png=True):
    register_fonts()
    os.makedirs(out_dir, exist_ok=True)
    s = wrap_size(pages, trim, paper)
    pdf = os.path.join(out_dir, "cover-guide.pdf")
    c = rl_canvas.Canvas(pdf, pagesize=(s["width_in"] * PT, s["height_in"] * PT), invariant=1)
    c.setTitle("Cover wrap guide " + title)
    draw_guide(c, s, title)
    c.showPage()
    c.save()
    s["pdf"] = pdf
    if png:
        import pymupdf
        doc = pymupdf.open(pdf)
        p = os.path.join(out_dir, "cover-guide.png")
        doc[0].get_pixmap(dpi=300).save(p)
        s["png"] = p
    with open(os.path.join(out_dir, "cover-size.json"), "w", encoding="utf-8") as f:
        json.dump(s, f, indent=1)
    return s


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages", type=int)
    ap.add_argument("--manifest", help="read page count, trim and title from a build manifest")
    ap.add_argument("--out")
    ap.add_argument("--trim", default="8.5x11")
    ap.add_argument("--paper", default="white", choices=sorted(specs.SPINE_PER_PAGE))
    ap.add_argument("--title", default="")
    ap.add_argument("--no-png", action="store_true")
    a = ap.parse_args(argv)
    pages, trim, title, out = a.pages, a.trim, a.title, a.out
    if a.manifest:
        with open(a.manifest, encoding="utf-8") as f:
            m = json.load(f)
        pages, trim, title = m["pages"], m["trim"], title or m["title"]
        out = out or os.path.dirname(os.path.abspath(a.manifest))
    if not pages or not out:
        ap.error("give --pages and --out, or --manifest")
    s = build(pages, out, trim, a.paper, title, not a.no_png)
    for k, v in s.items():
        print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
