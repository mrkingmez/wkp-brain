r"""2nd Annual Wolfie Awards winner-video kit, 2026-12-08. 1920x1080, 30 fps, code-built (Pillow).
Look: night-ice field, frost ferns growing in from the corners, the trophy art seen through a cut-ice facet window,
all words typed here (never AI lettering). Category and title are parameters, BLANK by default.
Sound: owned AWD-04 hit on ident and end card only. Every other piece carries a silent track.

  python make_wolfie_winner_kit.py                      blank kit into the default folder
  python make_wolfie_winner_kit.py --category "Horror" --title "..." --only backup --outdir <dir>
  python make_wolfie_winner_kit.py --only nominee --category "Horror" --nominees "A" "B" "C" "D" --outdir <dir>
Swap the art: replace art\trophy.png beside the kit, or pass --art <file>.
Never overwrites: an existing output stops the run.
"""
import argparse, os, random, subprocess, sys, math
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
SHOW = "2nd Annual Wolfie Awards"
DIAMONDS = False   # the blank kit Nominee Card (Winner Video Kit) keeps its slot diamonds; main() sets True for --only nominee
KIT = r"L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\Cards and Art\Winner Video Kit"
ART = os.path.join(KIT, "art", "trophy.png")
HIT = r"P:\WWD Kit\Wolfie Awards 2026\Sounds\AWD-04-winner-hit-sfx.wav"
BOLD = r"C:\Windows\Fonts\cambriab.ttf"
SANS = r"C:\Windows\Fonts\bahnschrift.ttf"
CYAN, WHITE, ICE = (90, 220, 255), (255, 255, 255), (190, 232, 250)
LEFT, TEXT_W = 110, 960


def fnt(path, size):
    return ImageFont.truetype(path, size)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def check_text(*items):
    for s in items:
        if any(c in (s or "") for c in "\u2014\u2013"):
            sys.exit(f"STOP: no em or en dashes in card text: {s!r}")


def must_not_exist(path):
    if os.path.exists(path):
        sys.exit(f"STOP: exists, never overwrite: {path}")


# ---------- layers ----------
def night_ice():
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.zeros((H, W, 3))
    t = (yy / H)[..., None]
    a[:] = np.array((5, 12, 30)) * (1 - t) + np.array((10, 34, 58)) * t
    glow = np.exp(-(((xx - 1460) / 520.0) ** 2 + ((yy - 520) / 520.0) ** 2))
    a += glow[..., None] * np.array((8, 60, 90))
    a += np.random.default_rng(3).normal(0, 2.0, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def fern_segments():
    """Frost ferns as (order 0..1, x0, y0, x1, y1, width), seeded so every piece matches."""
    rng, segs = random.Random(11), []

    def grow(x, y, ang, length, order, width, depth):
        step = 16
        for _ in range(int(length / step)):
            ang += rng.uniform(-0.09, 0.09)
            nx, ny = x + math.cos(ang) * step, y + math.sin(ang) * step
            segs.append((order, x, y, nx, ny, width))
            order += 0.028
            if depth < 2 and rng.random() < 0.42:
                for side in (-1, 1):
                    grow(nx, ny, ang + side * 1.05, length * 0.22 * rng.uniform(0.5, 1.2), order,
                         max(1, width - 1), depth + 1)
            x, y = nx, ny

    for x, y, a, ln in ((0, 0, 0.18, 520), (0, 0, 1.25, 330), (W, 0, 2.95, 380), (0, H, -0.2, 560),
                        (0, H, -1.3, 300), (W, H, 3.35, 440), (W, H, 4.45, 330)):
        grow(x, y, a, ln, 0.0, 3, 0)
    top = max(s[0] for s in segs)
    return [(s[0] / top,) + s[1:] for s in segs]


FERNS = fern_segments()


def frost(p):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for o, x0, y0, x1, y1, w in FERNS:
        if o <= p:
            d.line((x0, y0, x1, y1), fill=ICE + (34 + 22 * w,), width=w)
    return im


def facet_window(art_path):
    """Contain-fit the art (never crop) into a cut-corner ice window with a soft edge."""
    if not os.path.exists(art_path):
        sys.exit(f"STOP: art not found: {art_path}")
    art = Image.open(art_path).convert("RGB")
    k = min(700 / art.width, 960 / art.height)
    w, h = int(art.width * k), int(art.height * k)
    art = art.resize((w, h), Image.LANCZOS)
    a = np.array(art, float)
    yy, xx = np.mgrid[0:h, 0:w]
    r = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2
    shade = np.clip(1.12 - 0.42 * r, 0.3, 1.0)[..., None]
    a = a * shade * np.array((0.86, 0.98, 1.1))
    art = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    c = int(min(w, h) * 0.13)
    pts = [(c, 0), (w - c // 2, 0), (w - 1, c // 2), (w - 1, h - c), (w - c, h - 1), (c // 2, h - 1), (0, h - c // 2), (0, c)]
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    art.putalpha(mask)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ox, oy = 1475 - w // 2, 540 - h // 2
    shifted = [(x + ox, y + oy) for x, y in pts]
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).line(shifted + shifted[:1], fill=CYAN + (255,), width=16, joint="curve")
    layer.alpha_composite(glow.filter(ImageFilter.GaussianBlur(18)))
    layer.alpha_composite(art, (ox, oy))
    d = ImageDraw.Draw(layer)
    d.line(shifted + shifted[:1], fill=ICE + (255,), width=4, joint="curve")
    outer = [(x + (14 if x > 1475 else -14), y + (14 if y > 540 else -14)) for x, y in shifted]
    d.line(outer + outer[:1], fill=CYAN + (90,), width=2)
    return layer, mask, (ox, oy)


def keep_clear(*layers):
    """Mask of the area around typed words, so frost never runs through them."""
    a = Image.new("L", (W, H), 0)
    for layer in layers:
        a = ImageChops.lighter(a, layer.getchannel("A").point(lambda v: 255 if v > 40 else 0))
    return a.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(6))


STAGE_BG = r"L:\Winter Wolfs Den review show\Frost-Cast\Award Show stuff\stage 2.png"
STAGE_CLEAN = "stage-clean"   # same art, crystal pillars cropped out (centre strip only), no bokeh discs
POSTER_DIR = r"L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\Cards and Art\Posters"
# the approved NEW crystal trophy (Zac 2026-12-09), copy of Blender renders FrozenWolfie_Trophy_ThreeQuarter_Transparent.png, kept beside the kit.
# The old cyan v1 re-render stays beside it as trophy_v1_threequarter_transparent.png (OLD, not used).
TROPHY_RENDER = r"L:/Winter Wolfs Den review show/Frost-Cast/Award Show 2026/Cards and Art/Winner Video Kit/art/trophy_crystal_threequarter_transparent.png"
POSTER_ALIAS = {"percyjackson": "percyjacksonandtheolympianss3"}


def _smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def stage_bg(path, w=W, h=H, text_right=1150):
    """Owned icy-stage art as the card backdrop: cover-fit, softened, graded cool, with depth (edge vignette,
    darkening under the text column) and a few large soft out-of-focus snow discs. No people, no text."""
    clean = path == STAGE_CLEAN
    src = Image.open(STAGE_BG if clean else path).convert("RGB")
    if clean:  # pillars sit at x<430 and x>1490 in the 1920 art: keep the middle strip (beams, glow, stage floor)
        src = src.crop((440, 0, 1480, src.height))
    k = max(w / src.width, h / src.height)
    src = src.resize((int(src.width * k) + 1, int(src.height * k) + 1), Image.LANCZOS)
    ox, oy = (src.width - w) // 2, (src.height - h) // 2
    src = src.crop((ox, oy, ox + w, oy + h)).filter(ImageFilter.GaussianBlur(2.2 if clean else 0.7))
    a = np.array(src, float) * np.array((0.95, 1.05, 1.15))
    yy, xx = np.mgrid[0:h, 0:w]
    sx = text_right * w / W
    # darken under the text column, fading out toward the trophy side (legibility)
    col = 1 - 0.36 * (1 - _smooth((xx - sx * 0.55) / (sx * 0.65))) if sx else np.ones((h, w))
    # soft vignette
    r = ((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h / 2) / (h * 0.62)) ** 2
    vig = np.clip(1.08 - 0.55 * r, 0.35, 1.0)
    a *= (col * vig)[..., None]
    # lift the floor toward deep ice blue so nothing goes dead black
    a += np.array((3, 9, 20))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    rng = random.Random(21)
    disc = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(disc)
    for _ in range(0 if clean else 26):
        x, y, rad = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(9, 30) * w / W
        d.ellipse((x - rad, y - rad, x + rad, y + rad), fill=(215, 240, 255, rng.randint(22, 50)))
    im.alpha_composite(disc.filter(ImageFilter.GaussianBlur(5)))
    return im


class Stage:
    def __init__(self, art_path, bg_path=None):
        self.bg = stage_bg(bg_path) if bg_path else night_ice()
        self.no_window = art_path is None
        self.full_frost = frost(1.0)
        if art_path is None:
            self.window, self.mask, self.origin = Image.new("RGBA", (W, H), (0, 0, 0, 0)), Image.new("L", (1, 1), 0), (0, 0)
        else:
            self.window, self.mask, self.origin = facet_window(art_path)
        rng = random.Random(7)
        self.snow = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(12, 46), rng.uniform(1, 3.2), rng.uniform(0, 6.3))
                     for _ in range(150)]

    def base(self, i, frost_p=1.0, win_dx=0, win_alpha=1.0, glint_every=105, clear=None):
        cv = self.bg.copy()
        ferns = self.full_frost if frost_p >= 1 else frost(frost_p)
        if clear is not None:
            ferns = ferns.copy()
            ferns.putalpha(ImageChops.multiply(ferns.getchannel("A"), ImageChops.invert(clear)))
        cv.alpha_composite(ferns)
        win = self.window
        if win_dx or win_alpha < 1:
            moved = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            moved.paste(win, (int(win_dx), 0))
            if win_alpha < 1:
                moved.putalpha(moved.getchannel("A").point(lambda v: int(v * win_alpha)))
            win = moved
        cv.alpha_composite(win)
        phase = (i % glint_every) / 36.0
        if phase < 1 and win_alpha >= 1 and not win_dx:
            w, h = self.mask.size
            x = -200 + phase * (w + 400)
            band = Image.new("L", (w, h), 0)
            ImageDraw.Draw(band).polygon([(x, 0), (x + 70, 0), (x - 90, h), (x - 160, h)], fill=62)
            band = band.filter(ImageFilter.GaussianBlur(14))
            sheen = Image.new("RGBA", (w, h), (220, 248, 255, 0))
            sheen.putalpha(Image.fromarray(np.minimum(np.array(band), np.array(self.mask))))
            cv.alpha_composite(sheen, self.origin)
        flakes = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(flakes)
        t = i / FPS
        for x, y, v, r, ph in self.snow:
            px, py = (x + 14 * math.sin(t * 0.8 + ph)) % W, (y + v * t) % H
            d.ellipse((px - r, py - r, px + r, py + r), fill=(225, 245, 255, 120))
        cv.alpha_composite(flakes)
        return cv


# ---------- type ----------
def wrap(text, font, width):
    words, lines = text.split(), []
    for word in words:
        trial = (lines[-1] + " " + word) if lines else word
        if lines and font.getlength(trial) <= width:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines


def fit(text, path, size, width, max_lines):
    while size > 20:
        f = fnt(path, size)
        lines = wrap(text, f, width)
        if len(lines) <= max_lines and all(f.getlength(s) <= width for s in lines):
            return f, lines
        size -= 4
    sys.exit(f"STOP: text too long for the card: {text!r}")


def type_layer(category, title, kicker=None, chars=None):
    """Left column: show name, optional kicker, category, rule, title. chars limits typed letters of the title."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    boxes = []

    def put(x, y, s, f, fill, full=None):
        d.text((x + 3, y + 4), s, font=f, fill=(0, 8, 20, 210), anchor="ls")
        d.text((x, y), s, font=f, fill=fill, anchor="ls")
        boxes.append(d.textbbox((x, y), full or s, font=f, anchor="ls"))

    f, lines = fit(SHOW, SANS, 46, TEXT_W, 1)
    put(LEFT, 190, lines[0], f, CYAN + (255,))
    d.line((LEFT, 218, LEFT + f.getlength(SHOW), 218), fill=CYAN + (150,), width=3)
    y = 340
    if kicker:
        put(LEFT, y, kicker, fnt(SANS, 40), ICE + (255,))
        y += 90
    if category:
        f, lines = fit(category.upper(), SANS, 76, TEXT_W, 2)
        for s in lines:
            put(LEFT, y, s, f, WHITE + (255,))
            y += int(f.size * 1.08)
    y += 6
    d.polygon([(LEFT, y), (LEFT + 330, y), (LEFT + 316, y + 10), (LEFT, y + 10)], fill=CYAN + (255,))
    y += 40
    if title:
        f, lines = fit(title, BOLD, 128, TEXT_W, 3)
        left = len(title) if chars is None else chars
        y += int(f.size * 0.85)
        for s in lines:
            shown = s[:max(0, left)]
            left -= len(s) + 1
            if shown:
                put(LEFT, y, shown, f, WHITE + (255,), full=s)
            y += int(f.size * 1.1)
    for b in boxes:
        assert b[0] >= 96 and b[2] <= LEFT + TEXT_W + 4 and b[1] >= 54 and b[3] <= 1030, f"text out of its column: {b}"
    return im


def faded(layer, k):
    if k >= 1:
        return layer
    out = layer.copy()
    out.putalpha(out.getchannel("A").point(lambda v: int(v * max(0.0, k))))
    return out


# ---------- pieces ----------
def ident_frames(st, category, title, n):
    clear = keep_clear(type_layer(category, title))
    for i in range(n):
        slide = ease(i / 20)
        cv = st.base(i, frost_p=0.15 + 0.85 * ease(i / 45), win_dx=(1 - slide) * 260, win_alpha=slide, glint_every=900, clear=clear)
        chars = int(len(title) * min(1.0, max(0.0, (i - 18) / 28))) if title else 0
        cv.alpha_composite(faded(type_layer(category, title, chars=chars), (i - 5) / 10))
        # ice crack of light on the hit
        if i < 12:
            cv.alpha_composite(Image.new("RGBA", (W, H), (205, 243, 255, int(190 * (1 - i / 12)))))
        yield cv.convert("RGB")


def graphic_frames(st, category, title, n):
    text = type_layer(category, title)
    clear = keep_clear(text)
    for i in range(n):
        cv = st.base(i, clear=clear)
        cv.alpha_composite(text)
        k = min(1.0, (i + 1) / 8, (n - i) / 8)
        yield cv.convert("RGB") if k >= 1 else Image.eval(cv.convert("RGB"), lambda v: int(v * (0.35 + 0.65 * k)))


def end_frames(st, category, title, n):
    text = type_layer(category, title, kicker="Winner")
    clear = keep_clear(text)
    for i in range(n):
        cv = st.base(i, glint_every=900 if i < 30 else 105, clear=clear)
        cv.alpha_composite(faded(text, (i + 2) / 8))
        if i < 8:
            cv.alpha_composite(Image.new("RGBA", (W, H), (205, 243, 255, int(140 * (1 - i / 8)))))
        out = cv.convert("RGB")
        if i > n - 16:
            k = max(0.0, (n - 1 - i) / 15)
            out = Image.eval(out, lambda v: int(v * k))
        yield out


def backup_frames(st, category, title, n):
    text = type_layer(category, title, kicker="Winner")
    clear = keep_clear(text)
    for i in range(n):
        cv = st.base(i, clear=clear)
        cv.alpha_composite(text)
        yield cv.convert("RGB")



# ---------- posters and trophy (2026-12-09) ----------
def _norm(t):
    return "".join(c for c in t.lower() if c.isalnum())


def sort_nominees(noms):
    """Neutral order: alphabetical, leading The/A ignored, digits first."""
    def key(t):
        w = t.lower().split()
        if len(w) > 1 and w[0] in ("the", "a"):
            w = w[1:]
        return " ".join(w)
    return sorted(noms, key=key)


def poster_path(name):
    n = POSTER_ALIAS.get(_norm(name), _norm(name))
    for f in os.listdir(POSTER_DIR):
        if f.lower().endswith(".jpg") and _norm(os.path.splitext(f)[0]) == n:
            return os.path.join(POSTER_DIR, f)
    sys.exit(f"STOP: no poster for {name!r}")


def poster_titles_font(noms, tw, max_lines=3, top=36):
    """One font size for all four titles, largest that fits every title in max_lines inside tw."""
    size = top
    while size > 18:
        f = fnt(BOLD, size)
        wr = [wrap(n, f, tw) for n in noms]
        if all(len(x) <= max_lines and all(f.getlength(l) <= tw for l in x) for x in wr):
            return f, wr
        size -= 2
    sys.exit("STOP: poster titles too long")


def poster_row(size, x0, y0, pw, ph, gap, noms, max_lines=3, top=36, only=None):
    """Four identical slots: same box, border, shadow, contain-fit poster (no crop, no stretch), small title below."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    tw = pw + gap - 10
    f, wr = poster_titles_font(noms, tw, max_lines, top)
    for i in range(4):
        if only is not None and i != only:
            continue
        x = x0 + i * (pw + gap)
        sd.rectangle((x + 8, y0 + 12, x + pw + 8, y0 + ph + 12), fill=(0, 4, 14, 190))
    layer.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(11)))
    d = ImageDraw.Draw(layer)
    for i, n in enumerate(noms):
        if only is not None and i != only:
            continue
        x = x0 + i * (pw + gap)
        d.rectangle((x - 5, y0 - 5, x + pw + 5, y0 + ph + 5), fill=(8, 36, 62, 255))
        im = Image.open(poster_path(n)).convert("RGB")
        k = min(pw / im.width, ph / im.height)
        w, h = int(round(im.width * k)), int(round(im.height * k))
        im = im.resize((w, h), Image.LANCZOS)
        layer.paste(im, (x + (pw - w) // 2, y0 + (ph - h) // 2))
        d.rectangle((x - 5, y0 - 5, x + pw + 5, y0 + ph + 5), outline=ICE + (255,), width=3)
        d.rectangle((x - 11, y0 - 11, x + pw + 11, y0 + ph + 11), outline=CYAN + (90,), width=2)
        cx, y = x + pw // 2, y0 + ph + 34
        for line in wr[i]:
            d.text((cx + 2, y + 3), line, font=f, fill=(0, 8, 20, 210), anchor="ma")
            d.text((cx, y), line, font=f, fill=WHITE + (255,), anchor="ma")
            y += int(f.size * 1.12)
    return layer


def trophy_layer(size, box):
    """The 3D trophy render (blank plate), contain-fit into box=(x0,y0,x1,y1), cyan glow behind it."""
    t = Image.open(TROPHY_RENDER).convert("RGBA")
    t = t.crop(t.getchannel("A").getbbox())
    x0, y0, x1, y1 = box
    k = min((x1 - x0) / t.width, (y1 - y0) / t.height)
    t = t.resize((int(t.width * k), int(t.height * k)), Image.LANCZOS)
    ox, oy = x0 + (x1 - x0 - t.width) // 2, y0 + (y1 - y0 - t.height) // 2
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    sil = Image.new("L", size, 0)
    sil.paste(t.getchannel("A"), (ox, oy))
    glow = sil.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(34)).point(lambda v: int(v * 0.55))
    g = Image.new("RGBA", size, CYAN + (0,))
    g.putalpha(glow)
    layer.alpha_composite(g)
    fl = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(fl).ellipse((ox - 20, oy + t.height - 26, ox + t.width + 20, oy + t.height + 22), fill=(0, 6, 18, 150))
    layer.alpha_composite(fl.filter(ImageFilter.GaussianBlur(12)))
    layer.alpha_composite(t, (ox, oy))
    return layer


def poster_parts(category, nominees, only=None):
    """16:9 poster card as separate layers (head, deck, trophy), so a video can animate the deck slot by slot."""
    noms = sort_nominees(nominees)
    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    h = ImageDraw.Draw(head)
    f, lines = fit(SHOW, SANS, 46, TEXT_W, 1)
    h.text((LEFT, 120), lines[0], font=f, fill=CYAN + (255,), anchor="ls")
    h.text((LEFT, 188), "Nominees", font=fnt(SANS, 40), fill=ICE + (255,), anchor="ls")
    f, lines = fit(category.upper(), SANS, 72, 1400, 1)
    h.text((LEFT, 275), lines[0], font=f, fill=WHITE + (255,), anchor="ls")
    deck = poster_row((W, H), LEFT, 350, 284, 426, 28, noms, only=only)
    trophy = trophy_layer((W, H), (1355, 110, 1845, 960))
    return head, deck, trophy


def nominee_image_posters(st, category, nominees, i=0):
    head, deck, trophy = poster_parts(category, nominees)
    key = ("posters", category)
    if key not in _CLEAR:
        _CLEAR[key] = keep_clear(head, deck)
    cv = st.base(i, glint_every=10 ** 6, clear=_CLEAR[key])
    cv.alpha_composite(trophy)
    cv.alpha_composite(head)
    cv.alpha_composite(deck)
    return cv.convert("RGB")


_CLEAR = {}


def nominee_image(st, category, nominees, i=0):
    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    h = ImageDraw.Draw(head)
    f, lines = fit(SHOW, SANS, 46, TEXT_W, 1)
    h.text((LEFT, 120), lines[0], font=f, fill=CYAN + (255,), anchor="ls")
    h.text((LEFT, 188), "Nominees", font=fnt(SANS, 40), fill=ICE + (255,), anchor="ls")
    if category:
        f, lines = fit(category.upper(), SANS, 72, TEXT_W, 1)
        h.text((LEFT, 275), lines[0], font=f, fill=WHITE + (255,), anchor="ls")
    key = ("nom", category)
    if key not in _CLEAR:
        _CLEAR[key] = keep_clear(head)
    cv = st.base(i, glint_every=10 ** 6 if i == 0 else 105, clear=_CLEAR[key])
    cv.alpha_composite(head)
    for k in range(4):
        y = 330 + k * 172
        x0, x1 = LEFT, LEFT + TEXT_W
        pts = [(x0 + 34, y), (x1, y), (x1, y + 104), (x1 - 34, y + 138), (x0, y + 138), (x0, y + 34)]
        slot = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        s = ImageDraw.Draw(slot)
        s.polygon(pts, fill=(8, 36, 62, 205))
        s.line(pts + pts[:1], fill=ICE + (230,), width=3)
        if DIAMONDS:
            s.polygon([(x0 + 34, y + 36), (x0 + 58, y + 69), (x0 + 34, y + 102), (x0 + 10, y + 69)], fill=CYAN + (255,))
        if nominees[k]:
            f, lines = fit(nominees[k], BOLD, 62, TEXT_W - 90, 2)
            top = y + 69 - (len(lines) - 1) * f.size * 0.55
            for j, line in enumerate(lines):
                s.text((x0 + 40, top + j * f.size * 1.1), line, font=f, fill=WHITE + (255,), anchor="lm")
        cv.alpha_composite(slot)
    return cv.convert("RGB")


# ---------- encode ----------
def encode(frames, n, out, sound=False, gain=0.7, codec="h264"):
    """Pipe raw frames to ffmpeg. Audio is the owned hit (faded to the cut) or true silence, 48 kHz stereo."""
    secs = n / FPS
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if sound:
        if not os.path.exists(HIT):
            sys.exit(f"STOP: sound not found: {HIT}")
        cmd += ["-i", HIT, "-af", f"volume={gain},apad,atrim=0:{secs:.4f},afade=t=out:st={secs - 0.6:.4f}:d=0.6"]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-af", f"atrim=0:{secs:.4f}"]
    cmd += ["-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "12" if codec == "temp" else "18"]
    cmd += ["-c:a", "pcm_s16le"] if codec == "temp" else ["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]
    cmd += ["-ar", "48000", "-ac", "2", "-t", f"{secs:.4f}", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for im in frames:
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit(f"STOP: ffmpeg failed on {out}")
    print("wrote", out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--category", default="")
    ap.add_argument("--title", default="")
    ap.add_argument("--nominees", nargs="*", default=[])
    ap.add_argument("--art", default=ART)
    ap.add_argument("--outdir", default=KIT)
    ap.add_argument("--only", default="ident,graphic,end,backup,nominee")
    a = ap.parse_args()
    if len(a.nominees) > 4:
        sys.exit("STOP: four nominee slots only")
    noms = (a.nominees + [""] * 4)[:4]
    check_text(a.category, a.title, *noms)
    os.makedirs(a.outdir, exist_ok=True)
    want = a.only.split(",")
    names = {"ident": ["Ident 3s.mp4"], "graphic": ["Between Clips 10s.mp4"], "end": ["End Card 4s.mp4"],
             "backup": ["Backup Winner Card.png", "Backup Winner Card.mp4"],
             "nominee": ["Nominee Card.png", "Nominee Card.mp4"]}
    for w in want:
        for name in names[w]:
            must_not_exist(os.path.join(a.outdir, name))
    global DIAMONDS
    DIAMONDS = True
    st = Stage(a.art)
    path = lambda name: os.path.join(a.outdir, name)
    if "ident" in want:
        encode(ident_frames(st, a.category, a.title, 90), 90, path(names["ident"][0]), sound=True)
    if "graphic" in want:
        encode(graphic_frames(st, a.category, a.title, 300), 300, path(names["graphic"][0]))
    if "end" in want:
        encode(end_frames(st, a.category, a.title, 120), 120, path(names["end"][0]), sound=True)
    if "backup" in want:
        list(backup_frames(st, a.category, a.title, 1))[0].save(path(names["backup"][0]))
        print("wrote", path(names["backup"][0]))
        encode(backup_frames(st, a.category, a.title, 300), 300, path(names["backup"][1]))
    if "nominee" in want:
        nominee_image(st, a.category, noms).save(path(names["nominee"][0]))
        print("wrote", path(names["nominee"][0]))
        encode((nominee_image(st, a.category, noms, i + 40) for i in range(300)), 300, path(names["nominee"][1]))


if __name__ == "__main__":
    main()
