r"""Doom expose text cards, 2026-12-02. Code-built (Pillow + ffmpeg pipe), no AI, no audio, no studio art or fonts.
1920x1080, 30 fps, H.264 MP4 plus a PNG (a held frame) per card. Look matches the Doom end card (riveted steel, toxic green).
Run: python make_doom_expose_cards.py --outdir <dir>      (never overwrites)
Sources of words: draft-07-C-doom-narrates.md section 9 and 10; Doom-Expose-Asset-Check-Pictures.md beats 10, 69, 140, 141, 143, 144, 148.
"""
import argparse, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_doom_end_card import plate  # noqa: E402

W, H, FPS = 1920, 1080, 30
IMPACT = r"C:\Windows\Fonts\impact.ttf"
SERIF = r"C:\Windows\Fonts\constanb.ttf"
SERIFI = r"C:\Windows\Fonts\constani.ttf"
MONO = r"C:\Windows\Fonts\consolab.ttf"
LOGO = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\WWD-logo-transparent.png"
GREEN, WHITE, STEEL, RED = (80, 255, 140), (255, 255, 255), (150, 165, 160), (225, 30, 30)
def fnt(p, s): return ImageFont.truetype(p, s)
def dim(c, k, a=255): return tuple(int(v * k) for v in c) + (a,)
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ramp(i, start, length): return ease((i - start) / length)

def red_plate():
    rng = np.random.default_rng(9)
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.zeros((H, W, 3)); a[:] = (14, 8, 8)
    a += rng.normal(0, 3, (H, W, 1))
    a *= (1 - 0.75 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

def bars(d, k, col, off=0):
    d.rectangle((0, 74 - off, W, 80 - off), fill=col + (255,)); d.rectangle((0, H - 80 + off, W, H - 74 + off), fill=col + (255,))

def finish(im, i, n, scan_col):
    sw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sy = int((i % 120) / 120 * (H - 180)) + 90
    ImageDraw.Draw(sw).rectangle((0, sy, W, sy + 3), fill=scan_col + (50,))
    im = Image.alpha_composite(im, sw)
    k = 1.0
    if i < 5: k = i / 5
    if i > n - 6: k = max(0.0, (n - i) / 6)
    return Image.eval(im.convert("RGB"), lambda v: int(v * k))

def center(d, y, text, font, fill, stroke=0, sfill=(0, 0, 0, 255), x=960):
    d.text((x, y), text, font=font, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=sfill)

# ---------- 1 EARTH-616
def f_616(bg, i, n):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bars(d, 1, GREEN, int((1 - ramp(i, 0, 14)) * 120))
    k = ramp(i, 6, 14); center(d, 400, "THE MAIN UNIVERSE", fnt(SERIFI, 58), dim(GREEN, k))
    k = ramp(i, 14, 16); sc = 1.12 - 0.12 * k
    font = fnt(IMPACT, int(260 * sc)); center(d, 540, "EARTH-616", font, dim(WHITE, k), 6, (0, 40, 16, int(255 * k)))
    # glow
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).text((960, 540), "EARTH-616", font=font, anchor="mm", fill=GREEN + (int(120 * k),))
    glow = glow.filter(ImageFilter.GaussianBlur(22))
    k2 = ramp(i, 30, 16); w = int(560 * k2)
    d.rectangle((960 - w, 700, 960 + w, 706), fill=dim(GREEN, k2))
    k3 = ramp(i, 40, 14); center(d, 770, "THE SIX ONE SIX", fnt(SERIF, 44), dim(STEEL, k3))
    im = Image.alpha_composite(Image.alpha_composite(bg, glow), ov)
    return finish(im, i, n, GREEN)

# ---------- 2 RANKING RULE
def f_rank(bg, i, n):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bars(d, 1, GREEN, int((1 - ramp(i, 0, 14)) * 120))
    k = ramp(i, 4, 14); center(d, 350, "THE RANKING RULE", fnt(IMPACT, 150), dim(WHITE, k), 5, (0, 40, 16, int(255 * k)))
    k = ramp(i, 22, 14); w = int(620 * k); d.rectangle((960 - w, 450, 960 + w, 455), fill=dim(GREEN, k))
    k = ramp(i, 34, 14); center(d, 570, "TOP BEINGS, RANKED ON COMIC OUTCOMES ONLY", fnt(SERIF, 56), dim(GREEN, k))
    k = ramp(i, 56, 14); center(d, 690, "WAS DOOM HOLDING BORROWED POWER?", fnt(SERIFI, 62), dim(WHITE, k))
    return finish(Image.alpha_composite(bg, ov), i, n, GREEN)

# ---------- 3 VADER (red and black, ominous)
def f_vader(bg, i, n):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bars(d, 1, RED, int((1 - ramp(i, 0, 10)) * 120))
    k = ramp(i, 4, 36); tr = 1.0 + 0.0
    # slow push-in on the name
    size = int(250 + 30 * (i / n))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).text((960, 500), "DARTH VADER", font=fnt(IMPACT, size), anchor="mm", fill=RED + (int(140 * k),))
    glow = glow.filter(ImageFilter.GaussianBlur(26))
    center(d, 500, "DARTH VADER", fnt(IMPACT, size), dim((235, 235, 235), k), 6, (60, 0, 0, int(255 * k)))
    k2 = ramp(i, 30, 16); w = int(520 * k2); d.rectangle((960 - w, 680, 960 + w, 685), fill=dim(RED, k2))
    k3 = ramp(i, 44, 16); center(d, 760, "THE MASK AND THE STORY, SUGGESTED", fnt(SERIFI, 50), dim((200, 60, 60), k3))
    return finish(Image.alpha_composite(Image.alpha_composite(bg, glow), ov), i, n, RED)

# ---------- 4 MF DOOM
def f_mf(bg, i, n):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bars(d, 1, GREEN, int((1 - ramp(i, 0, 10)) * 120))
    k = ramp(i, 4, 14); dy = int((1 - k) * 60)
    center(d, 480 + dy, "MF DOOM", fnt(IMPACT, 290), dim(WHITE, k), 7, (0, 40, 16, int(255 * k)))
    k2 = ramp(i, 24, 14); w = int(430 * k2); d.rectangle((960 - w, 660, 960 + w, 665), fill=dim(GREEN, k2))
    k3 = ramp(i, 36, 14); center(d, 740, "TOOK THE NAME. CHOSE WELL.", fnt(SERIFI, 58), dim(GREEN, k3))
    return finish(Image.alpha_composite(bg, ov), i, n, GREEN)

# ---------- 5 FAN TALK (meme captions)
def f_fan(bg, i, n):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bars(d, 1, GREEN, int((1 - ramp(i, 0, 10)) * 120))
    k = ramp(i, 2, 10); center(d, 190, "FAN TALK", fnt(SERIFI, 64), dim(GREEN, k))
    # meme panel
    box = (360, 270, 1560, 830)
    d.rectangle(box, fill=(4, 12, 9, 235), outline=dim(GREEN, k), width=5)
    d.rectangle((box[0] - 12, box[1] - 12, box[2] + 12, box[3] + 12), outline=dim(STEEL, k), width=3)
    k1 = ramp(i, 10, 10); dy = int((1 - k1) * 40)
    center(d, 380 + dy, "DOOM DID", fnt(IMPACT, 170), dim(WHITE, k1), 9, (0, 0, 0, int(255 * k1)))
    k2 = ramp(i, 22, 10); dy2 = int((1 - k2) * 40)
    center(d, 560 + dy2, "NOTHING WRONG", fnt(IMPACT, 170), dim(WHITE, k2), 9, (0, 0, 0, int(255 * k2)))
    k3 = ramp(i, 40, 12); center(d, 735, "VILLAIN? KING? SAME GUY.", fnt(IMPACT, 70), dim(GREEN, k3), 4, (0, 0, 0, int(255 * k3)))
    k4 = ramp(i, 56, 12); center(d, 905, "TYPED UNDER A PICTURE OF A MASK. WITH A STRAIGHT FACE.", fnt(SERIFI, 40), dim(STEEL, k4))
    return finish(Image.alpha_composite(bg, ov), i, n, GREEN)

# ---------- 6 COMMENT SECTION
COMMENTS = [
    ("@LatveriaLarry", "Villain or king? Why not both.", "412"),
    ("@NotTonyStark", "That is Tony in the armor. Change my mind.", "287"),
    ("@GreenCloakGuy88", "Doom did nothing wrong. I said what I said.", "1.2K"),
    ("@MaskOnMonday", "Villain. A very well dressed one.", "96"),
    ("@Doombot_Dave", "Doom wears the face. Tony just borrows it.", "530"),
]
def f_comments(bg, i, n):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bars(d, 1, GREEN, int((1 - ramp(i, 0, 10)) * 120))
    k = ramp(i, 2, 10)
    d.text((300, 150), "COMMENTS", font=fnt(IMPACT, 64), fill=dim(WHITE, k), anchor="lm")
    d.text((1620, 150), "AM I A VILLAIN, OR A KING?", font=fnt(SERIFI, 40), fill=dim(GREEN, k), anchor="rm")
    d.line((300, 200, 1620, 200), fill=dim(GREEN, k), width=3)
    y0 = 235
    for j, (handle, text, likes) in enumerate(COMMENTS):
        st = 14 + j * 24
        kk = ramp(i, st, 10)
        if kk <= 0: continue
        y = y0 + j * 150 + int((1 - kk) * 40)
        d.rectangle((300, y, 1620, y + 126), fill=(6, 18, 14, int(220 * kk)), outline=dim(STEEL, kk), width=2)
        # avatar: plain initial circle
        d.ellipse((322, y + 22, 400, y + 100), fill=dim((20, 70, 50), kk), outline=dim(GREEN, kk), width=3)
        d.text((361, y + 61), handle[1].upper(), font=fnt(IMPACT, 42), fill=dim(WHITE, kk), anchor="mm")
        d.text((430, y + 36), handle, font=fnt(MONO, 32), fill=dim(GREEN, kk), anchor="lm")
        d.text((430, y + 86), text, font=fnt(SERIF, 40), fill=dim(WHITE, kk), anchor="lm")
        d.text((1590, y + 63), "\u25B2 " + likes, font=fnt(MONO, 32), fill=dim(STEEL, kk), anchor="rm")
    return finish(Image.alpha_composite(bg, ov), i, n, GREEN)

# ---------- 7 DEN PLUG
_logo = None
def f_den(bg, i, n):
    global _logo
    if _logo is None:
        L = Image.open(LOGO).convert("RGBA"); s = 620 / L.height; _logo = L.resize((int(L.width * s), 620), Image.LANCZOS)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    bars(d, 1, GREEN, int((1 - ramp(i, 0, 10)) * 120))
    k = ramp(i, 4, 18)
    lg = _logo.copy(); a = lg.split()[3].point(lambda v: int(v * k)); lg.putalpha(a)
    sc = 0.9 + 0.1 * k; lg = lg.resize((int(lg.width * sc), int(lg.height * sc)), Image.LANCZOS)
    ov.alpha_composite(lg, (960 - lg.width // 2 - 380, 540 - lg.height // 2))
    k2 = ramp(i, 22, 14); dx = int((1 - k2) * 80)
    d.text((1230 + dx, 430), "MY PERSONAL FAVORITE", font=fnt(IMPACT, 84), fill=dim(WHITE, k2), anchor="mm", stroke_width=4, stroke_fill=(0, 40, 16, int(255 * k2)))
    w = int(380 * ramp(i, 34, 14)); d.rectangle((1230 - w, 505, 1230 + w, 510), fill=GREEN + (255,))
    k3 = ramp(i, 44, 14); d.text((1230, 585), "NEWS. DEBATES. REVIEWS.", font=fnt(SERIFI, 56), fill=dim(GREEN, k3), anchor="mm")
    return finish(Image.alpha_composite(bg, ov), i, n, GREEN)

CARDS = [
    ("Card - Earth-616 Title", f_616, 4, "g"), ("Card - Ranking Rule", f_rank, 4, "g"), ("Card - Vader", f_vader, 3, "r"),
    ("Card - MF DOOM", f_mf, 3, "g"), ("Card - Fan Talk", f_fan, 3, "g"), ("Card - Comment Section", f_comments, 6, "g"),
    ("Card - Den Plug", f_den, 4, "g"),
]

def render(fn, bg, n, mp4):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-r", str(FPS), mp4], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(np.asarray(fn(bg, i, n)).tobytes())
    p.stdin.close(); assert p.wait() == 0

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--outdir", required=True); ap.add_argument("--only"); a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    gb, rb = plate(), red_plate()
    for name, fn, secs, col in CARDS:
        if a.only and a.only not in name: continue
        mp4 = os.path.join(a.outdir, name + " (MP4).mp4"); png = os.path.join(a.outdir, name + ".png")
        assert not os.path.exists(mp4), "exists, never overwrite: " + mp4
        n = secs * FPS; bg = rb if col == "r" else gb
        render(fn, bg, n, mp4)
        fn(bg, int(n * 0.85), n).save(png)   # held frame near the end (full text in)
        print("done", mp4)
