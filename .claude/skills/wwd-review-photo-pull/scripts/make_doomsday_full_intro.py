"""Avengers: Doomsday review full intro: Zac's intro video + Doomsday lettering + WWD badge + owned SFX.
Run: python make_doomsday_full_intro.py [--test 3.9,5.0,...]   Never overwrites an existing output."""
import os, sys, subprocess, re
import numpy as np, cv2
from PIL import Image
import doomsday_lettering as D

W, H, FPS, DUR = 1920, 1080, 24, 10.0   # Zac 2026-12-22: picture slowed from 8 s to 10 s
NF, NS = int(FPS * DUR), int(48000 * DUR)
STRETCH = DUR / 8.0
DIR = r"L:\Winter Wolfs Den review show\Raw Footage\Advengers DoomsDays"
SRC = os.path.join(DIR, "intro video.mp4")
OUT = os.path.join(DIR, "full intro.mp4")
STILL = os.path.join(DIR, "full intro - final frame.png")
LOGO = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\WWD-logo-transparent.png"
WORK = r"D:\WKP\scratch\dd-intro"
FX = r"P:\Sounds\Sound FX"
T_TITLE, T_REVIEW, T_SPOIL, T_LOGO = 4.6, 5.95, 6.95, 5.0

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
    img = img * (1 - (scrim * float(D.ss(4.3, 5.1, t)))[..., None])
    k = float(D.ss(T_LOGO, T_LOGO + 0.6, t))
    if k > 0:
        img = img * (1 - (halo * k)[..., None])
        lay = D.warp(canvas, 1 + 0.10 * (1 - k), 0, 0, LX + logo.width / 2, LY + lh / 2) * k
        img = img * (1 - lay[..., 3:4]) + lay[..., :3]
    for r in (spoil.render(t + OFF), review.render(t, 1.0), title.render(t, 0.0)):
        if r is not None:
            img = img * (1 - np.clip(r[..., 3:4], 0, 1)) + r[..., :3]
    return (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)


# v2 sound (Zac 2026-12-22: first pass too comical): power builds, releases on the title.
TR = "Trailer_Construction_Lite_Version\\"
DR = "Adobe\\Drones\\Drone Production Element Imaging "
EX = "Adobe\\Fire and Explosions\\Explosion "
SUB = "Adobe\\Weather\\Weather Earthquake Rumble Subsonic Bass LFE 01.wav"
MUSIC = os.path.join(DIR, "Music", "The Horn's Last Breath.mp3")   # checked against, never baked in


def load(f):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(FX, f), "-ac", "2", "-ar", "48000", "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)


def clip(f, at, gain, off=0.0, ln=DUR, pitch=1.0, rev=False, onset=0.0, end=None, fi=0.005, fo=0.3, lp=None):
    """one layer on the bus. gain = peak level of the layer in dB. onset: trim to the first sample above this
    fraction of peak. end: place so the clip finishes there (reversed swells). pitch<1 = lower and slower."""
    a = load(f)
    if onset:
        m = np.abs(a).max(1)
        a = a[max(0, np.argmax(m > onset * m.max()) - 240):]
    a = a[int(off * 48000):]
    if pitch != 1.0:
        x = np.arange(0, len(a) - 1, pitch)
        a = np.stack([np.interp(x, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
    a = a[:int(ln * 48000)].copy()
    if rev:
        a = a[::-1].copy()
    if lp:
        F = np.fft.rfft(a, axis=0)
        fr = np.fft.rfftfreq(len(a), 1 / 48000)
        a = np.fft.irfft(F / (1 + (fr / lp) ** 4)[:, None], len(a), axis=0)
    if end is not None:
        at = end - len(a) / 48000
    if at < 0:
        a, at = a[int(-at * 48000):], 0.0
    i = int(at * 48000)
    a = a[:NS - i]
    n1, n2 = min(len(a), int(fi * 48000)), min(len(a), int(fo * 48000))
    if n1: a[:n1] *= np.linspace(0, 1, n1)[:, None]
    if n2: a[-n2:] *= np.linspace(1, 0, n2)[:, None]
    bus = np.zeros((NS, 2))
    bus[i:i + len(a)] = a * (10 ** (gain / 20) / max(1e-9, np.abs(a).max()))
    return bus


def env(pts):
    t = np.arange(NS) / 48000
    x, y = zip(*pts)
    return (10 ** (np.interp(t, x, y) / 20))[:, None]


def audio(dst):
    R = T_TITLE
    # BUILD: low drones and rumble swelling from nothing, cut to a breath just before the release
    build = (clip(DR + "Deep Menacing Dark Evil 04.wav", 0, -9, off=16.0, fi=0.6)
             + clip(SUB, 0, -9, off=5.0, fi=1.0)
             + clip(DR + "Deep Pulsing Power Source 01.wav", 0.8, -10, off=4.0, pitch=0.7, fi=1.5))
    build *= env([(0, -16), (1.2, -11), (3.2, -5), (R - 0.25, 0), (R - 0.1, -2), (R - 0.02, -40), (DUR, -60)])
    rise = (clip(TR + "0026_dark riser short 1.wav", 0, -5, off=5.4 - (R - 0.08), ln=R - 0.08, fi=0.8, fo=0.04)
            + clip(TR + "0026_dark riser short 2.wav", 0, -9, pitch=0.8, onset=0.02, end=R - 0.05, ln=R - 0.3, fi=1.0, fo=0.04)
            + clip(TR + "0026_slam 8.wav", 0, -6, onset=0.3, ln=3.0, rev=True, end=R - 0.06, pitch=0.85, fo=0.03)
            + clip(EX + "Demolition Large Deep Powerful Blast Dynamite 01.wav", 0, -10, onset=0.3, ln=2.0, rev=True, end=R - 0.06, fo=0.02))
    # RELEASE on the title
    release = (clip(TR + "0026_dark slam 4.wav", R, -2, onset=0.3, fo=1.0)
               + clip(TR + "0026_slam 4.wav", R, -3, onset=0.3, fo=1.2)
               + clip(EX + "Demolition Large Deep Powerful Blast Dynamite 01.wav", R, -3, onset=0.2, fo=1.0)
               + clip(TR + "0026_dark slam 4.wav", R, -5, onset=0.3, pitch=0.5, lp=300, fo=1.0))
    # REVIEW, then the heavier SPOILERS
    rv = (clip(TR + "0026_slam 4.wav", T_REVIEW, -7, onset=0.3, pitch=0.9, fo=0.8)
          + clip(EX + "Large Deep 01.wav", T_REVIEW, -9, onset=0.2, fo=0.8))
    sp = (clip(TR + "0026_dark slam 9.wav", T_SPOIL, -3, onset=0.3, fo=1.0)
          + clip(EX + "Large Deep 02.wav", T_SPOIL, -4, onset=0.2, pitch=0.8, fo=1.0)
          + clip(TR + "0026_dark slam 4.wav", T_SPOIL, -5, onset=0.3, pitch=0.6, fo=1.2))
    echo = clip(TR + "0026_dark slam 9.wav", T_SPOIL, -3, onset=0.3, pitch=0.8, lp=500, fo=1.0)
    for d, g in ((0.29, 0.32), (0.61, 0.22), (1.03, 0.15)):   # long dark tail
        n = int(d * 48000)
        sp[n:] += echo[:-n] * g
    tail = (clip(SUB, R, -12, off=20.0, fi=0.2) + clip(DR + "Deep Menacing Dark Evil 04.wav", R, -14, off=30.0, fi=0.3))
    hits = release + rv + sp
    # dark hall reverb on the hits: some source slams stop dead, this carries them out
    rng = np.random.default_rng(3)
    m = int(1.8 * 48000)
    ir = rng.standard_normal((m, 2)) * np.exp(-np.arange(m) / (0.42 * 48000))[:, None]
    L = NS + m
    fr = np.fft.rfftfreq(L, 1 / 48000)
    wet = np.fft.irfft(np.fft.rfft(hits, L, axis=0) * np.fft.rfft(ir, L, axis=0) / (1 + (fr / 2800) ** 4)[:, None], L, axis=0)[:NS]
    wet *= 0.28 * np.abs(hits).max() / np.abs(wet).max()
    mix = build + rise + hits + wet + tail
    # leave the horns their range: dip 180 to 900 Hz, cut useless sub-28 Hz
    F = np.fft.rfft(mix, axis=0)
    fr = np.fft.rfftfreq(len(mix), 1 / 48000)
    dip = 10 ** (np.interp(np.log10(fr + 1), np.log10([1, 121, 181, 901, 1501, 24001]), [0, 0, -4, -4, 0, 0]) / 20)
    hp = (fr / 28) ** 4 / (1 + (fr / 28) ** 4)
    mix = np.fft.irfft(F * (dip * hp)[:, None], len(mix), axis=0)
    mix *= env([(0, 0), (DUR - 0.8, 0), (DUR - 0.04, -20), (DUR, -40)])
    raw = os.path.join(WORK, "mix.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", raw],
                   input=(mix / np.abs(mix).max()).astype(np.float32).tobytes(), check=True)
    gain = -14 - loud(raw)[0]
    for _ in range(5):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af",
                        f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=-2.0dB:level=false:attack=5:release=120,aresample=48000",
                        "-c:a", "pcm_s16le", dst], check=True)
        i_, p_ = loud(dst)
        print("audio", round(gain, 2), i_, p_, flush=True)
        if abs(i_ + 14) < 0.3: break
        gain += -14 - i_


def loud(p):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = e[e.rindex("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+)", s)[1]), float(re.search(r"Peak:\s+(-?[\d.]+)", s)[1])


def main():
    os.makedirs(WORK, exist_ok=True)
    if "--sound-only" in sys.argv:   # keep the picture stream, replace the audio
        wav, tmp = os.path.join(WORK, "final.wav"), os.path.join(WORK, "full intro.mp4")
        audio(wav)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", OUT, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "320k", "-t", str(DUR), "-movflags", "+faststart", tmp], check=True)
        import shutil
        shutil.copy(tmp, OUT)
        return
    test = [float(x) for x in sys.argv[2].split(",")] if "--test" in sys.argv else None
    if test is None:
        assert "--replace" in sys.argv or not os.path.exists(OUT), "output exists, pass --replace only when Zac orders a redo"
        wav = os.path.join(WORK, "final.wav")
        audio(wav)
        tmp = os.path.join(WORK, "full intro.mp4")
        enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-i", wav, "-vf", "scale=out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-profile:v", "high", "-crf", "15",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-t", str(DUR), "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    slow = os.path.join(WORK, "slow.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SRC, "-vf",
                    f"setpts={STRETCH}*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=fdiff,tpad=stop_mode=clone:stop_duration=1",
                    "-frames:v", str(NF), "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", slow], check=True)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", slow, "-vf", "scale=in_color_matrix=bt709:out_range=full,format=rgb24",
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
