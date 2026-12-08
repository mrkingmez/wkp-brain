"""Turn Zac's two art pictures into the finished KDP cover PDF for each book.

Put front-art.png and back-art.png (or .jpg) in KDP\\books\\<book>\\ and run:  python make_covers.py
The art is only placed, cropped to fit and given its words. Sizes come from cover-size.json (built from
the real page count). Layout and colors follow KDP\\books\\cover-prompts-2026-12-02.md. Writes cover.pdf
(CMYK, 300 dpi) and cover-preview.png. Books without both pictures are skipped.
"""
import argparse
import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BOOKS = os.path.join(os.path.dirname(os.path.dirname(HERE)), "KDP", "books")
DPI = 300
FONTS = os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts")

COVERS = {
    "thistle-and-quill": {
        "bg": "#2B1B3D", "title_color": "#F6EEDC", "accent": "#D9A441", "text": "#F6EEDC",
        "bold": "georgiab.ttf", "plain": "georgia.ttf", "title_lines": 2,
        "back": ["A gate left open. A teapot gone missing. A village where nobody saw the whole thing.",
                 "Welcome to Thistlecombe. You bring the pencil.",
                 "60 mysteries, Easy to Hard", "Large print clues and roomy grids", "Full answers in the back"],
    },
    "tin-whistle": {
        "bg": "#14213D", "title_color": "#FFC93C", "accent": "#FFF4D6", "text": "#FFF4D6",
        "bold": "ARLRDBD.TTF", "plain": "arial.ttf",
        "back": ["Somebody swapped the sign on the clubhouse door, and nobody is owning up.",
                 "Five cases. Each one ends with a Closer puzzle that names who did it.",
                 "Sudoku, logic grids, mazes and more", "No guessing needed", "Answers in the back"],
    },
    "brass-key": {
        "bg": "#12263A", "title_color": "#FBF3DC", "accent": "#C9A227", "text": "#FBF3DC",
        "bold": "georgiab.ttf", "plain": "georgia.ttf",
        "back": ["One puzzle. One page. Big, clear numbers.",
                 "100 sudoku puzzles with room to pencil in notes.",
                 "25 each: Easy, Medium, Hard, Expert", "No puzzle needs a guess", "Answers in the back"],
    },
}


def px(inches):
    return int(round(inches * DPI))


def font(name, size):
    path = os.path.join(FONTS, name)
    if not os.path.exists(path):
        path = os.path.join(FONTS, "georgiab.ttf" if "b" in name.lower() else "georgia.ttf")
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def fit(d, text, fname, size, width, max_lines):
    while True:
        f = font(fname, size)
        lines = wrap(d, text, f, width)
        if (len(lines) <= max_lines and all(d.textlength(x, font=f) <= width for x in lines)) or size <= 30:
            return f, lines
        size -= 6


def place(canvas, art_path, x, w, h):
    """Fill the panel with the art: scale to cover it, crop the overflow evenly."""
    art = Image.open(art_path).convert("RGB")
    s = max(w / art.width, h / art.height)
    art = art.resize((int(art.width * s + 0.5), int(art.height * s + 0.5)), Image.LANCZOS)
    left, top = (art.width - w) // 2, (art.height - h) // 2
    canvas.paste(art.crop((left, top, left + w, top + h)), (x, 0))
    return s


def shade(canvas, box, color, alpha):
    """A soft panel of the book color so the words stay readable on any picture."""
    region = canvas.crop(box)
    canvas.paste(Image.blend(region, Image.new("RGB", region.size, color), alpha), box[:2])


def centered(d, lines, f, cx, y, color, lead=1.18):
    for line in lines:
        d.text((cx, y), line, font=f, fill=color, anchor="ma")
        y += int(f.size * lead)
    return y


def make(name, folder, front, back, author, out_pdf):
    st = COVERS[name]
    with open(os.path.join(BOOKS, name, "cover-size.json"), encoding="utf-8") as f:
        size = json.load(f)
    with open(os.path.join(HERE, "configs", name + ".json"), encoding="utf-8") as f:
        cfg = json.load(f)
    spine_in = size["pages"] * 0.002252
    bleed, trim_w = 0.125, 8.5
    W, H = px(2 * bleed + 2 * trim_w + spine_in), px(11.25)
    back_w = px(bleed + trim_w)
    front_x = px(bleed + trim_w + spine_in)
    img = Image.new("RGB", (W, H), st["bg"])
    soft = []
    if place(img, back, 0, back_w, H) > 1.6:
        soft.append("back")
    if place(img, front, front_x, W - front_x, H) > 1.6:
        soft.append("front")

    # front: series, title, subtitle, author. Words are exactly what goes in the KDP boxes.
    fw = px(7.4)
    cx = front_x + px(trim_w / 2)
    shade(img, (front_x, 0, W, px(5.9)), st["bg"], 0.72)
    shade(img, (front_x, px(9.85), W, H), st["bg"], 0.80)
    d = ImageDraw.Draw(img)
    series, volume = cfg["series"].split(", ")
    f, lines = fit(d, f"{series.upper()}  \u00b7  {volume.upper()}", st["plain"], px(0.27), fw, 1)
    centered(d, lines, f, cx, px(0.5), st["accent"])
    f, lines = fit(d, cfg["title"], st["bold"], px(1.0), fw, st.get("title_lines", 3))
    y = centered(d, lines, f, cx, px(1.05), st["title_color"], 1.08)
    f, lines = fit(d, cfg["subtitle"], st["plain"], px(0.34), fw, 3)
    y = centered(d, lines, f, cx, y + px(0.2), st["text"])
    if y > px(5.9):
        raise ValueError(f"{name}: front cover words run past the title panel")
    if author:
        f, lines = fit(d, author, st["bold"], px(0.45), fw, 1)
        centered(d, lines, f, cx, px(10.2), st["text"])

    # back: blurb and three points; the barcode corner stays empty
    shade(img, (px(0.45), px(0.8), px(8.2), px(6.6)), st["bg"], 0.80)
    d = ImageDraw.Draw(img)
    bx, bw, y = px(0.85), px(6.95), px(1.2)
    for i, para in enumerate(st["back"]):
        f = font(st["bold"] if i == 0 else st["plain"], px(0.36 if i == 0 else 0.27))
        text = ("\u2022  " + para) if i >= 2 else para
        for line in wrap(d, text, f, bw):
            d.text((bx, y), line, font=f, fill=st["accent"] if i == 0 else st["text"])
            y += int(f.size * 1.3)
        y += px(0.28 if i < 2 else 0.05)
    if y > px(6.6):
        raise ValueError(f"{name}: back cover words run past their panel")
    d.rectangle((px(6.375), px(9.675), px(8.375), px(10.875)), fill="white")      # KDP prints the barcode here

    # spine: flat color, words read top to bottom, at least 0.0625 in clear on each side
    spine_x, spine_w = back_w, front_x - back_w
    d.rectangle((spine_x, 0, front_x - 1, H), fill=st["bg"])
    room = spine_w - 2 * px(0.0625)
    text = "   ".join(t for t in (series.upper(), cfg["title"], author) if t)
    size_px = room + 8
    while True:
        f = font(st["bold"], size_px)
        l, t, r, b = d.textbbox((0, 0), text, font=f)
        if (b - t <= room and r - l <= px(10.2)) or size_px <= 14:
            break
        size_px -= 1
    strip = Image.new("RGB", (r - l, b - t), st["bg"])
    ImageDraw.Draw(strip).text((-l, -t), text, font=f, fill=st["title_color"])
    strip = strip.rotate(-90, expand=True)
    img.paste(strip, (spine_x + (spine_w - strip.width) // 2, (H - strip.height) // 2))

    img.convert("CMYK").save(out_pdf, "PDF", resolution=DPI, quality=95)
    img.resize((W // 4, H // 4), Image.LANCZOS).save(os.path.splitext(out_pdf)[0] + "-preview.png")
    return W, H, soft


def find(folder, stem):
    for ext in (".png", ".jpg", ".jpeg"):
        p = os.path.join(folder, stem + ext)
        if os.path.exists(p):
            return p
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--art", help="folder holding <book>\\front-art and back-art (default KDP\\books)")
    ap.add_argument("--out", help="where to write (default: beside the art)")
    a = ap.parse_args(argv)
    author = ""
    name_file = os.path.join(HERE, "author.txt")
    if os.path.exists(name_file):
        with open(name_file, encoding="utf-8-sig") as f:
            author = f.read().strip()
    if not author:
        print("No author name yet. Run 'Put my name in the books' first.")
        return 1
    for name in COVERS:
        folder = os.path.join(a.art or BOOKS, name)
        front, back = find(folder, "front-art"), find(folder, "back-art")
        if not (front and back):
            print(f"{name}: waiting for front-art and back-art pictures, skipped")
            continue
        out = os.path.join(a.out or folder, "cover.pdf" if not a.out else name + "-cover.pdf")
        W, H, soft = make(name, folder, front, back, author, out)
        print(f"{name}: wrote {out} ({W} x {H} px)")
        if soft:
            print(f"   the {' and '.join(soft)} picture is small and may print soft. Upscale it once and run this again.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
