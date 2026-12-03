r"""Doctor Doom expose end card, 2026-11-30. Original look: dark riveted steel plates, toxic green glow, scan sweep,
corner wedges. Code-built (Pillow), text and shapes only, no picture of the character, no studio logo/font/art.
1920x1080, 30 fps, 12 s (360 frames). Same YouTube end-screen slots as the AKT/VQ/PJ cards:
tiles (190,420,830,780) and (1090,420,1730,780), subscribe ring centre (960,600) r 90, drawn from frame 20.
Sounds (owned): P:\Sounds\Sound FX\Adobe\Impacts\.   python make_doom_end_card.py --outdir <dir>
"""
import argparse, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_arcade_kit import W, H, render  # noqa: E402

IMPACT = r"C:\Windows\Fonts\impact.ttf"
SERIF = r"C:\Windows\Fonts\constanb.ttf"
SERIFI = r"C:\Windows\Fonts\constani.ttf"
SH = r"P:\Sounds\Sound FX\Adobe\Impacts\Impact Sword Impact On Metal Shield 01.wav"
SW = r"P:\Sounds\Sound FX\Adobe\Impacts\Impact Sword Impacts 02.wav"
for p in (SH, SW):
    assert os.path.exists(p), p
GREEN, WHITE, STEEL = (80, 255, 140), (255, 255, 255), (150, 165, 160)
TILES = [(190, 420, 830, 780), (1090, 420, 1730, 780)]
RING = (960, 600, 90)
def fnt(p, s): return ImageFont.truetype(p, s)
def dim(c, k, a=255): return tuple(int(v * k) for v in c) + (a,)

def plate():
    rng = np.random.default_rng(5)
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.zeros((H, W, 3)); a[:] = (16, 22, 20)
    a += rng.normal(0, 3, (H, W, 1))
    a *= (1 - 0.6 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2)[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    for x in range(0, W, 240): d.line((x, 90, x, H - 90), fill=(6, 10, 9, 255), width=3)
    for y in (90, H - 90): d.line((0, y, W, y), fill=(6, 10, 9, 255), width=3)
    for x in range(120, W, 240):
        for y in (100, H - 100):
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(40, 50, 47, 255), outline=(8, 12, 11, 255))
    return im

def tile(d, box, label, k):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(2, 10, 6, int(150 * k)), outline=dim(GREEN, k), width=4)
    d.rectangle((x0 - 10, y0 - 10, x1 + 10, y1 + 10), outline=dim(STEEL, k), width=3)
    for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.polygon([(cx - 10 * sx, cy - 10 * sy), (cx + 40 * sx, cy - 10 * sy), (cx - 10 * sx, cy + 40 * sy)], fill=dim(STEEL, k))
    d.text(((x0 + x1) // 2, y0 - 50), label, font=fnt(SERIF, 34), fill=dim(GREEN, k), anchor="mm")

def frame(bg, i, n):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sl = min(1.0, i / 14); off = int((1 - sl) * 120)
    d.rectangle((0, 74 - off, W, 80 - off), fill=GREEN + (255,)); d.rectangle((0, H - 80 + off, W, H - 74 + off), fill=GREEN + (255,))
    if i >= 8:
        k = min(1.0, (i - 8) / 10)
        d.text((960, 124), "THE DOOM FILE IS CLOSED", font=fnt(SERIFI, 52), fill=dim(GREEN, k), anchor="mm")
    if i >= 36:
        k = min(1.0, (i - 36) / 8)
        d.text((960, 235), "THANKS FOR WATCHING", font=fnt(IMPACT, 104), anchor="mm", fill=dim(WHITE, k), stroke_width=5, stroke_fill=(0, 30, 12, int(255 * k)))
    if i >= 20:
        k = min(1.0, (i - 20) / 10)
        for box, lab in zip(TILES, ["LATEST UPLOAD", "BEST FOR YOU"]): tile(d, box, lab, k)
        cx, cy, r = RING; rr = int(r * (1 + 0.04 * np.sin(i * 0.22)))
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=dim(GREEN, k), width=6)
        d.text((cx, cy + r + 42), "SUBSCRIBE", font=fnt(SERIF, 36), fill=dim(GREEN, k), anchor="mm")
    if i >= 70:
        k = min(1.0, (i - 70) / 12)
        d.text((960, 905), "NEXT: FROSTCAST, EVERY WEDNESDAY 9 PM ET", font=fnt(SERIF, 50), fill=dim(WHITE, k), anchor="mm")
    if i >= 110:
        k = min(1.0, (i - 110) / 12)
        d.text((960, 972), "THE WINTER WOLF'S DEN", font=fnt(SERIFI, 40), fill=dim(STEEL, k), anchor="mm")
    im = Image.alpha_composite(bg, ov)
    sy = int((i % 120) / 120 * (H - 180)) + 90
    sw = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sw).rectangle((0, sy, W, sy + 3), fill=GREEN + (60,))
    im = Image.alpha_composite(im, sw)
    k = 1.0
    if i < 6: k = i / 6
    if i > n - 8: k = max(0.0, (n - i) / 8)
    return Image.eval(im.convert("RGB"), lambda v: int(v * k))

def touch_test():
    d = ImageDraw.Draw(Image.new("RGB", (W, H)))
    items = {"top": ((960, 124), SERIFI, 52, "THE DOOM FILE IS CLOSED"), "thanks": ((960, 235), IMPACT, 104, "THANKS FOR WATCHING"),
             "next": ((960, 905), SERIF, 50, "NEXT: FROSTCAST, EVERY WEDNESDAY 9 PM ET"), "wwd": ((960, 972), SERIFI, 40, "THE WINTER WOLF'S DEN")}
    zones = {"tileL": (190, 350, 830, 792), "tileR": (1090, 350, 1730, 792), "ring+label": (860, 500, 1060, 732)}
    bad = 0
    for k, (xy, f, s, t) in items.items():
        b = d.textbbox(xy, t, font=fnt(f, s), anchor="mm")
        inside = b[0] >= 96 and b[2] <= 1824 and b[1] >= 84 and b[3] <= 1026
        hit = [z for z, zb in zones.items() if not (b[2] < zb[0] or b[0] > zb[2] or b[3] < zb[1] or b[1] > zb[3])]
        print(f"TEXT {k}: box {b} inside={inside} zone_hits={hit}"); bad += (not inside) + len(hit)
    print("TOUCH TEST", "PASS" if bad == 0 else "FAIL"); return bad

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--outdir", default=r"P:\WWD Kit\Cards"); a = ap.parse_args()
    if touch_test(): sys.exit(1)
    bg = plate(); n = 360
    out = os.path.join(a.outdir, "End Card - Doctor Doom Expose.mov")
    assert not os.path.exists(out), "exists, never overwrite"
    f = lambda i: frame(bg, i, n)
    render(f, n, out, [(SH, 0, 0.4), (SH, 1200, 0.5), (SW, 2350, 0.4)], alpha=False)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-c:a", "aac", "-b:a", "192k", out.replace(".mov", " (MP4).mp4")], check=True)
    f(200).save(out.replace(".mov", ".png"))
    print("done", out)
