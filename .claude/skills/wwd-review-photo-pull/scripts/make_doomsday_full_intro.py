"""Avengers: Doomsday review full intro: Zac's intro video + Doomsday lettering + WWD badge + owned SFX.
Run: python make_doomsday_full_intro.py [--test 3.9,5.0,...]   Never overwrites an existing output."""
import os, sys, subprocess, re
import numpy as np, cv2
from PIL import Image
import doomsday_lettering as D

W, H, FPS, NF = 1920, 1080, 24, 192
DIR = r"L:\Winter Wolfs Den review show\Raw Footage\Advengers DoomsDays"
SRC = os.path.join(DIR, "intro video.mp4")
OUT = os.path.join(DIR, "full intro.mp4")
STILL = os.path.join(DIR, "full intro - final frame.png")
LOGO = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\WWD-logo-transparent.png"
WORK = r"D:\WKP\scratch\dd-intro"
FX = r"P:\Sounds\Sound FX"
T_TITLE, T_REVIEW, T_SPOIL, T_LOGO = 3.7, 4.75, 5.55, 4.0

title = D.Line("AVENGERS: DOOMSDAY", 94, 16, 700, T_TITLE, 3.2, 9, 0.12, True)
review = D.Line("REVIEW", 68, 40, 818, T_REVIEW, 2.2, 5, 0.08, True)
spoil = D.Spoilers(102, 30, 938)
OFF = 7.0 - T_SPOIL   # the SPOILERS build is written around 7.0 s

logo = Image.open(LOGO).convert("RGBA")
logo = logo.crop(logo.getbbox())
lh = 250
logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
lg = np.asarray(logo, np.float32) / 255
LX, LY = 70, 82
canvas = np.zeros((H, W, 4), np.float32)
canvas[LY:LY + lh, LX:LX + lg.shape[1], :3] = lg[..., :3] * lg[..., 3:4]
canvas[LY:LY + lh, LX:LX + lg.shape[1], 3] = lg[..., 3]
halo = np.clip(D.blur(canvas[..., 3], 26) * 1.8, 0, 1) * 0.62

# soft dark pool behind the words so they read over the pale green smoke
scrim = np.exp(-(((D.XX - W / 2) / 800.0) ** 4) - (((D.YY - 820) / 190.0) ** 4)) * 0.50
scrim *= (D.YY < 1038)


def compose(frame, t):
    img = frame.astype(np.float32) / 255
    img = img * (1 - (scrim * float(D.ss(3.45, 4.1, t)))[..., None])
    k = float(D.ss(T_LOGO, T_LOGO + 0.6, t))
    if k > 0:
        img = img * (1 - (halo * k)[..., None])
        lay = D.warp(canvas, 1 + 0.10 * (1 - k), 0, 0, LX + logo.width / 2, LY + lh / 2) * k
        img = img * (1 - lay[..., 3:4]) + lay[..., :3]
    for r in (spoil.render(t + OFF), review.render(t, 1.0), title.render(t, 0.0)):
        if r is not None:
            img = img * (1 - np.clip(r[..., 3:4], 0, 1)) + r[..., :3]
    return (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)


# (file, start s, src offset s, length s, gain dB, fade in, fade out)
A = "Adobe\\"
CUES = [
    ("low-long-background-rumble_fJ0TNBVO.mp3", 0.00, 2.0, 8.00, -11, 0.6, 0.5),
    ("electric-sizzle_zyuNWG4u.mp3",            0.50, 0.0, 2.40, -9, 0.3, 0.3),
    ("magic-turning-spells-casting_MJtx4SEu.mp3", 0.70, 0.0, 2.40, -8, 0.3, 0.4),
    ("explosion-5.mp3",                         2.70, 0.0, 3.00, -3, 0.0, 1.2),
    ("fireball-whoosh_GknWsSNu.mp3",            2.45, 0.0, 2.20, -6, 0.1, 0.5),
    ("jg-032316-sfx-horror-style-impact-2.mp3", T_TITLE, 0.0, 3.00, -3, 0.0, 1.0),
    ("magic-bouncing-bolt_fya05B4_.mp3",        T_TITLE - 0.25, 0.0, 1.40, -10, 0.05, 0.4),
    ("audioblocks-frost-low-whoosh_BWSg1QdQKvL.mp3", 4.25, 0.0, 1.20, -10, 0.2, 0.4),
    ("hit-thud-dark_GkAfpDV_.mp3",              T_REVIEW, 0.0, 1.80, -5, 0.0, 0.7),
    ("magic-turning-spells-casting_MJtx4SEu.mp3", T_SPOIL - 0.55, 0.3, 1.60, -7, 0.3, 0.4),
    ("hit-metal-gong-bell-deep_M17-SnNu.mp3",   T_SPOIL + 0.05, 0.0, 2.40, -6, 0.0, 0.9),
    ("hit-thud-dark_GkAfpDV_.mp3",              T_SPOIL + 0.05, 0.0, 2.40, -4, 0.0, 0.8),
]


def lead(path):
    """seconds of near-silence at the head of a file, so hits land on their mark"""
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    idx = np.where(np.abs(a) > 0.06 * np.abs(a).max())[0]
    return max(0, idx[0] / 48000 - 0.01)


def audio(dst):
    cmd, parts = ["ffmpeg", "-y", "-v", "error"], []
    for i, (f, st, off, ln, g, fi, fo) in enumerate(CUES):
        p = os.path.join(FX, f)
        o = off + (lead(p) if off == 0 else 0)
        ln = min(ln, 8.0 - st)
        cmd += ["-i", p]
        c = f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim={o:.3f}:{o+ln:.3f},asetpts=PTS-STARTPTS,volume={g}dB"
        if fi: c += f",afade=t=in:d={fi}"
        c += f",afade=t=out:st={ln-fo:.3f}:d={fo},adelay={int(st*1000)}:all=1[a{i}]"
        parts.append(c)
    mix = "".join(f"[a{i}]" for i in range(len(CUES))) + f"amix=inputs={len(CUES)}:normalize=0,apad,atrim=0:8[m]"
    raw = os.path.join(WORK, "mix.wav")
    subprocess.run(cmd + ["-filter_complex", ";".join(parts + [mix]), "-map", "[m]", "-c:a", "pcm_f32le", raw], check=True)
    # gain to -14 LUFS with a limiter holding the peak under -1 dBTP
    gain = -14 - loud(raw)[0]
    for _ in range(4):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af",
                        f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=-2.0dB:level=false:attack=3:release=80,aresample=48000",
                        "-c:a", "pcm_s16le", dst], check=True)
        i_, p_ = loud(dst)
        print("audio", i_, p_, flush=True)
        if abs(i_ + 14) < 0.3: break
        gain += -14 - i_


def loud(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = e[e.rindex("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+)", s)[1]), float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])


def main():
    os.makedirs(WORK, exist_ok=True)
    test = [float(x) for x in sys.argv[2].split(",")] if "--test" in sys.argv else None
    if test is None:
        assert not os.path.exists(OUT) and not os.path.exists(STILL), "output exists, not overwriting"
        wav = os.path.join(WORK, "final.wav")
        audio(wav)
        tmp = os.path.join(WORK, "full intro.mp4")
        enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-i", wav, "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-profile:v", "high", "-crf", "15",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-t", "8", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-vf", "scale=in_color_matrix=bt709:out_range=full,format=rgb24",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        t = n / FPS
        if test is None:
            out = compose(np.frombuffer(b, np.uint8).reshape(H, W, 3), t)
            enc.stdin.write(out.tobytes())
            if n == NF - 1: Image.fromarray(out).save(os.path.join(WORK, "final frame.png"))
        else:
            for x in test:
                if n == min(NF - 1, round(x * FPS)):
                    Image.fromarray(compose(np.frombuffer(b, np.uint8).reshape(H, W, 3), t)).save(os.path.join(WORK, f"t{x:.2f}.png"))
        n += 1
    print("frames", n)
    if test is None:
        enc.stdin.close(); assert enc.wait() == 0
        import shutil
        shutil.copy(tmp, OUT)
        shutil.copy(os.path.join(WORK, "final frame.png"), STILL)


main()
