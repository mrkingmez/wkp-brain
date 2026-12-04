"""Builds the hit-sound mixes for the cover end cards from owned Adobe SFX. Usage: python mix_sound.py <out_dir>
Delay for each hit = impact time minus the file's own onset (first sample over 10 percent of its peak)."""
import sys, subprocess, numpy as np, os
OUT = sys.argv[1]
ROOT = r"P:\Sounds\Sound FX\Adobe"
S = {
 "bang16": ROOT + r"\Impacts\Impact Metal Bang 16.wav",
 "bang17": ROOT + r"\Impacts\Impact Metal Bang 17.wav",
 "hammer": ROOT + r"\Impacts\Impact Hammer Hit Sheet Metal Single 01.wav",
 "sweep": ROOT + r"\Production Elements\Production Element Title Transition Feedback Sweep 01.wav",
 "latch": ROOT + r"\Industry\Industry Belt Tool Belt Latch Snapping Quick 02.wav",
 "click": ROOT + r"\Foley\Foley Wood Click 01.wav",
}
def onset(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", "48000", "-"], capture_output=True).stdout
    a = np.abs(np.frombuffer(raw, np.float32)); pk = a.max()
    return int(np.argmax(a > 0.1 * pk)) / 48000.0, len(a) / 48000.0
ons = {k: onset(v) for k, v in S.items()}
print({k: (round(o, 3), round(d, 2)) for k, (o, d) in ons.items()})
FPS = 24
# (key, impact_seconds, gain_db, trim_seconds)
PLANS = {
 "A-16x9": (9.833, [("bang16", 6 / FPS, 0, 1.2), ("sweep", 0.42, -14, 1.0), ("hammer", 22 / FPS, -2, 1.0), ("hammer", 146 / FPS, -6, 0.8)]),
 "A-9x16": (6.0, [("bang16", 6 / FPS, 0, 1.2), ("sweep", 0.42, -14, 1.0), ("hammer", 22 / FPS, -2, 1.0)]),
 "B-16x9": (9.833, [("sweep", 0.42, -12, 1.0), ("bang17", 0.42, -16, 0.6), ("latch", 30 / FPS, -8, 0.2), ("click", 66 / FPS, -4, 0.2), ("latch", 66 / FPS, -8, 0.2), ("hammer", 147 / FPS, -8, 0.7)]),
 "B-9x16": (6.0, [("sweep", 0.42, -12, 1.0), ("bang17", 0.42, -16, 0.6), ("latch", 30 / FPS, -8, 0.2), ("click", 66 / FPS, -4, 0.2), ("latch", 66 / FPS, -8, 0.2)]),
}
for name, (dur, ev) in PLANS.items():
    cmd = ["ffmpeg", "-loglevel", "error", "-y"]
    fc = []; labels = []
    for i, (k, t, g, trim) in enumerate(ev):
        cmd += ["-i", S[k]]
        d = max(0, int(round((t - ons[k][0]) * 1000)))
        fc.append(f"[{i}:a]atrim=0:{trim + ons[k][0]:.3f},volume={g}dB,afade=t=out:st={max(0, trim + ons[k][0] - 0.15):.3f}:d=0.15,aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d}[a{i}]")
        labels.append(f"[a{i}]")
    n = len(ev)
    cmd += ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo"]
    fc.append(f"[{n}:a]aformat=sample_fmts=fltp[sil]")
    fc.append("".join(labels) + f"[sil]amix=inputs={n + 1}:normalize=0:duration=longest,atrim=0:{dur},alimiter=limit=0.8:level=0[out]")
    out = os.path.join(OUT, f"Ian-Cover-EndCard-{name}-hits-v1.wav")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "48000", "-c:a", "pcm_s16le", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(name, r.returncode, r.stderr[-300:])
