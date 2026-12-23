"""Doomsday intro lettering layer. 1920x1080, 24 fps, 10.0 s, RGBA.
Writes ProRes 4444 alpha .mov and a preview .mp4 over a dark green smoky background.
Font: Cinzel Bold (SIL OFL 1.1). Run: python render.py [--test t1,t2,...]
"""
import sys, math, subprocess, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1920, 1080, 30, 10.0
NF = int(FPS * DUR)
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "Cinzel-700.ttf")
OUTDIR = r"D:\WKP Reports\WWD Doomsday Intro"
GREEN = np.array([42, 174, 54], np.float32) / 255
SILVER = np.array([162, 174, 174], np.float32) / 255
WHITEG = np.array([205, 255, 215], np.float32) / 255
rng = np.random.default_rng(7)


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def blur(a, s):
    return cv2.GaussianBlur(a, (0, 0), s)


def text_mask(txt, size, track, cy):
    S = 2
    font = ImageFont.truetype(FONT, size * S)
    adv = [font.getlength(c) for c in txt]
    total = sum(adv) + track * S * (len(txt) - 1)
    img = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(img)
    x = (W * S - total) / 2
    for c, a in zip(txt, adv):
        d.text((x, cy * S), c, font=font, fill=255, anchor="lm")
        x += a + track * S
    m = np.asarray(img, np.float32) / 255
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
    return m, total / S


def fractal(h, w, seed, base=64, octs=5):
    r = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octs):
        s = max(2, base // (2 ** o))
        g = r.random((h // s + 2, w // s + 2)).astype(np.float32)
        g = cv2.resize(g, (w + 2 * s, h + 2 * s), interpolation=cv2.INTER_CUBIC)[:h, :w]
        out += g * amp
        tot += amp
        amp *= 0.55
    out /= tot
    return (out - out.min()) / (out.max() - out.min())


def over(top_p, base_p):
    """premultiplied RGBA over, arrays HxWx4"""
    return top_p + base_p * (1 - top_p[..., 3:4])


def layer(rgb, a):
    a = np.clip(a, 0, 1).astype(np.float32)
    return np.dstack([np.asarray(rgb, np.float32)[..., :3] * a[..., None] if np.ndim(rgb) == 3 else np.asarray(rgb, np.float32)[None, None, :] * a[..., None], a])


def warp(L, s, dx, dy, cx, cy):
    M = np.float32([[s, 0, cx - s * cx + dx], [0, s, cy - s * cy + dy]])
    return cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)


YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


class Line:
    def __init__(self, txt, size, track, cy, t0, kick, shake, scale0, streak, green_text=False):
        self.txt, self.cy, self.t0, self.kick, self.shake, self.scale0, self.streak = txt, cy, t0, kick, shake, scale0, streak
        self.m, self.w = text_mask(txt, size, track, cy)
        m = self.m
        ys, xs = np.where(m > 0.5)
        self.y0, self.y1 = ys.min(), ys.max()
        self.cx = W / 2
        # silver face with vertical gradient, brushed grain, bevel highlights
        t = np.clip((YY - self.y0) / max(1, self.y1 - self.y0), 0, 1)
        top = np.array([236, 243, 243], np.float32) / 255
        mid = SILVER
        bot = np.array([112, 126, 128], np.float32) / 255
        k1 = ss(0, 0.5, t)[..., None]
        k2 = ss(0.5, 1.0, t)[..., None]
        col = top * (1 - k1) + mid * k1
        col = col * (1 - k2) + bot * k2
        grain = (fractal(H, W, 3, base=6, octs=2) - 0.5) * 0.10
        col = col + grain[..., None]
        hl = np.clip(m - np.roll(m, (2, 2), (0, 1)), 0, 1)
        sh = np.clip(np.roll(m, (-2, -2), (0, 1)) - m, 0, 1) * 0
        col = col + hl[..., None] * 0.55
        col = np.clip(col, 0, 1)
        self.face = layer(col, m)
        self.col = col
        # dark outline and backing
        ol = blur(cv2.dilate(m, np.ones((5, 5), np.uint8)), 1.6)
        self.outline = layer(np.array([6, 12, 12]) / 255, ol * 0.85)
        bk = blur(cv2.dilate(m, np.ones((9, 9), np.uint8)), 30)
        self.back = np.clip(bk * 2.0, 0, 1) * 0.55
        self.gS = blur(m, 4.0)
        self.gL = blur(m, 20.0)
        self.gXL = blur(m, 55.0)

    def render(self, t, pulse_ph=0.0):
        s = t - self.t0
        if s < 0:
            return None
        a_in = float(np.clip(s / 0.05, 0, 1))
        kick = self.kick * math.exp(-s / 0.20)
        idle = 1 + 0.10 * math.sin(2 * math.pi * 0.7 * t + pulse_ph)
        gain = (1.0 + kick) * idle
        L = layer(np.zeros(3), self.back * min(1, s / 0.15))
        gl = np.clip(self.gXL * 1.6 * gain, 0, 1) * 0.75 + np.clip(self.gL * 1.5 * gain, 0, 1) * 0.9
        gs = np.clip(self.gS * 1.1 * gain, 0, 1)
        gcol = GREEN * (1 - 0.0) + WHITEG * min(0.9, kick * 0.35)
        L = over(layer(GREEN, np.clip(gl, 0, 1) * 0.8), L)
        L = over(layer(gcol, np.clip(gs, 0, 1) * 0.9), L)
        L = over(self.outline, L)
        face = self.face.copy()
        # specular sweep
        if 0.12 < s < 0.85:
            xb = self.cx - self.w / 2 - 150 + (s - 0.12) / 0.73 * (self.w + 300)
            band = np.exp(-(((XX - xb) + (YY - self.cy) * 0.45) / 45.0) ** 2) * self.m * 0.85
            face = over(layer(np.array([235, 255, 240]), band), face)
        L = over(face, L)
        if self.streak and s < 0.7:
            e = math.exp(-s / 0.22) * 0.9 * min(1, s / 0.03)
            st = np.exp(-((XX - self.cx) / (self.w * 0.75)) ** 2) * np.exp(-((YY - self.cy) / 4.0) ** 2) * e
            st2 = np.exp(-((XX - self.cx) / (self.w * 0.45)) ** 2) * np.exp(-((YY - self.cy) / 14.0) ** 2) * e * 0.5
            L = over(layer(WHITEG, np.clip(st + st2, 0, 1)), L)
        L = L * a_in
        sc = 1 + self.scale0 * math.exp(-s / 0.10)
        sh = self.shake * math.exp(-s / 0.12) * math.sin(s * 95)
        sv = self.shake * 0.6 * math.exp(-s / 0.10) * math.cos(s * 71)
        return warp(L, sc, sh, sv, self.cx, self.cy)


class Spoilers:
    T0 = 7.0

    def __init__(self, size, track, cy):
        self.cy = cy
        self.m, self.w = text_mask("SPOILERS", size, track, cy)
        self.cx = W / 2
        m = self.m
        self.mB = blur(m, 12.0)
        self.N = fractal(H, W, 11, base=48, octs=5)
        self.back = np.clip(blur(cv2.dilate(m, np.ones((15, 15), np.uint8)), 26) * 2.6, 0, 1) * 0.88
        ol = blur(cv2.dilate(m, np.ones((5, 5), np.uint8)), 1.6)
        self.outline = ol * 0.8
        reg = blur(cv2.dilate(m, np.ones((15, 15), np.uint8)), 55)
        self.region = reg / reg.max()
        self.core = blur(cv2.erode(m, np.ones((11, 11), np.uint8)), 2.5)
        self.smokeN = fractal(H * 2, W * 2, 21, base=160, octs=5)
        self.smokeN2 = fractal(H * 2, W * 2, 22, base=90, octs=5)
        # particles
        ys, xs = np.where(m > 0.6)
        n = 4200
        idx = rng.integers(0, len(xs), n)
        self.tx = xs[idx].astype(np.float32) + rng.normal(0, 0.6, n).astype(np.float32)
        self.ty = ys[idx].astype(np.float32) + rng.normal(0, 0.6, n).astype(np.float32)
        self.th0 = rng.uniform(0, 2 * np.pi, n).astype(np.float32)
        self.R0 = rng.uniform(120, 560, n).astype(np.float32)
        self.ta = (7.0 + rng.random(n) * 0.62).astype(np.float32)
        self.dur = rng.uniform(0.4, 0.7, n).astype(np.float32)
        self.br = rng.uniform(0.5, 1.0, n).astype(np.float32)
        self.long = rng.random(n) < 0.4
        # drifting embers for the living glow
        ne = 70
        self.ex = rng.uniform(self.cx - self.w / 2, self.cx + self.w / 2, ne).astype(np.float32)
        self.ey = rng.uniform(self.cy - 20, self.cy + 40, ne).astype(np.float32)
        self.ep = rng.random(ne).astype(np.float32)
        self.es = rng.uniform(0.6, 1.4, ne).astype(np.float32)
        self.ephase = rng.uniform(0, 6.28, ne).astype(np.float32)
        self.cache = None

    def points(self, t):
        pl = np.zeros((H, W), np.float32)
        pw = np.zeros((H, W), np.float32)

        def put(arr, x, y, v):
            xi = np.rint(x).astype(int)
            yi = np.rint(y).astype(int)
            ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
            np.add.at(arr, (yi[ok], xi[ok]), v[ok])

        tau = (self.ta - t) / self.dur  # 1 at departure, 0 at arrival
        fl = (tau > 0) & (tau < 1)
        for k in range(8):
            u = np.clip(tau + k * 0.018 * np.where(self.long, 2.4, 1.0), 0, 1)
            ok = fl & ((tau + k * 0.018 * np.where(self.long, 2.4, 1.0)) < 1)
            ue = u ** 1.6
            R = self.R0 * ue
            th = self.th0 + 4.2 * u
            x = self.tx + R * np.cos(th)
            y = self.ty + R * np.sin(th) * 0.55 - 40 * ue
            fade = (1 - k / 8.0) * (0.25 + 0.75 * (1 - u))
            v = np.where(ok, self.br * fade, 0).astype(np.float32)
            put(pl, x, y, v * 1.2)
            put(pw, x, y, v * np.where(self.long, 1.0, 0.4))
        age = t - self.ta
        sp = (age >= 0) & (age < 0.5)
        env = np.exp(-np.clip(age, 0, None) / 0.13)
        x = self.tx + rng.normal(0, 1.5, len(self.tx)) * 0 + 14 * np.sin(self.th0 * 3 + age * 9) * age
        y = self.ty - 80 * age * age - 25 * age
        put(pl, x, y, np.where(sp, self.br * env * 1.1, 0).astype(np.float32))
        put(pw, x, y, np.where(sp, self.br * env * 0.5, 0).astype(np.float32))
        # embers after 7.6
        if t > 7.5:
            ph = ((t - 7.5) * 0.35 * self.es + self.ep) % 1.0
            ex = self.ex + 30 * np.sin(ph * 6 + self.ephase)
            ey = self.ey - ph * 230
            v = (np.sin(ph * np.pi) ** 1.3) * (0.5 + 0.5 * np.sin(t * 17 + self.ephase) ** 2) * ss(7.5, 8.2, t)
            put(pl, ex, ey, v.astype(np.float32) * 1.4)
            put(pw, ex, ey, v.astype(np.float32) * 0.6)
        return pl, pw

    def render(self, t):
        if t < 6.2:
            return None
        p = float(np.clip((t - 7.05) / 0.65, 0, 1))
        # letter alpha: noisy dissolve plus blur resolve
        dis = np.clip((p - self.N * 0.55) / 0.45, 0, 1)
        sharp = self.m * dis
        soft = self.mB * dis * 1.6
        pm = p ** 0.8
        la = np.clip(soft * (1 - pm) + sharp * pm, 0, 1) if p < 1 else self.m
        la = np.clip(la, 0, 1)
        age = max(0.0, t - 7.0)
        # smoke
        env = ss(6.5, 7.2, t) * (1 - 0.30 * ss(7.4, 8.4, t))
        sx = int(t * 38) % W
        sy = int(t * 22) % H
        n1 = self.smokeN[sy:sy + H, sx:sx + W]
        n2 = self.smokeN2[(sy * 2) % H:(sy * 2) % H + H, (W - sx) % W:(W - sx) % W + W]
        sm = np.clip((n1 * 0.6 + n2 * 0.4 - 0.38) * 3.0, 0, 1) * np.clip(self.region * 1.4, 0, 1) * env
        L = layer(np.zeros(3), self.back * ss(6.9, 7.4, t))
        L = over(layer(np.array([14, 70, 28]) / 255, np.clip(sm * 0.62, 0, 1)), L)
        L = over(layer(GREEN * 0.9, np.clip(sm * sm * 0.55, 0, 1)), L)
        # glow around letters, living pulse
        pulse = 1.25 + 0.28 * math.sin(2 * math.pi * 0.9 * t) + 0.10 * math.sin(2 * math.pi * 2.3 * t + 1)
        kick = 1 + 3.2 * math.exp(-age / 0.28) * (1 if t >= 7.0 else 0)
        gS = blur(la, 4.0) if p < 1 else self._gs()
        gL = blur(la, 20.0) if p < 1 else self._gl()
        gXL = blur(la, 55.0) if p < 1 else self._gxl()
        gl = np.clip(gXL * 3.6 * pulse * kick, 0, 1) * 0.75 + np.clip(gL * 3.4 * pulse * kick, 0, 1) * 0.95
        L = over(layer(GREEN, np.clip(gl, 0, 1) * 0.85), L)
        gcol = GREEN + (WHITEG - GREEN) * min(1.0, 0.25 * (kick - 1))
        L = over(layer(gcol, np.clip(gS * 1.6 * pulse, 0, 1) * 0.95), L)
        # outline, then green face (#2AAE36) with bright birth tint that cools
        L = over(layer(np.array([4, 12, 8]) / 255, np.clip(blur(cv2.dilate(la, np.ones((11, 11), np.uint8)), 2.2) * 1.3, 0, 1)), L)
        birth = math.exp(-age / 0.45) if t >= 7.0 else 0.0
        edge = np.clip(la - np.roll(la, (2, 2), (0, 1)), 0, 1)
        fcol = GREEN[None, None, :] * np.ones((H, W, 1), np.float32)
        fcol = fcol + (WHITEG[None, None, :] - fcol) * (0.9 * birth)
        fcol = fcol + edge[..., None] * np.array([0.25, 0.35, 0.25], np.float32)
        hot = np.array([200, 255, 205], np.float32) / 255
        fcol = fcol + (hot[None, None, :] - fcol) * (self.core * 0.9 * (0.5 + 0.5 * pulse / 1.3))[..., None]
        fcol = np.clip(fcol, 0, 1)
        L = over(layer(fcol, la), L)
        # particles
        pl, pw = self.points(t)
        core = blur(pl, 1.1)
        halo = blur(pw, 7.0)
        a_h = np.clip(halo * 7.0, 0, 1)
        L = over(layer(GREEN, a_h * 0.9), L)
        L = over(layer(WHITEG, np.clip(core * 2.4, 0, 1)), L)
        # flare
        if 6.8 <= t < 8.2:
            att = float(ss(6.9, 7.03, t))
            f = att * (math.exp(-age / 0.20) * 1.0 + 0.0) if t >= 7.0 else att * 0.25
            f = f + 0.05 * att * (1 if t >= 7.0 else 0)
            cx, cy = self.cx, self.cy
            r2 = ((XX - cx) ** 2 + ((YY - cy) * 1.7) ** 2)
            blob = np.exp(-r2 / (2 * 200.0 ** 2)) * 0.8 + np.exp(-r2 / (2 * 55.0 ** 2)) * 0.9
            streak = np.exp(-((XX - cx) / (self.w * 0.9)) ** 2) * np.exp(-((YY - cy) / 5.0) ** 2) * 1.2
            ring = 0
            if t >= 7.0:
                rr = math.sqrt(1.0) * (age * 900)
                ring = np.exp(-((np.sqrt(((XX - cx) / 1.0) ** 2 + ((YY - cy) * 2.2) ** 2) - rr) / 60.0) ** 2) * math.exp(-age / 0.18) * 0.16
            fl = np.clip((blob + streak) * f + ring, 0, 1)
            L = over(layer(WHITEG, fl), L)
        return L

    def _gs(self):
        if self.cache is None:
            self.cache = (blur(self.m, 4.0), blur(self.m, 20.0), blur(self.m, 55.0))
        return self.cache[0]

    def _gl(self):
        self._gs()
        return self.cache[1]

    def _gxl(self):
        self._gs()
        return self.cache[2]


def build():
    title = Line("AVENGERS: DOOMSDAY", 100, 20, 372, 2.0, 3.2, 9, 0.12, True)
    review = Line("REVIEW", 91, 40, 530, 5.0, 2.2, 5, 0.08, True)
    spoil = Spoilers(108, 30, 698)
    return title, review, spoil


def bg_frame(t, nA, nB):
    base = np.array([13, 27, 23], np.float32) / 255
    sx, sy = int(t * 30) % W, int(t * 14) % H
    a = nA[sy:sy + H, sx:sx + W]
    b = nB[(sy * 2) % H:(sy * 2) % H + H, (W - sx) % W:(W - sx) % W + W]
    sm = np.clip((a * 0.6 + b * 0.4 - 0.35) * 2.2, 0, 1)
    c1 = np.array([57, 72, 47], np.float32) / 255
    c2 = np.array([29, 53, 36], np.float32) / 255
    img = base[None, None, :] + (c2 - base)[None, None, :] * sm[..., None] + (c1 - c2)[None, None, :] * (sm ** 3)[..., None] * 0.7
    vig = 1 - 0.55 * (((XX - W / 2) / (W / 2)) ** 2 + ((YY - H / 2) / (H / 2)) ** 2) / 2
    return np.clip(img * vig[..., None], 0, 1)


def compose(t, title, review, spoil):
    L = np.zeros((H, W, 4), np.float32)
    for obj, ph in ((spoil, 0), (review, 1.0), (title, 0.0)):
        r = obj.render(t, ph) if not isinstance(obj, Spoilers) else obj.render(t)
        if r is not None:
            L = over(r, L)
    fade = 1 - float(ss(9.5, 9.96, t))
    return L * fade


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    title, review, spoil = build()
    test = None
    if "--test" in sys.argv:
        test = [float(x) for x in sys.argv[sys.argv.index("--test") + 1].split(",")]
    nA = fractal(H * 2, W * 2, 31, base=200, octs=5)
    nB = fractal(H * 2, W * 2, 32, base=110, octs=5)
    if test is not None:
        tdir = os.path.join(HERE, "test")
        os.makedirs(tdir, exist_ok=True)
        for t in test:
            L = compose(t, title, review, spoil)
            bg = bg_frame(t, nA, nB)
            if '--bright' in sys.argv:
                bg = np.clip(np.array([40, 170, 60], np.float32)[None, None, :] / 255 * (0.8 + 0.5 * nA[:H, :W, None]), 0, 1)
            out = bg * (1 - L[..., 3:4]) + L[..., :3]
            cv2.imwrite(os.path.join(tdir, f"{'b' if '--bright' in sys.argv else 't'}{t:.2f}.png"), (np.clip(out, 0, 1)[..., ::-1] * 255).astype(np.uint8))
        return
    mov = os.path.join(OUTDIR, "Doomsday-Intro-Lettering.mov")
    mp4 = os.path.join(OUTDIR, "Doomsday-Intro-Lettering-Preview.mp4")
    p1 = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba64le", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-alpha_bits", "16", "-vendor", "apl0", "-an", mov], stdin=subprocess.PIPE)
    p2 = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an", mp4], stdin=subprocess.PIPE)
    for i in range(NF):
        t = i / FPS
        L = compose(t, title, review, spoil)
        a = np.clip(L[..., 3:4], 0, 1)
        straight = np.where(a > 1e-4, L[..., :3] / np.maximum(a, 1e-4), 0)
        rgba = np.concatenate([np.clip(straight, 0, 1), a], axis=2)
        p1.stdin.write((rgba * 65535 + 0.5).astype("<u2").tobytes())
        bg = bg_frame(t, nA, nB)
        out = bg * (1 - a) + L[..., :3]
        p2.stdin.write((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
        if i % 24 == 0:
            print("frame", i, flush=True)
    p1.stdin.close(); p2.stdin.close()
    p1.wait(); p2.wait()
    print("done")


if __name__ == "__main__":
    main()
