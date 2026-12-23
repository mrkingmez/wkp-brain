r"""2nd Annual Wolfie Awards winner-video kit, v2 (2026-12-22). 1920x1080, 30 fps, code-built (Pillow + ffmpeg).
Look = the approved nominee cards: owned icy stage backdrop, frost ferns, snow, the v4 three-quarter crystal trophy with its
cyan glow, Bahnschrift header type, Cambria Bold titles. Real motion on every piece: light sweeps, slow push on the trophy,
glints. Replaces the 12-08 flat front-view glass-box kit (old files kept in the kit's _old folder).

Pieces (all words typed here, never AI lettering):
  ident    3 s   award name large, owned hit sound            -> Ident 3s.mp4
  between  3 s   winner poster fills the left side with a slow push in, category and title, silent
                                                              -> Between Clips 3s.mp4
  end      5 s   WINNER, title very large (phone readable), poster and trophy, owned hit, fades out -> End Card 5s.mp4
  backup   10 s  same look as the end card, silent, plus a PNG -> Backup Winner Card.png / .mp4

Template call (per award; poster is a file path OR a title that exists in Cards and Art\Posters):
  python make_wolfie_kit_v2.py --only between,end,backup --category "Horror" --title "Movie Title" --poster "Movie Title" --outdir <dir>
  python make_wolfie_kit_v2.py --only ident --outdir <dir>
Blank kit (no category, title or poster): python make_wolfie_kit_v2.py --outdir <dir>
Never overwrites: an existing output stops the run. --name-suffix "Horror" writes e.g. "End Card 5s Horror.mp4".
"""
import argparse, math, os, random, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_wolfie_winner_kit as k

W, H, FPS = k.W, k.H, k.FPS
SANS, BOLD, CYAN, WHITE, ICE = k.SANS, k.BOLD, k.CYAN, k.WHITE, k.ICE
_GRID = None


def grid():
    global _GRID
    if _GRID is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        _GRID = xx + 0.35 * yy
    return _GRID


def band(pos, width):
    """Soft diagonal light band 0..1 across the whole frame."""
    return np.exp(-(((grid() - pos) / width) ** 2)).astype(np.float32)


def add_light(cv, alpha_map, strength, tint=(205, 243, 255)):
    """Additive-looking light: composite a tint layer whose alpha is alpha_map*strength."""
    lay = Image.new("RGBA", (W, H), tint + (0,))
    lay.putalpha(Image.fromarray(np.clip(alpha_map * strength, 0, 255).astype(np.uint8)))
    cv.alpha_composite(lay)


# ---------- trophy rig: slow push, pulsing glow, glints ----------
class Trophy:
    def __init__(self, box):
        t = Image.open(k.TROPHY_RENDER).convert("RGBA")
        self.t = t.crop(t.getchannel("A").getbbox())
        x0, y0, x1, y1 = box
        s = min((x1 - x0) / self.t.width, (y1 - y0) / self.t.height)
        self.base = (int(self.t.width * s), int(self.t.height * s))
        self.t = self.t.resize(self.base, Image.LANCZOS)
        self.cx, self.bottom = (x0 + x1) // 2, y1 - (y1 - y0 - self.base[1]) // 2
        pad = 80
        sil = Image.new("L", (self.base[0] + 2 * pad, self.base[1] + 2 * pad), 0)
        sil.paste(self.t.getchannel("A"), (pad, pad))
        self.glow = sil.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(34))
        self.pad = pad
        rng = random.Random(11)
        aw, ah = self.base
        # glint spots on the crystal body (relative 0..1), each with its own phase
        self.glints = [(rng.uniform(0.25, 0.8), rng.uniform(0.08, 0.7), rng.uniform(0, 6.28), rng.uniform(0.8, 1.6)) for _ in range(9)]

    def draw(self, cv, i, n, push=0.06, start=1.0, appear=0):
        """Composite onto cv. scale goes start -> start+push over n frames (eased); appear = frames of fade in."""
        p = k.ease(i / max(1, n - 1)) if False else i / max(1, n - 1)
        sc = start + push * (p * p * (3 - 2 * p))
        a_all = 1.0 if not appear else min(1.0, (i + 1) / appear)
        w, h = int(self.base[0] * sc), int(self.base[1] * sc)
        gw, gh = int((self.base[0] + 2 * self.pad) * sc), int((self.base[1] + 2 * self.pad) * sc)
        x = self.cx - w // 2
        y = self.bottom - h
        pulse = 0.55 + 0.12 * math.sin(i / FPS * 2.4)
        g = self.glow.resize((gw, gh), Image.BILINEAR).point(lambda v: int(v * pulse * a_all))
        gl = Image.new("RGBA", (gw, gh), CYAN + (0,))
        gl.putalpha(g)
        gx, gy = x - int(self.pad * sc), y - int(self.pad * sc)
        # floor shadow
        fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(fl).ellipse((x - 20, self.bottom - 26, x + w + 20, self.bottom + 22), fill=(0, 6, 18, int(150 * a_all)))
        cv.alpha_composite(fl.filter(ImageFilter.GaussianBlur(12)))
        self._paste(cv, gl, gx, gy)
        tt = self.t.resize((w, h), Image.LANCZOS)
        if a_all < 1:
            tt.putalpha(tt.getchannel("A").point(lambda v: int(v * a_all)))
        self._paste(cv, tt, x, y)
        # glints
        t = i / FPS
        st = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(st)
        for fx, fy, ph, sp in self.glints:
            v = max(0.0, math.sin(t * sp * 2.2 + ph)) ** 14
            if v < 0.05:
                continue
            px, py = x + fx * w, y + fy * h
            r = 10 + 30 * v
            a = int(255 * v * a_all)
            d.line((px - r, py, px + r, py), fill=(235, 250, 255, a), width=2)
            d.line((px, py - r, px, py + r), fill=(235, 250, 255, a), width=2)
            d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(255, 255, 255, a))
        cv.alpha_composite(st.filter(ImageFilter.GaussianBlur(0.8)))

    @staticmethod
    def _paste(cv, im, x, y):
        # clip to the canvas (alpha_composite wants an in-bounds source)
        sx0, sy0 = max(0, -x), max(0, -y)
        sx1, sy1 = min(im.width, W - x), min(im.height, H - y)
        if sx1 > sx0 and sy1 > sy0:
            cv.alpha_composite(im.crop((sx0, sy0, sx1, sy1)), (x + sx0, y + sy0))


# ---------- poster panel with slow push ----------
class PosterPanel:
    def __init__(self, x, y, pw, ph, poster):
        self.x, self.y, self.pw, self.ph = x, y, pw, ph
        self.src = None
        if poster:
            path = poster if os.path.exists(poster) else k.poster_path(poster)
            im = Image.open(path).convert("RGB")
            q = min(pw / im.width, ph / im.height)
            w, h = int(round(im.width * q)), int(round(im.height * q))
            fit = Image.new("RGB", (pw, ph), (8, 36, 62))
            fit.paste(im.resize((w, h), Image.LANCZOS), ((pw - w) // 2, (ph - h) // 2))
            self.src = fit
        # static frame and shadow
        self.under = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((x + 8, y + 12, x + pw + 8, y + ph + 12), fill=(0, 4, 14, 190))
        self.under.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11)))
        ImageDraw.Draw(self.under).rectangle((x - 5, y - 5, x + pw + 5, y + ph + 5), fill=(8, 36, 62, 255))
        self.over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        o = ImageDraw.Draw(self.over)
        o.rectangle((x - 5, y - 5, x + pw + 5, y + ph + 5), outline=ICE + (255,), width=3)
        o.rectangle((x - 11, y - 11, x + pw + 11, y + ph + 11), outline=CYAN + (90,), width=2)

    def draw(self, cv, i, n, push=0.0, sweep=None):
        cv.alpha_composite(self.under)
        if self.src is not None:
            p = i / max(1, n - 1)
            s = 1.0 + push * (p * p * (3 - 2 * p))
            if s > 1.0001:
                big = self.src.resize((int(self.pw * s) + 1, int(self.ph * s) + 1), Image.BICUBIC)
                ox, oy = (big.width - self.pw) // 2, (big.height - self.ph) // 2
                im = big.crop((ox, oy, ox + self.pw, oy + self.ph))
            else:
                im = self.src
            cv.paste(im.convert("RGBA"), (self.x, self.y))
        cv.alpha_composite(self.over)


# ---------- text ----------
def shadow_text(d, xy, s, f, fill, anchor="ls"):
    d.text((xy[0] + 3, xy[1] + 4), s, font=f, fill=(0, 8, 20, 210), anchor=anchor)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def check_box(d_boxes, lo=60, hi=1030):
    for b in d_boxes:
        assert b[1] >= 40 and b[3] <= 1040 and b[0] >= 80 and b[2] <= 1900, f"text out of frame: {b}"


def ident_text():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 110
    shadow_text(d, (x, 330), "2ND ANNUAL", k.fnt(SANS, 72), CYAN + (255,))
    f2, _ = k.fit("WOLFIE", SANS, 250, 900, 1)
    shadow_text(d, (x, 335 + int(f2.size * 0.86)), "WOLFIE", f2, WHITE + (255,))
    y3 = 335 + int(f2.size * 0.86) + 190
    f3, _ = k.fit("AWARDS", SANS, 170, 900, 1)
    shadow_text(d, (x, y3), "AWARDS", f3, WHITE + (255,))
    d.line((x, y3 + 46, x + 440, y3 + 46), fill=CYAN + (220,), width=5)
    for nm, f, y in (("2ND ANNUAL", k.fnt(SANS, 72), 330), ("WOLFIE", f2, 335 + int(f2.size * 0.86)), ("AWARDS", f3, y3)):
        b = d.textbbox((x, y), nm, font=f, anchor="ls")
        assert b[0] >= 90 and b[2] <= 1100 and b[1] >= 40 and b[3] <= 1040, f"ident text out of frame {nm} {b}"
    return im


def info_text(kind, category, title):
    """kind 'between': show name, category, rule, title (column x 800..1320).
       kind 'end': show name, WINNER, category, rule, title very large (column x 680..1330)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    boxes = []

    def put(x, y, s, f, fill):
        shadow_text(d, (x, y), s, f, fill)
        boxes.append(d.textbbox((x, y), s, font=f, anchor="ls"))

    if kind == "between":
        x, cw = 800, 520
        f, lines = k.fit(k.SHOW, SANS, 40, cw, 1)
        put(x, 150, lines[0], f, CYAN + (255,))
        d.line((x, 176, x + f.getlength(lines[0]), 176), fill=CYAN + (150,), width=3)
        y = 330
        if category:
            f, lines = k.fit(category.upper(), SANS, 70, cw, 3)
            for s in lines:
                put(x, y, s, f, WHITE + (255,))
                y += int(f.size * 1.08)
        y += 6
        d.polygon([(x, y), (x + 300, y), (x + 288, y + 10), (x, y + 10)], fill=CYAN + (255,))
        y += 48
        if title:
            f, lines = k.fit(title, BOLD, 84, cw, 5)
            y += int(f.size * 0.85)
            for s in lines:
                put(x, y, s, f, WHITE + (255,))
                y += int(f.size * 1.1)
    else:
        x, cw = 680, 650
        f, lines = k.fit(k.SHOW, SANS, 40, cw, 1)
        put(x, 120, lines[0], f, CYAN + (255,))
        d.line((x, 146, x + f.getlength(lines[0]), 146), fill=CYAN + (150,), width=3)
        put(x, 290, "WINNER", k.fnt(SANS, 150), WHITE + (255,))
        y = 365
        if category:
            f, lines = k.fit(category.upper(), SANS, 56, cw, 2)
            for s in lines:
                put(x, y, s, f, ICE + (255,))
                y += int(f.size * 1.1)
        y += 4
        d.polygon([(x, y), (x + 330, y), (x + 316, y + 10), (x, y + 10)], fill=CYAN + (255,))
        y += 36
        if title:
            f, lines = k.fit(title, BOLD, 132, cw, 4)
            y += int(f.size * 0.85)
            for s in lines:
                put(x, y, s, f, WHITE + (255,))
                y += int(f.size * 1.08)
    check_box(boxes)
    return im, boxes


def faded(layer, a):
    return k.faded(layer, a)


def stage():
    return k.Stage(None, k.STAGE_BG)


# ---------- pieces ----------
def ident_frames(n=90):
    st = stage()
    text = ident_text()
    clear = k.keep_clear(text)
    tr = Trophy((1290, 60, 1880, 1030))
    ta = np.array(text.getchannel("A"), np.float32) / 255
    for i in range(n):
        cv = st.base(i, frost_p=0.2 + 0.8 * k.ease(i / 45), glint_every=10 ** 6, clear=clear)
        tr.draw(cv, i, n, push=0.07, start=0.95, appear=14)
        # text: slides 40 px and fades in
        a = (i - 4) / 12
        if a > 0:
            dx = int((1 - k.ease(a)) * -50)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            lay.paste(text, (dx, 0))
            cv.alpha_composite(faded(lay, a))
        # light sweeps: a full-frame soft sweep, a brighter one through the type
        p = i / max(1, n - 1)
        pos = -600 + p * (W + 1200 + 0.35 * H)
        add_light(cv, band(pos, 160), 46)
        if 10 < i < 60:
            q = (i - 10) / 50
            add_light(cv, band(-200 + q * 1500, 90) * ta, 190)
        if i < 10:
            cv.alpha_composite(Image.new("RGBA", (W, H), (205, 243, 255, int(200 * (1 - i / 10)))))
        yield cv.convert("RGB")


def between_frames(category, title, poster, n=90):
    st = stage()
    text, _ = info_text("between", category, title)
    clear = k.keep_clear(text)
    panel = PosterPanel(110, 75, 620, 930, poster)
    tr = Trophy((1360, 110, 1850, 960))
    for i in range(n):
        cv = st.base(i, glint_every=10 ** 6, clear=clear)
        tr.draw(cv, i, n, push=0.05)
        panel.draw(cv, i, n, push=0.09)
        cv.alpha_composite(faded(text, (i + 1) / 8))
        p = i / max(1, n - 1)
        add_light(cv, band(-500 + p * (W + 1000 + 0.35 * H), 150), 40)
        out = cv.convert("RGB")
        k_ = min(1.0, (i + 1) / 6, (n - i) / 6)
        yield out if k_ >= 1 else Image.eval(out, lambda v: int(v * (0.35 + 0.65 * k_)))


def end_frames(category, title, poster, n=150, backup=False):
    st = stage()
    text, _ = info_text("end", category, title)
    clear = k.keep_clear(text)
    panel = PosterPanel(100, 220, 506, 760, poster)
    tr = Trophy((1370, 110, 1850, 960))
    ta = np.array(text.getchannel("A"), np.float32) / 255
    for i in range(n):
        cv = st.base(i, glint_every=10 ** 6, clear=clear)
        tr.draw(cv, i, n, push=0.05)
        panel.draw(cv, i, n, push=0.05)
        cv.alpha_composite(text if backup else faded(text, (i + 2) / 8))
        p = i / max(1, n - 1)
        add_light(cv, band(-500 + p * (W + 1000 + 0.35 * H), 150), 36)
        if not backup and 6 < i < 50:
            add_light(cv, band(-200 + (i - 6) / 44 * 1500, 90) * ta, 150)
        if not backup and i < 8:
            cv.alpha_composite(Image.new("RGBA", (W, H), (205, 243, 255, int(150 * (1 - i / 8)))))
        out = cv.convert("RGB")
        if not backup and i > n - 16:
            out = Image.eval(out, lambda v: int(v * max(0.0, (n - 1 - i) / 15)))
        yield out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--category", default="")
    ap.add_argument("--title", default="")
    ap.add_argument("--poster", default="", help="file path or a title found in Cards and Art\\Posters")
    ap.add_argument("--outdir", default=k.KIT)
    ap.add_argument("--only", default="ident,between,end,backup")
    ap.add_argument("--name-suffix", default="")
    a = ap.parse_args()
    k.check_text(a.category, a.title)
    sfx = (" " + a.name_suffix) if a.name_suffix else ""
    names = {"ident": [f"Ident 3s{sfx}.mp4"], "between": [f"Between Clips 3s{sfx}.mp4"], "end": [f"End Card 5s{sfx}.mp4"],
             "backup": [f"Backup Winner Card{sfx}.png", f"Backup Winner Card{sfx}.mp4"]}
    want = a.only.split(",")
    os.makedirs(a.outdir, exist_ok=True)
    for w in want:
        for nm in names[w]:
            k.must_not_exist(os.path.join(a.outdir, nm))
    poster = a.poster or (a.title if a.title and any(k._norm(os.path.splitext(f)[0]) == k._norm(a.title) for f in os.listdir(k.POSTER_DIR)) else "")
    P = lambda nm: os.path.join(a.outdir, nm)
    if "ident" in want:
        k.encode(ident_frames(90), 90, P(names["ident"][0]), sound=True)
    if "between" in want:
        k.encode(between_frames(a.category, a.title, poster, 90), 90, P(names["between"][0]))
    if "end" in want:
        k.encode(end_frames(a.category, a.title, poster, 150), 150, P(names["end"][0]), sound=True)
    if "backup" in want:
        list(end_frames(a.category, a.title, poster, 1, backup=True))[0].save(P(names["backup"][0]))
        print("wrote", P(names["backup"][0]))
        k.encode(end_frames(a.category, a.title, poster, 300, backup=True), 300, P(names["backup"][1]))


if __name__ == "__main__":
    main()
