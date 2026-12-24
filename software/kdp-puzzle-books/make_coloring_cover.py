"""Cover for a coloring book: Zac's front picture plus title, subtitle, author, spine and back, all typeset here.

    python make_coloring_cover.py configs\\scripture-peace.json
    python make_coloring_cover.py configs\\scripture-peace.json --art D:\\x\\art --out D:\\x\\out --pages 84

Reads <art folder>\\Scripture-Cover.png (the file name is "cover_art" in the config) as the FRONT picture.
The back is a flat book color with the back-cover words from the copy file. The spine is flat color with the
title and author when the page count is 79 or more (KDP-SPECS.md section 4). Page count comes from the
interior manifest beside the output (or --pages / the config). Writes cover.pdf (CMYK, 300 dpi, full wrap),
cover-preview.png and cover-guide.pdf/png. Nothing is uploaded.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import reportlab  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import cover_template  # noqa: E402
import make_covers as mc  # noqa: E402
from kdp_puzzles import coloring, specs  # noqa: E402

BLEED, TRIM_W = 0.125, 8.5


def _font(name, size):
    """Windows font if present (same look as the puzzle covers), else Bitstream Vera from reportlab (Mac)."""
    path = os.path.join(mc.FONTS, name)
    if not os.path.exists(path):
        path = os.path.join(os.path.dirname(reportlab.__file__), "fonts", "VeraBd.ttf" if "b" in name.lower() else "Vera.ttf")
    return ImageFont.truetype(path, size)


mc.font = _font


def make(cfg, front_art, author, out_dir, pages):
    st = cfg["cover"]
    copy = coloring.load_copy(cfg)
    size = cover_template.wrap_size(pages, cfg["trim"], "white")
    spine_in = size["spine_in"]
    W, H = mc.px(size["width_in"]), mc.px(size["height_in"])
    back_w = mc.px(BLEED + TRIM_W)
    front_x = mc.px(BLEED + TRIM_W + spine_in)
    img = Image.new("RGB", (W, H), st["bg"])
    s = mc.place(img, front_art, front_x, W - front_x, H)
    soft = s > 1.6
    fw = mc.px(7.4)
    cx = front_x + mc.px(TRIM_W / 2)
    ink = st.get("front_ink")          # dark lettering straight on a pale sky, no shaded panel
    if not ink:
        mc.shade(img, (front_x, 0, W, mc.px(5.9)), st["bg"], 0.72)
    mc.shade(img, (front_x, mc.px(9.85), W, H), st["bg"], 0.80)
    d = ImageDraw.Draw(img)
    y = mc.px(0.55)
    if cfg.get("series"):
        f, lines = mc.fit(d, cfg["series"].upper(), st["plain"], mc.px(0.24), fw, 2)
        y = mc.centered(d, lines, f, cx, y, ink or st["accent"]) + mc.px(0.1)
    f, lines = mc.fit(d, cfg["title"], st["bold"], mc.px(1.0), fw, st.get("title_lines", 3))
    y = mc.centered(d, lines, f, cx, y, ink or st["title_color"], 1.08)
    if cfg.get("subtitle"):
        f, lines = mc.fit(d, cfg["subtitle"], st["plain"], mc.px(0.34), fw, 3)
        y = mc.centered(d, lines, f, cx, y + mc.px(0.2), ink or st["text"])
    if y > mc.px(5.9):
        raise ValueError("front cover words run past the title panel")
    if author:
        f, lines = mc.fit(d, author, st["bold"], mc.px(0.45), fw, 1)
        mc.centered(d, lines, f, cx, mc.px(10.2), st["text"])
    # back: flat color, blurb and points, barcode corner empty and white
    d.rectangle((0, 0, back_w - 1, H), fill=st["bg"])
    bx, bw, y = mc.px(0.85), mc.px(6.95), mc.px(1.2)
    for i, para in enumerate(copy["back_cover"]):
        f = mc.font(st["bold"] if i == 0 else st["plain"], mc.px(0.36 if i == 0 else 0.27))
        text = ("\u2022  " + para) if i >= 2 else para
        for line in mc.wrap(d, text, f, bw):
            d.text((bx, y), line, font=f, fill=st["accent"] if i == 0 else st["text"])
            y += int(f.size * 1.3)
        y += mc.px(0.28 if i < 2 else 0.05)
    if y > mc.px(9.4):
        raise ValueError("back cover words run into the barcode area")
    d.rectangle((mc.px(6.375), mc.px(9.675), mc.px(8.375), mc.px(10.875)), fill="white")
    # spine
    spine_x, spine_w = back_w, front_x - back_w
    d.rectangle((spine_x, 0, front_x - 1, H), fill=st["bg"])
    spine_pt = None
    if st.get("spine_text", True) and size["spine_text_ok"]:
        room = spine_w - 2 * mc.px(0.0625)
        text = "   ".join(t for t in (cfg["title"], author) if t)
        size_px = room + 8
        while True:
            f = mc.font(st["bold"], size_px)
            l, t, r, b = d.textbbox((0, 0), text, font=f)
            if (b - t <= room and r - l <= mc.px(10.2)) or size_px <= 14:
                break
            size_px -= 1
        strip = Image.new("RGB", (r - l, b - t), st["bg"])
        ImageDraw.Draw(strip).text((-l, -t), text, font=f, fill=st["title_color"])
        strip = strip.rotate(-90, expand=True)
        img.paste(strip, (spine_x + (spine_w - strip.width) // 2, (H - strip.height) // 2))
        spine_pt = round(size_px * 72 / mc.DPI, 1)
    os.makedirs(out_dir, exist_ok=True)
    pdf = os.path.join(out_dir, "cover.pdf")
    img.convert("CMYK").save(pdf, "PDF", resolution=mc.DPI, quality=95)
    img.resize((W // 4, H // 4), Image.LANCZOS).save(os.path.join(out_dir, "cover-preview.png"))
    cover_template.build(pages, out_dir, cfg["trim"], "white", cfg["title"])
    return {"pdf": pdf, "px": (W, H), "wrap_in": (size["width_in"], size["height_in"]), "spine_in": spine_in,
            "spine_text_pt": spine_pt, "front_art_soft": soft, "front_art_scale": round(s, 2)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config")
    ap.add_argument("--art", help="folder holding the cover picture (default: art_dir in the config)")
    ap.add_argument("--out", help="output folder (default: KDP\\books\\<name>)")
    ap.add_argument("--pages", type=int, help="page count (default: from manifest.json in --out, else the config)")
    a = ap.parse_args(argv)
    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    author = cfg.get("author", "")
    name_file = os.path.join(HERE, "author.txt")
    if not author and os.path.exists(name_file):
        with open(name_file, encoding="utf-8-sig") as f:
            author = f.read().strip()
    if not author:
        print("No author name yet. Run 'Put my name in the books' first.")
        return 1
    out = a.out or os.path.join(os.path.dirname(os.path.dirname(HERE)), "KDP", "books", cfg["name"])
    art_dir = coloring.resolve(a.art or cfg["art_dir"])
    front = os.path.join(art_dir, cfg.get("cover_art", "Scripture-Cover.png"))
    if not os.path.exists(front):
        print(f"waiting for the cover picture: {front}")
        return 1
    pages = a.pages
    mf = os.path.join(out, "manifest.json")
    if not pages and os.path.exists(mf):
        with open(mf, encoding="utf-8") as f:
            pages = json.load(f)["pages"]
    pages = pages or cfg.get("target_pages")
    try:
        r = make(cfg, front, author, out, pages)
    except ValueError as e:
        print(f"COVER FAILED: {e}")
        return 2
    print(f"wrote {r['pdf']} ({r['px'][0]} x {r['px'][1]} px, {r['wrap_in'][0]} x {r['wrap_in'][1]} in, spine {r['spine_in']} in)")
    if r["spine_text_pt"] is not None:
        print(f"spine text is about {r['spine_text_pt']} pt tall: very small. Look at cover-preview.png; "
              "set cover.spine_text to false in the config to leave the spine plain.")
    if r["front_art_soft"]:
        print("the front picture is small and may print soft. Upscale it once and run this again.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
