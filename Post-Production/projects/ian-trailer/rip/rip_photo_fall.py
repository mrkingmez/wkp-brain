"""Photo tear with one half falling out of frame (Ian trailer W1a, Zac 2026-12-03). Built from rip_photo.py (same look).

Beat: whole photo (printed, white border, dark surface), slow push in | crack top to bottom | halves pull apart |
ONE half drops (gravity, slight tilt, small shadow) and leaves the frame off the bottom | the other half hangs | hold.
Free tools only: Python, numpy, opencv-python-headless, scipy, Pillow, ffmpeg. No credits.

Usage:
  python rip_photo_fall.py --photo W1a-together.png --aspect 16x9 --falls R --out out.mp4 [--seed 11 --frames-dir DIR
      --save-times 0.5 1.25 ... --audio mix.wav]
--falls R = right half (woman's side) falls, L = left half falls. Photo is shown whole, never cropped.
The tear path follows control points in PHOTO pixels (source 1584x672) so it can steer around the two faces:
  top x=835 (right of the man's face), slides to x=745 between y=212 and y=258, runs down at 745. Teeth are small.
"""
import argparse, subprocess, os, math
import numpy as np, cv2
from PIL import Image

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--photo", required=True)
    ap.add_argument("--aspect", choices=["16x9", "9x16"], default="16x9")
    ap.add_argument("--falls", choices=["R", "L"], default="R")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--total", type=float, default=5.0)
    ap.add_argument("--lead", type=float, default=1.2)
    ap.add_argument("--crack", type=float, default=0.95)
    ap.add_argument("--fall-start", type=float, default=2.85)
    ap.add_argument("--fall-time", type=float, default=1.0)
    ap.add_argument("--top-x", type=float, default=835.0)
    ap.add_argument("--low-x", type=float, default=745.0)
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--audio", default=None)
    ap.add_argument("--frames-dir", default=None)
    ap.add_argument("--save-times", type=float, nargs="*", default=[])
    ap.add_argument("--dump-mask", default=None, help="write per-frame falling-half alpha sum to this txt")
    a = ap.parse_args()

    W, H = (1920, 1080) if a.aspect == "16x9" else (1080, 1920)
    PW = 1480 if a.aspect == "16x9" else 900          # photo width inside the white print border
    DMAX = 52 if a.aspect == "16x9" else 34
    PHI = 2.2 if a.aspect == "16x9" else 2.0
    rng = np.random.RandomState(a.seed)

    src = Image.open(a.photo).convert("RGB")
    sw, sh_ = src.size
    s = PW / sw
    PH = int(round(sh_ * s))
    B = int(round(PW * 0.017))                         # print border
    OW, OH = PW + 2 * B, PH + 2 * B
    pr = np.asarray(src.resize((PW, PH), Image.LANCZOS), np.float32)
    x0, y0 = (W - OW) // 2, (H - OH) // 2
    img = np.zeros((H, W, 3), np.float32); img[:] = BG = np.array([14, 13, 12], np.float32)
    img[y0:y0 + OH, x0:x0 + OW] = PAPER
    img[y0 + B:y0 + B + PH, x0 + B:x0 + B + PW] = pr
    PA = np.zeros((H, W), np.float32); PA[y0:y0 + OH, x0:x0 + OW] = 1.0
    PA = cv2.GaussianBlur(PA, (0, 0), 0.8)
    top, bot = y0, y0 + OH
    LR = 0.35 * OH

    # --- tear path in frame pixels, steered in photo pixels around the faces ---
    ys = np.arange(H, dtype=np.float32)
    yph = (ys - (y0 + B)) / s                         # photo y
    xph = a.top_x + (a.low_x - a.top_x) * ss((yph - 212) / 46.0)
    path = (x0 + B + xph * s).astype(np.float32)
    path += smooth_noise(rng, H, 160, 4.0 * s) + smooth_noise(rng, H, 55, 2.0 * s) + smooth_noise(rng, H, 20, 0.9 * s)
    for _ in range(14):                                # small teeth, kept away from the face edges
        c = rng.uniform(top + 20, bot - 20)
        w = rng.uniform(8, 26)
        path += rng.uniform(-1, 1) * 6.5 * s * np.clip(1 - np.abs(ys - c) / w, 0, 1)
    path = path.astype(np.float32)
    cx = float(path[int(top):int(bot)].mean())

    # --- torn halves ---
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
        al = alpha * PA
        ysum = al.sum(); xsum = (al * xs).sum(); ycs = (al * ys[:, None]).sum()
        sides[side] = dict(alpha=al, white=white[..., None], paper=paper,
                           d=np.maximum(d, 0).astype(np.float32)[..., None],
                           cen=(float(xsum / ysum), float(ycs / ysum)))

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

    mapy = np.repeat(ys[:, None], W, 1)
    mapx0 = np.repeat(np.arange(W, dtype=np.float32)[None, :], H, 0)
    fall_side = a.falls
    # gravity: distance to clear the bottom with tilt margin in fall-time seconds
    need = H - top + 0.16 * H
    G = 2.0 * need / (a.fall_time ** 2)
    sgn = 1 if fall_side == "R" else -1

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
    mask_log = []

    for i in range(n):
        t = i / a.fps
        tip = float(ty(t))
        q = np.clip((t - t0) / 1.7, 0, 1)
        E = 1 - (1 - q) ** 3
        D = DMAX * E + (max(0, t - t0 - 1.7) * 2.0 if t > t0 + 1.7 else 0)
        phi = PHI * E + 0.16 * math.sin(2 * math.pi * (t - t0) / 2.8) * q
        s_row = ss((tip - ys) / LR) * (ys <= tip)
        k_row = ss((tip - ys) / 55.0)[:, None, None]
        layers, shadows = {}, {}
        tau = max(0.0, t - a.fall_start)
        prog = min(tau / a.fall_time, 1.0)
        for side in ("L", "R"):
            S = sides[side]
            shd = 1 - 0.08 * E * np.exp(-S["d"] / 120.0)
            rgb = (img * (1 - S["white"] * k_row) + S["paper"] * (S["white"] * k_row)) * shd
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
            drop = 0.0
            if side == fall_side and tau > 0:
                drop = 0.5 * G * tau * tau
                tilt = 15.0 * ss(tau / 0.9) + 1.5 * math.sin(tau * 9) * min(tau / .3, 1)
                tilt = -tilt if side == "R" else tilt        # R tips clockwise, L counter-clockwise
                c = (S["cen"][0] + (-D if side == "L" else D), S["cen"][1])
                M = cv2.getRotationMatrix2D(c, tilt, 1.0)
                M[0, 2] += sgn * 26.0 * tau * s / 0.9 * 0.9
                M[1, 2] += drop
                rgba = cv2.warpAffine(rgba, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
                mask_log.append((i, float(rgba[..., 3].sum())))
            layers[side] = rgba
            # small contact shadow: soft and further away as the piece drops
            fall = drop > 0
            blur = 20 + (30 * prog if fall else 0)
            off = 16 + (70 * prog if fall else 0)
            st = 0.72 * (1 - 0.55 * prog if fall else 1)
            sa = cv2.GaussianBlur(rgba[..., 3], (0, 0), blur)
            sa = cv2.warpAffine(sa, np.float32([[1, 0, 0], [0, 1, off]]), (W, H))
            shadows[side] = sa * st
        whole_a = PA * (ys[:, None] > tip + 1)
        whole = np.dstack([img * whole_a[..., None], whole_a])
        sh_a = np.clip(shadows["L"] + shadows["R"] + cv2.GaussianBlur(whole[..., 3], (0, 0), 20) * 0.72 *
                       0 + 0.0, 0, 1)
        sh_w = cv2.warpAffine(cv2.GaussianBlur(whole[..., 3], (0, 0), 20), np.float32([[1, 0, 0], [0, 1, 16]]), (W, H)) * 0.72
        sh_a = np.clip(sh_a + sh_w, 0, 0.9)
        frame = bg * (1 - sh_a[..., None])
        order = ["R", "L"] if fall_side == "L" else ["L", "R"]       # falling half drawn on top
        for L in (whole, layers[order[0]], layers[order[1]]):
            frame = L[..., :3] + frame * (1 - L[..., 3:4])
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
    if a.dump_mask:
        with open(a.dump_mask, "w") as fh:
            for i, v in mask_log:
                fh.write(f"{i}\t{i / a.fps:.3f}\t{v:.1f}\n")
    gone = [i for i, v in mask_log if v < 1.0]
    print("done", a.out, n, "frames; falling half fully gone from frame", gone[0] if gone else "NEVER",
          f"(t={gone[0] / a.fps:.2f}s)" if gone else "")


if __name__ == "__main__":
    main()
