"""Photo tear, its own shot (Ian trailer, Zac 2026-12-03): ONE printed photo rips right down the middle, on screen.
No next picture, no wipe, nothing revealed behind it. The whole photo shows, the crack starts at the top center and
runs to the bottom, the two halves pull slightly apart and HANG there. Zac cuts or fades to black in Premiere.

Free tools only: Python, numpy, opencv-python-headless, scipy, Pillow, ffmpeg. No credits, no Adobe.

Usage:
  python rip_photo.py --photo "picture old.png" --aspect 16x9 --out out.mp4 [--fps 24 --total 5.0 --lead 1.2
        --crack 0.95 --seed 11 --frames-dir DIR --save-times 0.5 1.25 ... --audio mix.wav]
Aspect 16x9 = 1920x1080, 9x16 = 1080x1920. Photo is shown whole (never cropped) on a dark surface with a soft shadow.

Beat (seconds): 0 to lead = whole photo, very slow push in | lead to lead+crack = crack runs top to bottom
(tiny shake on the first crack, fiber flecks fly) | halves open to about 2.9 s (ease out) | hang with a slow sway.
"""
import argparse, subprocess, os, math, sys
import numpy as np, cv2
from PIL import Image
from scipy import ndimage

FFMPEG = r"C:\Users\kingz\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe"
PAPER = np.array([246, 243, 236], np.float32)


def smooth_noise(rng, n, period, amp):
    k = int(n / period) + 3
    v = rng.uniform(-1, 1, k)
    xs = np.arange(n) / period
    i = xs.astype(int)
    f = xs - i
    f = f * f * (3 - 2 * f)
    return amp * (v[i] * (1 - f) + v[i + 1] * f)


def ss(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def tear_path(rng, H, cx, jag):
    ys = np.arange(H, dtype=np.float32)
    p = np.full(H, cx, np.float32)
    p += smooth_noise(rng, H, 230, jag) + smooth_noise(rng, H, 75, jag * .42) + smooth_noise(rng, H, 24, jag * .18)
    for _ in range(18):  # sharp teeth
        c = rng.uniform(0, H)
        w = rng.uniform(10, 34)
        a = rng.uniform(-1, 1) * jag * .6
        p += a * np.clip(1 - np.abs(ys - c) / w, 0, 1)
    return p.astype(np.float32)


def key_photo(path):
    """White background connected to the border becomes transparent. Returns RGB float and alpha float (0..1)."""
    im = Image.open(path).convert("RGB")
    a = np.asarray(im)
    bright = a.min(axis=2) >= 250
    lab, n = ndimage.label(bright)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    alpha = (~bg).astype(np.float32)
    alpha = ndimage.binary_opening(alpha > .5, iterations=1).astype(np.float32)
    alpha = cv2.GaussianBlur(alpha, (0, 0), 0.9)
    return im, alpha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--photo", required=True)
    ap.add_argument("--aspect", choices=["16x9", "9x16"], default="16x9")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--total", type=float, default=5.0)
    ap.add_argument("--lead", type=float, default=1.2)
    ap.add_argument("--crack", type=float, default=0.95)
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--audio", default=None)
    ap.add_argument("--frames-dir", default=None)
    ap.add_argument("--save-times", type=float, nargs="*", default=[])
    a = ap.parse_args()

    W, H = (1920, 1080) if a.aspect == "16x9" else (1080, 1920)
    P = 900 if a.aspect == "16x9" else 960
    DMAX = 54 if a.aspect == "16x9" else 50
    PHI = 2.4
    rng = np.random.RandomState(a.seed)

    im, kal = key_photo(a.photo)
    ph = np.asarray(im.resize((P, P), Image.LANCZOS), np.float32)
    pa = cv2.resize(kal, (P, P), interpolation=cv2.INTER_AREA)
    x0, y0 = (W - P) // 2, (H - P) // 2
    img = np.zeros((H, W, 3), np.float32); img[:] = PAPER
    img[y0:y0 + P, x0:x0 + P] = ph
    PA = np.zeros((H, W), np.float32); PA[y0:y0 + P, x0:x0 + P] = pa
    top, bot = y0, y0 + P
    LR = 0.35 * P
    cx = W / 2
    path = tear_path(rng, H, cx, 0.02 * P)

    # --- torn halves (white fibre band, ragged edge), built once ---
    xs = np.arange(W, dtype=np.float32)[None, :]
    sides = {}
    for side in ("L", "R"):
        micro = smooth_noise(rng, H, 5, 3.0) + smooth_noise(rng, H, 2, 1.6)
        edge = (path + micro + (2.5 if side == "L" else -2.5)).astype(np.float32)[:, None]
        d = (edge - xs) if side == "L" else (xs - edge)
        wband = (10 + smooth_noise(rng, H, 14, 5) + smooth_noise(rng, H, 4, 3)).clip(2, 22)[:, None]
        fib = rng.uniform(0, 1, (H, W)).astype(np.float32)
        ragged = d + (fib - .5) * 7 + smooth_noise(rng, H, 3, 2.5)[:, None]
        alpha = np.clip(ragged + .5, 0, 1)
        t1 = np.clip((wband - d) / 3.0 + (fib - .5) * .9, 0, 1)
        t2 = np.clip((wband * 1.9 - d) / 9.0 + (fib - .5) * 1.1, 0, 1) * .55
        white = np.clip(np.maximum(t1, t2), 0, 1)
        paper = PAPER * (0.93 + 0.07 * rng.uniform(0, 1, (H, W, 1)).astype(np.float32))
        sides[side] = dict(alpha=alpha * PA, white=white[..., None], paper=paper,
                           d=np.maximum(d, 0).astype(np.float32)[..., None])

    # --- dark surface with vignette ---
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
    glow = np.clip(1 - r, 0, 1) ** 1.6
    bg = np.stack([14 + 20 * glow, 13 + 17 * glow, 12 + 14 * glow], -1).astype(np.float32)

    # --- fibre flecks ---
    prng = np.random.RandomState(a.seed + 101)
    flecks = []
    n = int(round(a.total * a.fps))
    t0 = a.lead
    ty = lambda t: top - 8 + (bot + LR - top + 8) * (lambda p: .35 * p + .65 * ss(p))(np.clip((t - t0) / a.crack, 0, 1))
    for _ in range(150):
        p = prng.uniform(0.02, 0.85)
        flecks.append(dict(ts=t0 + p * a.crack, vx=prng.choice([-1, 1]) * prng.uniform(30, 260) + prng.uniform(-40, 40),
                           vy=prng.uniform(-120, 90), r=prng.uniform(.9, 2.6), life=prng.uniform(.3, .75),
                           ox=prng.uniform(-4, 4)))

    ys = np.arange(H, dtype=np.float32)
    mapy = np.repeat(ys[:, None], W, 1)
    mapx0 = np.repeat(np.arange(W, dtype=np.float32)[None, :], H, 0)

    if a.frames_dir:
        os.makedirs(a.frames_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    cmd = [FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(a.fps), "-i", "-"]
    if a.audio:
        cmd += ["-i", a.audio]
    cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-r", str(a.fps), "-movflags", "+faststart"]
    if a.audio:
        cmd += ["-c:a", "aac", "-b:a", "256k", "-shortest"]
    cmd += [a.out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    save_idx = {int(round(t * a.fps)) for t in a.save_times}
    grain_rng = np.random.RandomState(5)

    for i in range(n):
        t = i / a.fps
        tip = float(ty(t))
        q = np.clip((t - t0) / 1.7, 0, 1)
        E = 1 - (1 - q) ** 3
        D = DMAX * E + (max(0, t - t0 - 1.7) * 2.0 if t > t0 + 1.7 else 0)
        phi = PHI * E + 0.18 * math.sin(2 * math.pi * (t - t0) / 2.8) * q
        # row factors
        s_row = ss((tip - ys) / LR) * (ys <= tip)
        k_row = ss((tip - ys) / 55.0)[:, None, None]
        layers = []
        for side in ("L", "R"):
            S = sides[side]
            sh = 1 - 0.08 * E * np.exp(-S["d"] / 120.0)
            rgb = (img * (1 - S["white"] * k_row) + S["paper"] * (S["white"] * k_row)) * sh
            al = S["alpha"] * (ys[:, None] <= tip + 1)
            rgba = np.dstack([rgb * al[..., None], al])
            dx = (-1 if side == "L" else 1) * D * s_row
            mx = (mapx0 - dx[:, None]).astype(np.float32)
            rgba = cv2.remap(rgba, mx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
            ang = (phi if side == "L" else -phi) * (E > 0)
            if abs(ang) > 1e-4:
                piv = (cx + (-D if side == "L" else D), float(bot))
                M = cv2.getRotationMatrix2D(piv, ang, 1.0)
                rgba = cv2.warpAffine(rgba, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
            layers.append(rgba)
        whole_a = PA * (ys[:, None] > tip + 1)
        whole = np.dstack([img * whole_a[..., None], whole_a])
        alpha_all = np.clip(layers[0][..., 3] + layers[1][..., 3] + whole[..., 3], 0, 1)
        # shadow
        sh_a = cv2.GaussianBlur(alpha_all, (0, 0), 20)
        M = np.float32([[1, 0, 0], [0, 1, 16]])
        sh_a = cv2.warpAffine(sh_a, M, (W, H))
        frame = bg * (1 - 0.72 * sh_a[..., None])
        for L in (whole, layers[0], layers[1]):
            frame = L[..., :3] + frame * (1 - L[..., 3:4])
        # flecks
        ov = np.zeros((H, W, 1), np.float32)
        for f in flecks:
            age = t - f["ts"]
            if 0 <= age < f["life"]:
                py = float(ty(f["ts"]))
                fx = path[int(np.clip(py, 0, H - 1))] + f["ox"] + f["vx"] * age
                fy = py + f["vy"] * age + 260 * age * age
                al = 1 - age / f["life"]
                cv2.circle(ov, (int(fx), int(fy)), max(1, int(round(f["r"]))), float(al), -1, cv2.LINE_AA)
        frame = frame * (1 - ov * .9) + PAPER * (ov * .9)
        # shake on the first crack + slow push in, whole frame
        sc = 1.0 + 0.030 * min(t / (t0 + 0.3), 1.0) if t < t0 + 0.3 else 1.030 + 0.006 * (t - t0 - 0.3) / max(a.total - t0, 1)
        shk = 0.0
        if 0 <= t - t0 < 0.18:
            shk = 4.0 * math.sin((t - t0) * 70) * (1 - (t - t0) / .18)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, sc); M[0, 2] += shk; M[1, 2] += shk * .5
        frame = cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        frame = frame + grain_rng.normal(0, 1.6, (H, W, 1)).astype(np.float32)
        out = np.clip(frame, 0, 255).astype(np.uint8)
        ff.stdin.write(out.tobytes())
        if a.frames_dir and (i in save_idx or not a.save_times):
            Image.fromarray(out).save(os.path.join(a.frames_dir, f"f{i:04d}.png"))
    ff.stdin.close(); ff.wait()
    print("done", a.out, n, "frames")


if __name__ == "__main__":
    main()
