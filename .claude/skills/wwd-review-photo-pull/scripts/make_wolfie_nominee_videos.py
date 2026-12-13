r"""2nd Annual Frozen Wolfie Awards: nominee videos for 8 awards, 2026-12-09.
For each award in nominee_cards.json: 2.0 s open (category and show name, owned hit at low gain), four EQUAL 2.4 s slots
(one muted clip each, title in our own lower third, alphabetical, leading The/A ignored, digits first), 1.0 s end hold.
Clip audio is never mapped. Clips are contain-fitted, never cropped. Card-only slot = night-ice background, same lower third.
Also writes the 1080x1350 version (night-ice backdrop behind the contained 16:9 frame, never a crop).
Never overwrites. python make_wolfie_nominee_videos.py [--only 01,05] [--tmp <dir>] [--no45]

REVEAL MODE (2026-12-09, --reveal): nominee reveal videos, official posters only, no clips. 14.0 s, 30 fps. Stage backdrop and the
3D trophy on screen the whole time, show name and category from frame 0, then the four posters pop in ONE AT A TIME (same
animation, same 0.5 s, same 2.4 s spacing, alphabetical), then all four hold together. One owned whoosh per poster (same
file, same gain). No music. Writes 16x9 and 4x5 into --outdir and the 16x9 again as the playback mp4 into --playdir.
  python make_wolfie_nominee_videos.py --reveal [--only 01] [--outdir <dir>] [--playdir <dir>] [--tmp <dir>]
"""
import argparse, json, math, os, re, shutil, subprocess, sys
from PIL import Image, ImageChops, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_wolfie_winner_kit as k

BASE = r"L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026"
SRC = os.path.join(BASE, "Cards and Art", "Nominee Cards", "nominee_cards.json")
CLIPS = os.path.join(BASE, "Nominee Videos", "source")
OUT = os.path.join(BASE, "Social Nominees")
FPS = k.FPS
SLOT_N, OPEN_N, HOLD_N = 72, 60, 30          # 2.4 s, 2.0 s, 1.0 s

# title -> (file under CLIPS\<folder>, in seconds) ; None = card-only slot. Default is clip1.mp4 at 0.
OVERRIDE = {
    "12 Monkeys": None,                                    # every usable source carries a watermark or title text
    "Carrie": ("NJTf5CIAcjc.mp4", 51.85),                  # clip1 had the studio bug; this shot ends before the title card
    "Hokum": ("jP2nDyQWBOU.mp4", 7.2),                     # clip1 was 2.3 s and started black
    "Spider-Noir": ("DfowFyDxUXo.mp4", 8.5),               # clip1 was 1.75 s
}
MASK_TOP = {"Percy Jackson": 196}                          # clip1 carries a sliver of the studio title at the top edge


def sort_key(t):
    s = re.sub(r"^(the|a)\s+", "", t.strip(), flags=re.I).lower()
    return (0 if s[:1].isdigit() else 1, s)


def folder(t):
    return t.replace(":", "")


def lower_third(title):
    im = Image.new("RGBA", (k.W, k.H), (0, 0, 0, 0))
    s = ImageDraw.Draw(im)
    x0, x1, y = 96, 96 + 1260, 846
    pts = [(x0 + 34, y), (x1, y), (x1, y + 104), (x1 - 34, y + 138), (x0, y + 138), (x0, y + 34)]
    s.polygon(pts, fill=(8, 36, 62, 225))
    s.line(pts + pts[:1], fill=k.ICE + (235,), width=3)
    f = k.fnt(k.BOLD, 72)
    assert f.getlength(title) <= 1260 - 90, f"title too long for the plate: {title}"
    s.text((x0 + 40 + 3, y + 69 + 4), title, font=f, fill=(0, 8, 20, 200), anchor="lm")
    s.text((x0 + 40, y + 69), title, font=f, fill=k.WHITE + (255,), anchor="lm")
    return im


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("STOP: ffmpeg failed\n" + " ".join(cmd) + "\n" + r.stderr[-1500:])


def slot(st, title, tmp, n):
    lt = os.path.join(tmp, f"lt{n}.png")
    lower_third(title).save(lt)
    out = os.path.join(tmp, f"slot{n}.mov")
    dur = SLOT_N / FPS
    ov = OVERRIDE.get(title, "default")
    fx = f"fade=t=in:st=0.3:d=0.3:alpha=1,fade=t=out:st={dur - 0.4:.2f}:d=0.3:alpha=1"
    if ov is None:
        bg = os.path.join(tmp, f"bg{n}.mov")
        k.encode((st.base(i + 20, win_alpha=0.0, glint_every=10 ** 6).convert("RGB") for i in range(SLOT_N)), SLOT_N, bg, codec="temp")
        run(["ffmpeg", "-v", "error", "-y", "-i", bg, "-loop", "1", "-framerate", str(FPS), "-t", f"{dur}", "-i", lt,
             "-filter_complex", f"[1:v]format=rgba,{fx}[l];[0:v:0]setpts=PTS-STARTPTS,format=yuv420p[v];[v][l]overlay,format=yuv420p,trim=end_frame={SLOT_N}",
             "-an", "-r", str(FPS), "-c:v", "libx264", "-crf", "14", out])
        return out, "card-only"
    name, ss = ov if ov != "default" else ("clip1.mp4", 0.0)
    path = os.path.join(CLIPS, folder(title), name)
    if not os.path.isfile(path):
        sys.exit(f"STOP: clip missing {path}")
    mask = f",drawbox=0:0:{k.W}:{MASK_TOP[title]}:black:fill" if title in MASK_TOP else ""
    run(["ffmpeg", "-v", "error", "-y", "-an", "-ss", f"{ss}", "-i", path, "-loop", "1", "-framerate", str(FPS), "-t", f"{dur}", "-i", lt,
         "-filter_complex",
         f"[0:v:0]setpts=PTS-STARTPTS,fps={FPS},scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,"
         f"setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.3{mask}[v];[1:v]format=rgba,{fx}[l];[v][l]overlay,format=yuv420p,trim=end_frame={SLOT_N}",
         "-an", "-r", str(FPS), "-c:v", "libx264", "-crf", "14", out])
    return out, f"{name} @ {ss}"


# ---------- reveal mode ----------
REVEAL_N = 420                                   # 14.0 s
R_START, R_STEP, R_POP = 60, 72, 15              # first poster at 2.0 s, then every 2.4 s, pop lasts 0.5 s
WHOOSH = r"P:\Sounds\Sound FX\audioblocks-fast-start-whoosh_BKITlG8RwU.mp3"
WHOOSH_GAIN, WHOOSH_LEN, WHOOSH_LEAD = 0.6, 0.8, 0.10   # gain 0.6 (was 0.35, raised 2026-12-09); 0.8 s of the file; starts 0.1 s before the pop


def _flakes(size, i, scale):
    w, h = size
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    t = i / FPS
    for x, y, v, r, ph in STAGE_SNOW:
        px, py = ((x + 14 * math.sin(t * 0.8 + ph)) * scale) % w, ((y + v * t) * scale) % h
        r *= scale
        d.ellipse((px - r, py - r, px + r, py + r), fill=(225, 245, 255, 120))
    return im


def _pop(layer, rect, pivot, p):
    """Same animation for every poster: rise 36 px, scale 0.90 to 1.0, fade in, cubic ease-out. p in 0..1."""
    e = k.ease(p)
    x0, y0, x1, y1 = rect
    crop = layer.crop(rect)
    sc_ = 0.90 + 0.10 * e
    nw, nh = max(1, int(crop.width * sc_)), max(1, int(crop.height * sc_))
    crop = crop.resize((nw, nh), Image.BICUBIC)
    crop.putalpha(crop.getchannel("A").point(lambda v: int(v * e)))
    px, py = pivot
    nx = int(px - (px - x0) * sc_)
    ny = int(py - (py - y0) * sc_ + 36 * (1 - e))
    return crop, (nx, ny)


def reveal_frames(size, base, top, slots, scale):
    """base = backdrop with frost (RGBA), top = trophy + header (RGBA), slots = [(layer, rect, pivot)] in play order."""
    W_, H_ = size
    for i in range(REVEAL_N):
        cv = base.copy()
        cv.alpha_composite(_flakes(size, i, scale))
        cv.alpha_composite(top)
        for j, (layer, rect, pivot) in enumerate(slots):
            p = (i - (R_START + j * R_STEP)) / R_POP
            if p <= 0:
                continue
            if p >= 1:
                cv.alpha_composite(layer.crop(rect), rect[:2])
            else:
                c, pos = _pop(layer, rect, pivot, p)
                cv.alpha_composite(c, pos)
        yield cv.convert("RGB")


def whoosh_filter():
    parts, mix = [], ""
    for j in range(4):
        t = (R_START + j * R_STEP) / FPS - WHOOSH_LEAD
        ms = int(t * 1000)
        parts.append(f"[w{j}]atrim=0:{WHOOSH_LEN},afade=t=out:st={WHOOSH_LEN - 0.25}:d=0.25,volume={WHOOSH_GAIN},adelay={ms}|{ms}[d{j}]")
        mix += f"[d{j}]"
    split = "[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=4" + "".join(f"[w{j}]" for j in range(4))
    return split + ";" + ";".join(parts) + f";{mix}amix=inputs=4:normalize=0:duration=longest,apad[a]"


def reveal_audio(tmp):
    """The whole 14 s sound track as one wav (the same owned whoosh at each poster), built once, then muxed."""
    wav = os.path.join(tmp, "reveal_audio.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", WHOOSH, "-filter_complex", whoosh_filter(), "-map", "[a]", "-t", f"{REVEAL_N / FPS:.4f}", "-ar", "48000", "-ac", "2", wav])
    return wav


def encode_reveal(frames, size, out, wav):
    cmd = ["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{size[0]}x{size[1]}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
           "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{REVEAL_N / FPS:.4f}", "-map_metadata", "-1",
           "-movflags", "+faststart", out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for im in frames:
        pr.stdin.write(im.tobytes())
    pr.stdin.close()
    if pr.wait():
        sys.exit(f"STOP: ffmpeg failed on {out}")
    print("wrote", out)


def reveal_16x9(st, category, noms):
    head, _, trophy = k.poster_parts(category, noms)
    deck = k.poster_row((k.W, k.H), k.LEFT, 350, 284, 426, 28, noms)
    clear = k.keep_clear(head, deck)
    base = st.bg.copy()
    fr = st.full_frost.copy()
    fr.putalpha(ImageChops.multiply(fr.getchannel("A"), ImageChops.invert(clear)))
    base.alpha_composite(fr)
    top = trophy.copy()
    top.alpha_composite(head)
    slots = []
    for j in range(4):
        layer = k.poster_row((k.W, k.H), k.LEFT, 350, 284, 426, 28, noms, only=j)
        x = k.LEFT + j * (284 + 28)
        rect = (x - 40, 350 - 40, x + 284 + 40, 350 + 426 + 190)
        slots.append((layer, rect, (x + 142, 350 + 213)))
    return (k.W, k.H), base, top, slots, 1.0


def reveal_4x5(category, noms):
    import make_wolfie_nominee_social as sc
    sc.BG = k.STAGE_BG
    size = (sc.PW, sc.PH)
    base, trophy, head, _ = sc.poster_parts45(category, noms)
    top = trophy.copy()
    top.alpha_composite(head)
    slots = []
    for j in range(4):
        _, _, _, layer = sc.poster_parts45(category, noms, only=j)
        x = sc.LX + 6 + j * (204 + 24)
        rect = (x - 36, 360 - 36, x + 204 + 36, 360 + 306 + 150)
        slots.append((layer, rect, (x + 102, 360 + 153)))
    return size, base, top, slots, sc.PW / k.W


STAGE_SNOW = None


def main_reveal(a):
    cards = json.load(open(SRC, encoding="utf-8"))
    want = [x for x in a.only.split(",") if x]
    global STAGE_SNOW
    st = k.Stage(None, k.STAGE_BG)
    STAGE_SNOW = st.snow
    os.makedirs(a.playdir, exist_ok=True)
    os.makedirs(a.tmp, exist_ok=True)
    wav = reveal_audio(a.tmp)
    for c in cards:
        if want and c["n"] not in want:
            continue
        noms = k.sort_nominees(c["nominees"])
        assert noms == c["nominees"] and len(noms) == 4, f"json order is not alphabetical for {c['n']}"
        k.check_text(c["category"], *noms)
        base = os.path.join(a.outdir, f'{c["n"]} Nominee Video {c["short"]}')
        o169, o45 = base + " 16x9.mp4", base + " 4x5.mp4"
        play = os.path.join(a.playdir, f'{c["n"]} Nominees {c["short"]}.mp4')
        for o in (o169, o45, play):
            k.must_not_exist(o)
        size, bs, top, slots, scale = reveal_16x9(st, c["category"], noms)
        encode_reveal(reveal_frames(size, bs, top, slots, scale), size, o169, wav)
        shutil.copyfile(o169, play)
        print("wrote", play)
        size, bs, top, slots, scale = reveal_4x5(c["category"], noms)
        encode_reveal(reveal_frames(size, bs, top, slots, scale), size, o45, wav)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reveal", action="store_true")
    ap.add_argument("--playdir", default=os.path.join(BASE, "00 Playback"))
    ap.add_argument("--only", default="")
    ap.add_argument("--tmp", default=r"D:\WKP\scratch\nomvid\build")
    ap.add_argument("--outdir", default=OUT)
    ap.add_argument("--no45", action="store_true")
    a = ap.parse_args()
    if a.reveal:
        return main_reveal(a)
    want = [x for x in a.only.split(",") if x]
    os.makedirs(a.tmp, exist_ok=True)
    os.makedirs(a.outdir, exist_ok=True)
    cards = json.load(open(SRC, encoding="utf-8"))
    st = k.Stage(k.ART)
    for c in cards:
        if want and c["n"] not in want:
            continue
        noms = sorted(c["nominees"], key=sort_key)
        assert len(noms) == 4 and noms == c["nominees"], f"json order is not alphabetical for {c['n']}"
        k.check_text(c["category"], *noms)
        base = os.path.join(a.outdir, f'{c["n"]} Nominee Video {c["short"]}')
        o169, o45 = base + " 16x9.mp4", base + " 4x5.mp4"
        k.must_not_exist(o169)
        if not a.no45:
            k.must_not_exist(o45)
        tmp = os.path.join(a.tmp, c["n"])
        os.makedirs(tmp, exist_ok=True)
        parts = []
        op = os.path.join(tmp, "open.mov")
        k.encode(k.ident_frames(st, c["category"], "", OPEN_N), OPEN_N, op, sound=True, gain=0.3, codec="temp")
        parts.append((op, OPEN_N))
        log = []
        for i, t in enumerate(noms):
            p, what = slot(st, t, tmp, i)
            parts.append((p, SLOT_N))
            log.append((t, what))
        hp = os.path.join(tmp, "hold.mov")
        k.encode(k.graphic_frames(st, c["category"], "", HOLD_N), HOLD_N, hp, codec="temp")
        parts.append((hp, HOLD_N))
        inputs, fl, pads = [], [], ""
        for j, (p, n) in enumerate(parts):
            inputs += ["-i", p]
            fl.append(f"[{j}:v]setsar=1,fps={FPS},format=yuv420p,setpts=PTS-STARTPTS[v{j}]")
            if j == 0:
                fl.append(f"[{j}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{n / FPS:.6f},asetpts=PTS-STARTPTS[a{j}]")
            else:
                fl.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{n / FPS:.6f},asetpts=PTS-STARTPTS[a{j}]")
            pads += f"[v{j}][a{j}]"
        fl.append(f"{pads}concat=n={len(parts)}:v=1:a=1[v][a]")
        run(["ffmpeg", "-v", "error", "-n", *inputs, "-filter_complex", ";".join(fl), "-map", "[v]", "-map", "[a]", "-r", str(FPS),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-map_metadata", "-1",
             "-movflags", "+faststart", o169])
        print("wrote", o169, [f"{t}: {w}" for t, w in log])
        if not a.no45:
            bgp = os.path.join(a.tmp, "bg45.png")
            if not os.path.exists(bgp):
                import make_wolfie_nominee_social as sc
                bg, fr = sc.portrait_bg()
                bg.alpha_composite(fr)
                bg.convert("RGB").save(bgp)
            run(["ffmpeg", "-v", "error", "-n", "-i", o169, "-loop", "1", "-framerate", str(FPS), "-i", bgp, "-filter_complex",
                 "[0:v]scale=1080:-2[fg];[1:v][fg]overlay=(W-w)/2:(H-h)/2:shortest=1,format=yuv420p[v]", "-map", "[v]", "-map", "0:a", "-c:v", "libx264",
                 "-crf", "18", "-c:a", "copy", "-map_metadata", "-1", "-movflags", "+faststart", o45])
            print("wrote", o45)


if __name__ == "__main__":
    main()
