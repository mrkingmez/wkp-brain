"""WWD logo transition for the 2026 FrostCast highlight video.

1920x1080, 30 fps, 60 frames (2.000 s), silent. Speed-streak whip in, logo slams
with impact on frame 30, three claw-light slashes, whip out the same direction.
Frames 26..34 (0-based) are fully opaque so a hard cut at frame 30 is hidden.

Run:  python make_highlight_transition.py <frames_dir>
Then encode with ffmpeg (ProRes 4444 alpha + H.264 over navy), see encode() below:
      python make_highlight_transition.py <frames_dir> --encode <out_dir>
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates

LOGO = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\WWD-logo-transparent.png"
W, H, FPS, N = 1920, 1080, 30, 60
HIT = 30
OPAQUE = range(26, 35)
BASE_NAVY = (3, 7, 26)

CYAN = np.array([62, 232, 255], np.float32) / 255
ICE = np.array([214, 250, 255], np.float32) / 255
rng = np.random.default_rng(2026)

# Travel direction: up and to the right, the way the logo's claw marks rise.
ang = np.radians(-17.0)
DX, DY = np.cos(ang), np.sin(ang)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
U = xx * DX + yy * DY                      # along travel
V = -xx * DY + yy * DX                     # across travel
U = (U - U.min()) / (U.max() - U.min())
V = V - V.min()


def smooth(e):
    e = np.clip(e, 0, 1)
    return e * e * (3 - 2 * e)


def band_noise(sigma, size=2400):
    n = gaussian_filter1d(rng.standard_normal(size).astype(np.float32), sigma, mode="wrap")
    return (n - n.min()) / (n.max() - n.min())


# Ragged leading and trailing edges made of long speed streaks.
_off = 0.75 * band_noise(48) + 0.25 * band_noise(11)
OFF = (np.interp(V, np.arange(_off.size), _off).astype(np.float32) - 0.5) * 0.36
AMP = 0.22
SOFT = 0.24

# Streak texture, sampled in (u, v) space so it lies along the travel direction.
_tex = rng.standard_normal((900, 1024)).astype(np.float32)
_tex = gaussian_filter(_tex, (1.3, 38), mode="wrap")
_tex /= np.abs(_tex).max()
TEX_Y = V * (900 / (V.max() + 1))


def streaks(scroll):
    return map_coordinates(_tex, [TEX_Y, U * 620 - scroll], order=1, mode="grid-wrap")


def glow(cx, cy, rx, ry):
    return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))


# Static part of the backdrop.
_g = smooth(yy / H)[..., None]
BACK = (1 - _g) * np.array([7, 16, 56], np.float32) / 255 + _g * np.array(BASE_NAVY, np.float32) / 255
BACK = BACK + glow(960, 500, 640, 430)[..., None] * np.array([0.02, 0.20, 0.34], np.float32)
VIG = (1 - 0.55 * np.clip(((xx - 960) / 1150) ** 2 + ((yy - 540) / 760) ** 2, 0, 1))[..., None]

# Frost flecks: position, speed multiplier, brightness.
FLECKS = [(rng.uniform(-300, 2200), rng.uniform(-100, 1180), rng.uniform(0.5, 1.6),
           rng.uniform(0.25, 1.0)) for _ in range(150)]


def travel(t):
    """Distance moved by the backdrop: fast on the way in and out, slow on the hold."""
    speed = np.interp(np.arange(0, N + 1), [0, 20, 29, 34, 40, 50, 60],
                      [70, 60, 9, 6, 22, 85, 90])
    return float(np.interp(t, np.arange(0, N + 1), np.concatenate([[0], np.cumsum(speed)[:-1]])))


def flecks(t, dist):
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    step = max(8.0, abs(travel(min(t + 1, N)) - travel(max(t - 1, 0))) / 2)
    for x, y, sp, br in FLECKS:
        px = (x + DX * dist * sp + 300) % 2500 - 300
        py = (y + DY * dist * sp + 100) % 1280 - 100
        ln = step * sp * 0.9
        d.line([(px, py), (px - DX * ln, py - DY * ln)], fill=int(255 * br), width=2 if sp < 1.2 else 3)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255


# Logo, premultiplied float.
_logo = Image.open(LOGO).convert("RGBA")
HOLD = 800 / _logo.height                  # on-screen height at rest
LOGO_PM = _logo.convert("RGBa")


def logo_state(t):
    """t in frames -> (scale, x, y, opacity)."""
    if t < 21 or t > 51:
        return None
    cx, cy = 960.0, 540.0
    if t <= HIT:                           # speed ramp: accelerate into the hit
        p = ((t - 21) / (HIT - 21)) ** 3
        s = 3.3 + (1.0 - 3.3) * p
        off = -260 * (1 - p)
        return HOLD * s, cx + DX * off, cy + DY * off, smooth((t - 21) / 4)
    if t <= 42:                            # recoil, settle, slow push
        s = np.interp(t, [30, 31, 33, 36, 42], [1.0, 0.935, 1.022, 1.0, 1.035])
        return HOLD * s, cx, cy, 1.0
    p = ((t - 42) / 9) ** 3                # whip out
    off = 2500 * p
    return HOLD * (1.035 + 0.12 * p), cx + DX * off, cy + DY * off, 1.0 - smooth((t - 48) / 3)


def logo_layer(t):
    """Motion-blurred logo as premultiplied RGBA float."""
    acc = np.zeros((H, W, 4), np.float32)
    subs = 64 if (t > 43 or t < HIT) else 16
    hit = abs(t - HIT) < 0.01              # the hit frame itself is crisp
    for i in range(subs):
        ts = t if hit else t + (i / subs - 0.5) * 0.7
        if t <= HIT:
            ts = min(ts, HIT)
        elif t < 32:
            ts = max(ts, HIT)
        st = logo_state(ts)
        if st is None:
            continue
        s, cx, cy, op = st
        inv = 1 / s
        lw, lh = _logo.size
        m = (inv, 0, lw / 2 - cx * inv, 0, inv, lh / 2 - cy * inv)
        im = LOGO_PM.transform((W, H), Image.AFFINE, m, resample=Image.BICUBIC)
        acc += np.frombuffer(im.tobytes(), np.uint8).reshape(H, W, 4).astype(np.float32) * (op / 255)
    return acc / subs


# Three claw slashes of light, tapered, rising with the travel direction.
CLAWS = [(-190, 0, 0.0), (0, 10, 0.6), (185, -20, 1.2)]   # offset across, along, delay
C_ANG = np.radians(-27.0)


def claws(t):
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    cdx, cdy = np.cos(C_ANG), np.sin(C_ANG)
    for across, along, delay in CLAWS:
        head = smooth((t - (HIT - 0.6) - delay) / 3.2)
        tail = smooth((t - (HIT + 2.5) - delay) / 7.0)
        if head <= tail:
            continue
        ox = 960 - cdy * across + cdx * along
        oy = 540 + cdx * across + cdy * along
        length, width = 2050, 34
        left, right = [], []
        for k in np.linspace(tail, head, 60):
            s = (k - 0.5) * length
            bow = 70 * np.sin(np.pi * k)
            half = width * 0.5 * np.sin(np.pi * k) ** 0.8
            px, py = ox + cdx * s - cdy * bow, oy + cdy * s + cdx * bow
            left.append((px - cdy * half, py + cdx * half))
            right.append((px + cdy * half, py - cdx * half))
        d.polygon(left + right[::-1], fill=255)
    core = np.asarray(mask.filter(ImageFilter.GaussianBlur(1.4)), np.float32) / 255
    halo = np.asarray(mask.filter(ImageFilter.GaussianBlur(18)), np.float32) / 255
    fade = 1 - smooth((t - 35) / 5)
    return (core[..., None] * ICE + np.clip(halo * 2.2, 0, 1)[..., None] * CYAN * 0.8) * fade


def coverage(t):
    """Plate alpha and the bright rim that rides its moving edges."""
    if t in OPAQUE:
        return np.ones((H, W), np.float32), np.zeros((H, W), np.float32)
    if t < OPAQUE.start:
        p = np.clip((t - 2) / (OPAQUE.start - 1 - 2), 0, 1)
        p = 0.45 * p + 0.55 * p ** 2.2
        front = -AMP - 0.02 + p * (1 + 2 * AMP + SOFT + 0.04)
        dist = front + OFF - U + streaks(t * 75) * 0.14
        a = smooth(dist / SOFT)
        rim = np.exp(-((dist - 0.10) / 0.085) ** 2) * min(1.0, max(0.0, (t - 1) / 6))
        if p >= 1:
            rim = rim * 0
        return a, rim.astype(np.float32)
    p = np.clip((t - 34) / (56 - 34), 0, 1)
    p = 0.35 * p + 0.65 * p ** 2.0
    back = -AMP - SOFT - 0.02 + p * (1 + 2 * AMP + SOFT + 0.06)
    dist = U + OFF - back + streaks(t * 75) * 0.14
    a = smooth(dist / SOFT)
    rim = np.exp(-((dist - 0.10) / 0.085) ** 2) * (1 - smooth((t - 53) / 4))
    return a, rim.astype(np.float32)


def screen(base, add):
    return 1 - (1 - base) * (1 - np.clip(add, 0, 1))


def render(t):
    dist = travel(t)
    plate = BACK.copy()
    s = streaks(dist * 0.55)
    s2 = streaks(dist * 1.15 + 377)
    energy = float(np.interp(t, [0, 24, 30, 34, 44, 59], [1.0, 0.85, 0.35, 0.3, 0.8, 1.0]))
    plate += (np.clip(s, 0, 1) ** 1.6 * 1.25 * energy)[..., None] * CYAN * 0.75
    plate += (np.clip(s2, 0, 1) ** 3.0 * 1.9 * energy)[..., None] * ICE * 0.55
    plate *= (1 + np.clip(s, -1, 0) * 0.35)[..., None]
    # light leak drifting across the frame
    plate = screen(plate, glow(-200 + t * 40, 1010 - t * 9, 520, 330)[..., None]
                   * np.array([0.05, 0.42, 0.62], np.float32) * 0.8)
    plate = screen(plate, glow(2050 - t * 24, 40 + t * 3, 430, 260)[..., None]
                   * np.array([0.10, 0.20, 0.75], np.float32) * 0.6)
    plate *= VIG
    plate = screen(plate, flecks(t, dist)[..., None] * ICE * 0.55)

    a, rim = coverage(t)
    a = a.astype(np.float32)
    rim_rgb = rim[..., None] * (CYAN * 0.9 + 0.1)
    rim_a = np.clip(rim * (0.30 + 1.1 * np.clip(streaks(dist * 1.4), 0, 1)), 0, 1)
    # premultiplied plate with a glowing edge on top
    rgb = plate * a[..., None]
    rgb = rgb * (1 - rim_a[..., None]) + np.clip(rim_rgb, 0, 1) * rim_a[..., None]
    alpha = a + rim_a * (1 - a)

    def over(src_rgb, src_a):
        nonlocal rgb, alpha
        rgb = src_rgb + rgb * (1 - src_a[..., None])
        alpha = src_a + alpha * (1 - src_a)

    def add_light(light):
        nonlocal rgb, alpha
        light = np.clip(light, 0, 1)
        la = light.max(axis=2)
        rgb = 1 - (1 - np.clip(rgb, 0, 1)) * (1 - light)
        alpha = alpha + la * (1 - alpha)
        rgb = np.minimum(rgb, alpha[..., None])

    f = float(np.interp(t, [28, 29, 30, 31, 33, 36], [0.0, 0.18, 0.62, 0.32, 0.08, 0.0]))
    if f > 0:
        add_light((glow(960, 540, 1100, 620) * f)[..., None] * ICE)

    # claw light sits behind the logo
    if HIT - 1 <= t <= 44:
        add_light(claws(t))

    lg = logo_layer(t)
    if lg[..., 3].max() > 0:
        la = lg[..., 3]
        small = Image.fromarray((np.clip(la, 0, 1) * 255).astype(np.uint8)).resize((480, 270))
        halo = small.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)
        halo = np.asarray(halo, np.float32) / 255
        punch = float(np.interp(t, [21, 29, 30, 37, 46], [0.25, 0.45, 0.95, 0.45, 0.35]))
        add_light(halo[..., None] * CYAN * punch)
        over(lg[..., :3], la)

    # light touch of flash over the logo, kept under 0.7 so the logo does not blow out
    if f > 0:
        add_light((glow(960, 540, 520, 520) * f * 0.28)[..., None] * ICE)

    # camera kick after the hit, applied only while the frame is fully opaque
    kick = {31: (-16, 10), 32: (11, -7), 33: (-6, 4), 34: (3, -2)}.get(t)
    if kick:
        big = Image.fromarray((np.clip(rgb, 0, 1) * 255 + 0.5).astype(np.uint8))
        big = big.resize((int(W * 1.03), int(H * 1.03)), Image.BICUBIC)
        x0, y0 = (big.width - W) // 2 - kick[0], (big.height - H) // 2 - kick[1]
        rgb = np.asarray(big.crop((x0, y0, x0 + W, y0 + H)), np.float32) / 255

    if t in OPAQUE:
        alpha = np.ones((H, W), np.float32)
    if t >= 58:
        rgb, alpha = rgb * 0, alpha * 0

    straight = np.where(alpha[..., None] > 1e-4, rgb / np.maximum(alpha[..., None], 1e-4), 0)
    dither = rng.uniform(-0.5, 0.5, (H, W, 1)).astype(np.float32)
    out_rgb = np.clip(straight * 255 + dither + 0.5, 0, 255).astype(np.uint8)
    out_a = np.clip(alpha * 255 + 0.5, 0, 255).astype(np.uint8)
    return Image.fromarray(np.dstack([out_rgb, out_a]), "RGBA")


def encode(frames, outdir):
    os.makedirs(outdir, exist_ok=True)
    src = os.path.join(frames, "f_%03d.png")
    mov = os.path.join(outdir, "WWD Logo Transition.mov")
    mp4 = os.path.join(outdir, "WWD Logo Transition (MP4).mp4")
    for p in (mov, mp4):
        if os.path.exists(p):
            raise SystemExit("exists, not overwriting: " + p)
    tags = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]
    subprocess.run(["ffmpeg", "-v", "error", "-framerate", str(FPS), "-i", src,
                    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuva444p10le",
                    "-c:v", "prores_ks", "-profile:v", "4444", "-vendor", "apl0",
                    "-alpha_bits", "16", *tags, "-an", mov], check=True)
    navy = "0x%02x%02x%02x" % BASE_NAVY
    fc = (f"color=c={navy}:s={W}x{H}:r={FPS}:d=2,format=rgb24[bg];"
          "[bg][0:v]overlay=format=rgb:shortest=1,"
          "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-framerate", str(FPS), "-i", src,
                    "-filter_complex", fc, "-map", "[v]", "-frames:v", str(N),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "15", *tags,
                    "-movflags", "+faststart", "-an", mp4], check=True)
    print(mov)
    print(mp4)


if __name__ == "__main__":
    frames = sys.argv[1]
    if "--encode" in sys.argv:
        encode(frames, sys.argv[sys.argv.index("--encode") + 1])
        raise SystemExit
    os.makedirs(frames, exist_ok=True)
    only = [int(a) for a in sys.argv[2:]] or range(N)
    for t in only:
        im = render(t)
        im.save(os.path.join(frames, "f_%03d.png" % t), compress_level=1)
        a = np.asarray(im.getchannel("A"))
        print(t, "alpha min", a.min(), "max", a.max(), "cover %.2f" % (a.mean() / 255), flush=True)
