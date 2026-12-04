"""Ian 'The Wrench Turner' cover end card, options A (metal slam) and B (tag and button click).
Usage: python cover_endcard.py <A|B> <16x9|9x16> <out_dir> [still_frames_csv]
Renders ProRes 4444 alpha .mov at 24 fps. Free tools only (Python, PIL, numpy, ffmpeg). Font: Barlow Condensed (SIL OFL).
T=0 is trailer 00:00:40:01 (40.042 s). Cover is on screen until 43.625 s (frame 86), then the author card, then the banner.
"""
import sys, math, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 24
FONT_DIR = r"D:\WKP\scratch\ian-cover\fonts"
COVER = r"P:\01 Warrior King Productions\02 Video Project\Ian's Book Trailers\Client info to create this book Trailer\book cover.jpg"
AMBER = (232, 163, 61); HOT = (255, 199, 102); STEEL = (196, 199, 201); DARK = (26, 18, 8)
STRIP0 = 142  # banner starts here (45.96 s); strip waits for it so the author card stays clean
CUT = 86  # frame where the trailer cuts from the cover to the author card

opt, ratio, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
stills = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else []
V = ratio == "9x16"
W, H = (1080, 1920) if V else (1920, 1080)
NF = 144 if V else 236

_fc = {}
def font(size, weight="Bold"):
    k = (int(size), weight)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(os.path.join(FONT_DIR, f"BarlowCondensed-{weight}.ttf"), int(size))
    return _fc[k]

def tw(text, f, tr):
    return sum(f.getlength(c) for c in text) + tr * (len(text) - 1)

def text_img(text, size, fill, weight="Bold", tr=0, pad=10):
    f = font(size, weight)
    w = int(tw(text, f, tr)) + pad * 2
    h = int(size * 1.35) + pad * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = pad
    for c in text:
        d.text((x, pad), c, font=f, fill=fill + (255,))
        x += f.getlength(c) + tr
    bb = im.getbbox()
    return im.crop(bb) if bb else im

def fit_text(text, maxw, fill, weight="Bold", tr=0, maxh=None):
    lo, hi = 20, 400
    while lo < hi:
        mid = (lo + hi + 1) // 2
        im = text_img(text, mid, fill, weight, tr)
        if im.width <= maxw and (maxh is None or im.height <= maxh):
            lo = mid
        else:
            hi = mid - 1
    return text_img(text, lo, fill, weight, tr)

def grit(im, seed, amt=0.22):
    rng = np.random.default_rng(seed)
    a = np.array(im.getchannel("A"), np.float32)
    n = rng.random(a.shape).astype(np.float32)
    n = np.array(Image.fromarray((n * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    a = a * (1 - amt * np.clip((n - 0.55) * 4, 0, 1))
    out = im.copy(); out.putalpha(Image.fromarray(a.astype(np.uint8)))
    return out

def add_shadow(sprite, blur=16, off=(0, 10), op=0.7, pad=40):
    w, h = sprite.size
    big = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    a = sprite.getchannel("A").point(lambda v: int(v * op))
    sh = Image.new("RGBA", sprite.size, (0, 0, 0, 255)); sh.putalpha(a)
    big.paste(sh, (pad + off[0], pad + off[1]))
    big = big.filter(ImageFilter.GaussianBlur(blur))
    big.alpha_composite(sprite, (pad, pad))
    return big

def make_plate(w, h, lines, seed, rivets=True):
    """Brushed gunmetal plate with stamped amber text. lines = [(text, maxw, maxh)]."""
    rng = np.random.default_rng(seed)
    grad = np.linspace(66, 38, h, dtype=np.float32)[:, None] * np.ones((1, w), np.float32)
    n = Image.fromarray((rng.random((h, max(8, w // 24))) * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)
    grad += (np.array(n, np.float32) - 128) * 0.16
    rgb = np.stack([grad * 1.02, grad * 0.98, grad * 0.92], -1).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(rgb).convert("RGBA")
    d = ImageDraw.Draw(im)
    for i in range(5):  # bevel
        d.rectangle([i, i, w - 1 - i, h - 1 - i], outline=(150 - i * 18, 150 - i * 18, 148 - i * 18, 255))
    d.rectangle([5, 5, w - 6, h - 6], outline=(15, 12, 8, 255), width=2)
    d.rectangle([14, 14, w - 15, h - 15], outline=AMBER + (170,), width=2)
    if rivets:
        for (rx, ry) in [(30, 30), (w - 30, 30), (30, h - 30), (w - 30, h - 30)]:
            d.ellipse([rx - 9, ry - 9, rx + 9, ry + 9], fill=(30, 30, 30, 255))
            d.ellipse([rx - 7, ry - 7, rx + 7, ry + 7], fill=(110, 110, 108, 255))
            d.ellipse([rx - 5, ry - 6, rx + 1, ry], fill=(190, 190, 186, 255))
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], 16, fill=255)
    im.putalpha(mask)
    # stamped text
    total_h = 0; imgs = []
    for (t, mw, mh) in lines:
        ti = grit(fit_text(t, mw, AMBER, "ExtraBold", tr=3, maxh=mh), seed + len(imgs) + 5)
        imgs.append(ti); total_h += ti.height
    gap = 14
    y = (h - total_h - gap * (len(imgs) - 1)) // 2
    for ti in imgs:
        x = (w - ti.width) // 2
        sh = Image.new("RGBA", ti.size, (0, 0, 0, 255)); sh.putalpha(ti.getchannel("A").point(lambda v: int(v * 0.85)))
        im.alpha_composite(sh, (x + 3, y + 4))
        im.alpha_composite(ti, (x, y))
        y += ti.height + gap
    return add_shadow(im)

BLUE = (26, 48, 118); RED = (176, 34, 50)
def make_tx_plate(w, h, lines, seed, banner, strip, strip_text="ON AMAZON"):
    """Original generic Texas-style plate: off-white face, embossed border, blue TEXAS banner with red stripe and a lone star,
    embossed blue block characters, bottom strip text, four bolt holes, scuffs and grime. No real sticker, number or county mark.
    Returns (sprite, pad, top_hole_offsets_from_plate_center)."""
    rng = np.random.default_rng(seed)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    face = np.ones((h, w, 3), np.float32) * np.array((238, 235, 222), np.float32) * (1 - 0.06 * yy)[..., None]
    lf = np.array(Image.fromarray((rng.random((max(4, h // 18), max(4, w // 18))) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    ex = np.minimum(np.arange(w)[None, :], (w - 1 - np.arange(w))[None, :]) * np.ones((h, 1), np.float32)
    ey = np.minimum(np.arange(h)[:, None], (h - 1 - np.arange(h))[:, None]) * np.ones((1, w), np.float32)
    edge = np.minimum(ex, ey)
    grime = np.clip(1 - edge / 40, 0, 1) * 0.22 + lf * 0.14 + yy * 0.10
    face = face * (1 - grime[..., None] * np.array((0.75, 0.9, 1.15), np.float32))
    face += rng.normal(0, 3.5, (h, w, 1)).astype(np.float32)
    im = Image.fromarray(face.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, w - 4, h - 4], 16, outline=(70, 70, 68, 255), width=3)
    d.rounded_rectangle([10, 10, w - 11, h - 11], 12, outline=(255, 255, 250, 200), width=2)
    d.rounded_rectangle([12, 12, w - 13, h - 13], 11, outline=(150, 148, 140, 230), width=2)
    bx0, bx1, by0 = 54, w - 54, 16
    d.rectangle([bx0, by0, bx1, by0 + banner], fill=BLUE + (255,))
    d.rectangle([bx0, by0 + banner, bx1, by0 + banner + 5], fill=RED + (255,))
    tx = fit_text("TEXAS", int((bx1 - bx0) * 0.5), (246, 245, 240), "ExtraBold", tr=7, maxh=int(banner * 0.62))
    im.alpha_composite(tx, ((w - tx.width) // 2, by0 + (banner - tx.height) // 2))
    sr, scx, scy = banner * 0.30, bx0 + banner * 0.7, by0 + banner / 2
    star = [(scx + (sr if i % 2 == 0 else sr * 0.42) * math.sin(i * math.pi / 5), scy - (sr if i % 2 == 0 else sr * 0.42) * math.cos(i * math.pi / 5)) for i in range(10)]
    d.polygon(star, fill=(246, 245, 240, 255))
    sy0 = h - 16 - strip
    d.rectangle([bx0, sy0, bx1, sy0 + 4], fill=RED + (255,))
    st = fit_text(strip_text, int((bx1 - bx0) * 0.7), BLUE, "ExtraBold", tr=8, maxh=int(strip * 0.62))
    im.alpha_composite(grit(st, seed + 40, 0.1), ((w - st.width) // 2, sy0 + 4 + (strip - 4 - st.height) // 2))
    top = by0 + banner + 5 + 10; bot = sy0 - 10
    imgs = [grit(fit_text(t, mw, BLUE, "ExtraBold", tr=3, maxh=mh), seed + 7 + i, 0.12) for i, (t, mw, mh) in enumerate(lines)]
    gap = 10; tot = sum(i.height for i in imgs) + gap * (len(imgs) - 1)
    y = top + max(0, (bot - top - tot) // 2)
    for ti in imgs:
        x = (w - ti.width) // 2
        hi = Image.new("RGBA", ti.size, (255, 255, 255, 255)); hi.putalpha(ti.getchannel("A").point(lambda v: int(v * 0.9)))
        sh = Image.new("RGBA", ti.size, (10, 15, 40, 255)); sh.putalpha(ti.getchannel("A").point(lambda v: int(v * 0.55)))
        im.alpha_composite(sh, (x + 3, y + 3)); im.alpha_composite(hi, (x - 2, y - 2)); im.alpha_composite(ti, (x, y))
        y += ti.height + gap
    holes = [(30, by0 + banner // 2), (w - 30, by0 + banner // 2), (30, sy0 + strip // 2), (w - 30, sy0 + strip // 2)]
    d = ImageDraw.Draw(im)
    for (hx_, hy_) in holes:
        d.ellipse([hx_ - 12, hy_ - 12, hx_ + 12, hy_ + 12], fill=(165, 165, 160, 255), outline=(90, 90, 88, 255), width=2)
        d.ellipse([hx_ - 8, hy_ - 8, hx_ + 8, hy_ + 8], fill=(18, 16, 14, 255))
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i in range(26):  # scuffs and scratches
        x0 = rng.uniform(20, w - 20); y0 = rng.uniform(16, h - 16); a = rng.uniform(0, 6.283); L = rng.uniform(12, 70)
        col = (255, 255, 255, 80) if i % 2 else (45, 36, 28, 90)
        od.line([(x0, y0), (x0 + L * math.cos(a), y0 + L * math.sin(a))], fill=col, width=int(rng.integers(1, 3)))
    for i in range(10):  # chips
        x0 = rng.uniform(30, w - 30); y0 = rng.uniform(20, h - 20); r = rng.uniform(1.5, 4)
        od.ellipse([x0 - r, y0 - r, x0 + r, y0 + r], fill=(40, 34, 28, 120))
    im.alpha_composite(ov)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 18, fill=255); im.putalpha(m)
    offs = [(hx_ - w / 2, hy_ - h / 2) for (hx_, hy_) in holes[:2]]
    return add_shadow(im), 40, offs

def make_tag(w, h, lines):
    """Hang tag with hole, amber stock, dark pressed text. Returns sprite whose hole center is at (w/2+pad, pad+hole_y)."""
    pad = 40
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ch = 46
    poly = [(ch, 0), (w - ch, 0), (w, ch), (w, h), (0, h), (0, ch)]
    d.polygon(poly, fill=AMBER + (255,))
    d.polygon([(ch + 6, 8), (w - ch - 6, 8), (w - 8, ch + 4), (w - 8, h - 8), (8, h - 8), (8, ch + 4)], outline=(120, 70, 15, 255), width=3)
    d.ellipse([w / 2 - 15, 20, w / 2 + 15, 50], fill=(0, 0, 0, 0))
    hole = Image.new("L", (w, h), 255); ImageDraw.Draw(hole).ellipse([w / 2 - 15, 20, w / 2 + 15, 50], fill=0)
    a = np.minimum(np.array(im.getchannel("A")), np.array(hole)); im.putalpha(Image.fromarray(a))
    d = ImageDraw.Draw(im)
    d.ellipse([w / 2 - 15, 20, w / 2 + 15, 50], outline=(120, 70, 15, 255), width=3)
    y = 78
    for (t, mw, mh) in lines:
        ti = grit(fit_text(t, mw, DARK, "ExtraBold", tr=2, maxh=mh), 9, 0.1)
        im.alpha_composite(ti, ((w - ti.width) // 2, y)); y += ti.height + 10
    return add_shadow(im, blur=10, off=(0, 8), op=0.6, pad=pad), pad

def make_button(w, h, label, pressed=False):
    pad = 50
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    g = np.linspace(1, 0, h, dtype=np.float32)[:, None, None]
    top = np.array(HOT, np.float32); bot = np.array((214, 138, 36), np.float32)
    rgb = (top * g + bot * (1 - g)) * np.ones((1, w, 1), np.float32)
    b = Image.fromarray(rgb.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], h // 2 - 4, fill=255)
    b.putalpha(m); im.alpha_composite(b)
    ImageDraw.Draw(im).rounded_rectangle([2, 2, w - 3, h - 3], h // 2 - 6, outline=(110, 62, 12, 255), width=3)
    ti = fit_text(label, int(w * 0.80), DARK, "ExtraBold", tr=1, maxh=int(h * 0.52))
    im.alpha_composite(ti, ((w - ti.width) // 2, (h - ti.height) // 2 + 1))
    return add_shadow(im, blur=12, off=(0, 0 if pressed else 8), op=0.6, pad=pad), pad

def make_cursor(sz):
    pts = [(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)]
    k = 6
    im = Image.new("RGBA", (16 * k, 24 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    p = [(x * k, y * k) for x, y in pts]
    d.polygon(p, fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=k // 2 + 1)
    im = im.resize((int(16 * sz), int(24 * sz)), Image.LANCZOS)
    return add_shadow(im, blur=4, off=(2, 4), op=0.6, pad=12), 12

def place(canvas, s, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if alpha <= 0.003 or scale <= 0.01:
        return
    if abs(scale - 1) > 1e-3:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.05:
        s = s.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 0.999:
        a = s.getchannel("A").point(lambda v: int(v * alpha)); s = s.copy(); s.putalpha(a)
    x = int(round(cx - s.width / 2)); y = int(round(cy - s.height / 2))
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + s.width), min(H, y + s.height)
    if x1 <= x0 or y1 <= y0:
        return
    canvas.alpha_composite(s.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))

def ease_out(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def ease_inout(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)

def slam(t, t0, d, s0=1.7):
    """Falls toward camera from s0 to 1 over d s (accelerating), small squash after. Returns scale, alpha, since_impact (None before)."""
    if t < t0: return s0, 0.0, None
    u = t - t0
    if u < d:
        return 1 + (s0 - 1) * (1 - (u / d) ** 2), min(1.0, u / 0.07), None
    tau = u - d
    return 1 - 0.045 * math.exp(-tau * 11) * math.cos(tau * 32), 1.0, tau

def shake_amp(since, amp, k=9):
    if since is None: return 0, 0
    e = amp * math.exp(-since * k)
    return e * math.sin(since * 70), e * 0.7 * math.cos(since * 83)

# ---------------- sparks ----------------
SPARKS = []  # (frame, x, y, n, speed, ang_lo, ang_hi, seed)
def spawn(frame, x, y, n=70, speed=900, a0=0, a1=360, seed=0):
    rng = np.random.default_rng(seed + frame)
    ang = np.radians(rng.uniform(a0, a1, n))
    sp = rng.uniform(0.25, 1.0, n) * speed
    SPARKS.append(dict(f=frame, x=x, y=y, vx=np.cos(ang) * sp, vy=-np.sin(ang) * sp,
                       life=rng.uniform(0.25, 0.7, n), g=1500.0))

def draw_sparks(f):
    layer = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(layer); any_ = False
    for ev in SPARKS:
        if f < ev["f"]: continue
        t = (f - ev["f"]) / FPS
        for i in range(len(ev["vx"])):
            L = ev["life"][i]
            if t > L: continue
            def pos(tt): return (ev["x"] + ev["vx"][i] * tt, ev["y"] + ev["vy"][i] * tt + 0.5 * ev["g"] * tt * tt)
            x1, y1 = pos(t); x0, y0 = pos(max(0, t - 0.045))
            b = 1 - t / L
            col = (int(255 * b), int((120 + 135 * b) * b), int(40 * b + 120 * b * b * (1 if b > 0.8 else 0)))
            d.line([(x0, y0), (x1, y1)], fill=col, width=3 if b > 0.4 else 2); any_ = True
    if not any_: return None
    g = layer.filter(ImageFilter.GaussianBlur(5))
    return np.clip(np.array(layer, np.float32) + np.array(g, np.float32) * 1.6, 0, 255)

# ---------------- assets ----------------
if V:
    CW, CH = 560, 840
else:
    CW, CH = 720, 1080
cover = Image.open(COVER).convert("RGBA").resize((CW, CH), Image.LANCZOS)

def sweep_mask(f_start, f_end, f, cx, cy):
    """Diagonal light band across the cover, additive white, masked to cover rect. Returns float HxW or None."""
    if f < f_start or f > f_end: return None
    u = (f - f_start) / (f_end - f_start)
    x0, y0 = int(cx - CW / 2), int(cy - CH / 2)
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    pos = -0.4 * CW + u * (CW + CH * 0.5 + 0.8 * CW)
    dist = (xx + yy * 0.45) - pos
    band = np.exp(-(dist / (CW * 0.09)) ** 2) * 0.55
    full = np.zeros((H, W), np.float32)
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + CW), min(H, y0 + CH)
    full[ya:yb, xa:xb] = band[ya - y0:yb - y0, xa - x0:xb - x0]
    return full

# bg glow behind the cover (opaque window only)
def bg_glow(cx, cy):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - cx) / (W * 0.45)) ** 2 + ((yy - cy) / (H * 0.6)) ** 2)
    g = np.clip(1 - r, 0, 1) ** 2 * 0.22
    return g[..., None] * np.array([232, 140, 40], np.float32)

# ---------------- scene setup ----------------
if not V:
    CX, CY = W / 2, H / 2
else:
    CX, CY = W / 2, (560 if opt == "A" else 900)
GLOW = bg_glow(CX, CY)

if opt == "A":
    if not V:
        plateL, _, _ = make_tx_plate(540, 330, [("AVAILABLE", 470, 64), ("NOW", 300, 70)], 3, 54, 60)
        strip, _, _ = make_tx_plate(840, 300, [("AVAILABLE NOW", 740, 95)], 5, 54, 62)
        posL = (300, 540); stripPos = (W / 2, 925)
    else:
        plateL, _, _ = make_tx_plate(900, 440, [("AVAILABLE", 780, 100), ("NOW", 520, 104)], 3, 80, 84)
        posL = (540, 1230)
else:
    if not V:
        PW, PH = 450, 290
        plate, platepad, plateHoles = make_tx_plate(PW, PH, [("AVAILABLE", 380, 58), ("NOW", 250, 66)], 3, 44, 48)
        btn, btnpad = make_button(500, 130, "Get it on Amazon")
        btnS, btnSpad = make_button(520, 110, "Get it on Amazon")
        stripPlate, _, _ = make_tx_plate(840, 300, [("AVAILABLE NOW", 740, 95)], 5, 54, 62)
        btnC = (1620, 540); pivot = (300, -20); TL = 350
    else:
        PW, PH = 480, 290
        plate, platepad, plateHoles = make_tx_plate(PW, PH, [("AVAILABLE", 400, 60), ("NOW", 260, 68)], 3, 44, 48)
        btn, btnpad = make_button(780, 150, "Get it on Amazon")
        btnC = (540, 1440); pivot = (540, -30); TL = 140
cur, curpad = make_cursor(3.2 if not V else 3.6)

# impact frames (A)
IMP_COVER = 6; IMP_L = 22; IMP_R = 32; IMP_STRIP = 146
if opt == "A":
    if not V:
        spawn(IMP_COVER, CX - CW / 2, 900, 55, 1000, 120, 200, 1); spawn(IMP_COVER, CX + CW / 2, 900, 55, 1000, -20, 60, 2)
        spawn(IMP_L, posL[0], posL[1] + 165, 70, 900, 20, 160, 3)
        spawn(IMP_STRIP, stripPos[0] - 400, stripPos[1] + 110, 40, 700, 20, 160, 5); spawn(IMP_STRIP, stripPos[0] + 400, stripPos[1] + 110, 40, 700, 20, 160, 6)
    else:
        spawn(IMP_COVER, CX - CW / 2, 900, 55, 1000, 120, 200, 1); spawn(IMP_COVER, CX + CW / 2, 900, 55, 1000, -20, 60, 2)
        spawn(IMP_L, posL[0] - 380, posL[1] + 150, 60, 900, 100, 170, 3); spawn(IMP_L, posL[0] + 380, posL[1] + 150, 60, 900, 10, 80, 7)
else:
    CLICK_F = 66
    if not V:
        spawn(STRIP0 + 5, 320, 1040, 40, 700, 20, 160, 21); spawn(STRIP0 + 5, 920, 1040, 40, 700, 20, 160, 22)
    if not V:
        spawn(CLICK_F, btnC[0] - 90, btnC[1] - 70, 40, 520, 0, 360, 11)
    else:
        spawn(CLICK_F, btnC[0] - 120, btnC[1] - 60, 40, 520, 0, 360, 11)

rng_g = np.random.default_rng(1234)

def base_canvas(f):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if f < CUT or V:
        c = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    return c

def render(f):
    t = f / FPS
    c = base_canvas(f)
    ox = oy = 0.0
    add = np.zeros((H, W, 3), np.float32)
    opaque = (f < CUT) or V
    # glow
    arr_glow = GLOW if opaque else None
    if opt == "A":
        sc, al, since = slam(t, 0.0, IMP_COVER / FPS)
        sx, sy = shake_amp(since, 15); ox += sx; oy += sy
        # plates
        cL = slam(t, (IMP_L - 5) / FPS, 5 / FPS, 1.8)
        for cc, amp in ((cL, 11),):
            sx, sy = shake_amp(cc[2], amp); ox += sx; oy += sy
        if f >= IMP_STRIP - 5 and not V:
            cS = slam(t, (IMP_STRIP - 5) / FPS, 5 / FPS, 1.6); sx, sy = shake_amp(cS[2], 7); ox += sx; oy += sy
        # cover
        place(c, cover, CX + ox, CY + oy, sc, 0, al) if opaque else None
        if opaque:
            sm = sweep_mask(10, 24, f, CX + ox, CY + oy)
            if sm is not None: add += sm[..., None] * 255
            if 0 <= f - IMP_COVER < 3:
                fl = [0.35, 0.18, 0.08][f - IMP_COVER]
                x0, y0 = int(CX - CW / 2), int(CY - CH / 2)
                add[max(0, y0):min(H, y0 + CH), max(0, x0):min(W, x0 + CW)] += 255 * fl
        # exit of plates
        exit_u = ease_inout((f - 78) / 8) if f >= 78 else 0
        if opaque:
            if not V:
                place(c, plateL, posL[0] + ox - exit_u * 700, posL[1] + oy + (0), cL[0], -2.2 * ease_out((t - (IMP_L - 5) / FPS) / 0.2), cL[1])
            else:
                place(c, plateL, posL[0] + ox, posL[1] + oy, cL[0], -1.6 * ease_out((t - (IMP_L - 5) / FPS) / 0.2), cL[1])
        else:
            pass
        if not V and f >= IMP_STRIP - 5:
            place(c, strip, stripPos[0] + ox, stripPos[1] + oy, cS[0], 0, cS[1])
    else:
        # Option B
        u = ease_out(t / 0.5)
        place(c, cover, CX, CY, 1.07 - 0.07 * u, 0, min(1, t / 0.2)) if opaque else None
        if opaque:
            sm = sweep_mask(10, 26, f, CX, CY)
            if sm is not None: add += sm[..., None] * 255
        # hanging plate
        if f >= 4 and opaque:
            tt = (t - 4 / FPS)
            drop = 1 - ease_out(tt / 0.25)
            th = math.radians(24) * math.exp(-tt * 1.5) * math.cos(tt * 5.2)
            pvx, pvy = pivot[0], pivot[1] - drop * 420
            kx = pvx + TL * math.sin(th); ky = pvy + TL * math.cos(th)
            KD = 70
            cx_ = kx + (KD + PH / 2) * math.sin(th); cy_ = ky + (KD + PH / 2) * math.cos(th)
            d = ImageDraw.Draw(c)
            col = (170, 150, 120, 255)
            d.line([(pvx, pvy), (kx, ky)], fill=col, width=5)
            for (lx, ly) in plateHoles:
                wx = cx_ + lx * math.cos(th) + ly * math.sin(th); wy = cy_ - lx * math.sin(th) + ly * math.cos(th)
                d.line([(kx, ky), (wx, wy)], fill=col, width=4)
            place(c, plate, cx_, cy_, 1.0, math.degrees(th), 1.0)
        # button
        if f >= 30:
            ub = (t - 30 / FPS)
            sp = 1 - math.exp(-ub * 9) * math.cos(ub * 22)
            pulse = 1 + 0.035 * math.sin(max(0, ub - 0.4) * 7)
            press = 0
            if CLICK_F <= f < CLICK_F + 5: press = 0.07 * (1 if f < CLICK_F + 3 else 0.4)
            if opaque:
                place(c, btn, btnC[0], btnC[1], sp * pulse * (1 - press), 0, min(1, ub / 0.1))
                # pulse ring
                rp = ((f - 36) % 28) / 28 if f >= 36 and f < CLICK_F else None
                if rp is not None:
                    ring = Image.new("RGBA", (btn.width, btn.height), (0, 0, 0, 0))
                    ImageDraw.Draw(ring).rounded_rectangle([btnpad, btnpad, btn.width - btnpad, btn.height - btnpad], (btn.height - 2 * btnpad) // 2, outline=HOT + (255,), width=5)
                    place(c, ring, btnC[0], btnC[1], 1 + 0.14 * ease_out(rp), 0, (1 - rp) * 0.9)
                if f >= CLICK_F:
                    rp = (f - CLICK_F) / 14
                    if rp < 1:
                        ring = Image.new("RGBA", (btn.width, btn.height), (0, 0, 0, 0))
                        ImageDraw.Draw(ring).rounded_rectangle([btnpad, btnpad, btn.width - btnpad, btn.height - btnpad], (btn.height - 2 * btnpad) // 2, outline=(255, 255, 255, 255), width=6)
                        place(c, ring, btnC[0], btnC[1], 1 + 0.2 * ease_out(rp), 0, (1 - rp))
                if 72 <= f <= 84:
                    sm_ = np.zeros((H, W), np.float32)
                    u2 = (f - 72) / 12
                    bx0 = int(btnC[0] - btn.width / 2 + btnpad); bx1 = int(btnC[0] + btn.width / 2 - btnpad)
                    by0 = int(btnC[1] - 50); by1 = int(btnC[1] + 50)
                    xs = int(bx0 + (bx1 - bx0 + 120) * u2 - 120)
                    for xx in range(max(bx0, xs), min(bx1, xs + 90)):
                        sm_[by0:by1, xx] = 0.35 * (1 - abs((xx - xs - 45) / 45))
                    add += sm_[..., None] * 255
        # cursor
        if 40 <= f < 98 and opaque:
            if f < CLICK_F + 12:
                u3 = ease_inout((f - 40) / 26)
                sx0, sy0 = (btnC[0] + 380, btnC[1] + 420) if not V else (btnC[0] + 330, btnC[1] + 380)
                ex, ey = btnC[0] + 70, btnC[1] + 20
                mx = sx0 + (ex - sx0) * u3 + math.sin(u3 * math.pi) * -60
                my = sy0 + (ey - sy0) * u3
                cs = 1.0 - (0.12 if CLICK_F <= f < CLICK_F + 4 else 0)
                place(c, cur, mx + curpad / 2 + 18, my + curpad / 2 + 26, cs)
        # persistent strip (16:9)
        if not V and f >= STRIP0:
            us = f - STRIP0
            if us >= 0:
                sc2 = ease_out(us / 8)
                gx = W / 2
                cS2 = slam(us / FPS, 0.0, 5 / FPS, 1.5)
                ox2, oy2 = shake_amp(cS2[2], 7)
                place(c, stripPlate, 620 + ox2, 925 + oy2, cS2[0], 0, cS2[1])
                pulse2 = 1 + 0.035 * math.sin(us / FPS * 7)
                place(c, btnS, 1420, 1008, sc2 * pulse2, 0, sc2)
                rp = (us % 28) / 28
                ring = Image.new("RGBA", (btnS.width, btnS.height), (0, 0, 0, 0))
                ImageDraw.Draw(ring).rounded_rectangle([btnSpad, btnSpad, btnS.width - btnSpad, btnS.height - btnSpad], (btnS.height - 2 * btnSpad) // 2, outline=HOT + (255,), width=4)
                place(c, ring, 1420, 1008, 1 + 0.25 * ease_out(rp), 0, (1 - rp) * 0.8 * sc2)
    # sparks
    sp_ = draw_sparks(f)
    if sp_ is not None: add += sp_
    # composite float
    a = np.array(c, np.float32)
    alpha = a[..., 3:4] / 255
    rgb = a[..., :3]
    if arr_glow is not None:
        rgb = rgb + arr_glow * (1 - alpha)  # glow only on empty black
    addl = np.clip(add.max(-1, keepdims=True) / 255, 0, 1)
    P = rgb * alpha + (add if not opaque else add * 1.0)
    if opaque:
        newa = np.ones_like(alpha)
        P = rgb * 1.0 + add
        rgbo = np.clip(P, 0, 255)
    else:
        newa = np.clip(alpha + addl, 0, 1)
        rgbo = np.clip(P / np.maximum(newa, 1e-3), 0, 255)
    # grain on covered areas
    g = rng_g.normal(0, 7.0, (H, W, 1)).astype(np.float32)
    rgbo = np.clip(rgbo + g * newa, 0, 255)
    out = np.concatenate([rgbo, newa * 255], -1).astype(np.uint8)
    return out

os.makedirs(outdir, exist_ok=True)
name = f"Ian-Cover-EndCard-{opt}-{ratio}-v1"
if stills:
    for f in stills:
        Image.fromarray(render(f)).save(os.path.join(outdir, f"{name}-still{f:03d}.png"))
    sys.exit(0)
mov = os.path.join(outdir, name + ".mov")
cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-vendor", "apl0", mov]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for f in range(NF):
    p.stdin.write(render(f).tobytes())
p.stdin.close(); p.wait()
print("wrote", mov, NF, "frames")
