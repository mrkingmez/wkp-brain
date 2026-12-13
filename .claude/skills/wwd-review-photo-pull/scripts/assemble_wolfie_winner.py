r"""Assemble one Frozen Wolfie winner video: ident, clip, graphic, clip, graphic, clip, end card.
Spec: "Winner video spec" in WWD\reports\Award-Show-2026-Rights-Note.md.

  python assemble_wolfie_winner.py --category "Horror" --title "..." --out "<folder>\06 Horror winner.mp4" ^
      --clip "C:\a.mp4" 12.5 6 --clip "C:\b.mp4" 3 --clip "C:\c.mp4"
--clip PATH [IN seconds, default 0] [LENGTH seconds, default 6]. One to three clips.
Enforced: length 8 s max per clip, 20 s max of clips, 45 s max total; over 18 s of clips shortens the end card
then the ident. Clip audio is never mapped. Clips are contain-fitted (never cropped). Never overwrites.
--test-only writes the private-upload check file: the same cuts back to back, silent, no cards or text.
By eye, NOT checked by this script: official source, no title cards, dates or logos, and the hosts' line.
"""
import argparse, os, subprocess, sys, tempfile
import make_wolfie_winner_kit as kit

FPS = kit.FPS


def probe_seconds(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=duration:format=duration", "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    vals = [v for v in r.stdout.split() if v != "N/A"]
    if r.returncode or not vals:
        sys.exit(f"STOP: not a readable video: {path}")
    return float(vals[0])


def shot_cuts(path, start, secs):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(start), "-t", str(secs), "-i", path, "-an", "-vf",
                        "select='gt(scene,0.4)',showinfo", "-f", "null", "-"], capture_output=True, text=True)
    return [line.split("pts_time:")[1].split()[0] for line in r.stderr.splitlines() if "pts_time:" in line]


def parse_clip(spec):
    if len(spec) > 3:
        sys.exit(f"STOP: --clip takes PATH [IN] [LENGTH], got {spec}")
    path = spec[0]
    start = float(spec[1]) if len(spec) > 1 else 0.0
    secs = float(spec[2]) if len(spec) > 2 else 6.0
    if not os.path.isfile(path):
        sys.exit(f"STOP: clip not found: {path}")
    if start < 0 or secs <= 0:
        sys.exit(f"STOP: bad in point or length: {spec}")
    if secs > 8:
        sys.exit(f"STOP: {secs:g} s is over the 8 s clip max (target 6): {path}")
    have = probe_seconds(path)
    if start + secs > have + 0.001:
        sys.exit(f"STOP: {path} is {have:.2f} s, cannot take {secs:g} s from {start:g}")
    return path, start, round(secs * FPS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clip", action="append", nargs="+", required=True, metavar="PATH [IN] [LEN]")
    ap.add_argument("--category", default="")
    ap.add_argument("--title", default="")
    ap.add_argument("--art", default=kit.ART)
    ap.add_argument("--out", required=True)
    ap.add_argument("--test-only", action="store_true", help="clips only, silent, no cards or text")
    a = ap.parse_args()
    kit.check_text(a.category, a.title)
    kit.must_not_exist(a.out)
    if len(a.clip) > 3:
        sys.exit("STOP: three clips max")
    clips = [parse_clip(c) for c in a.clip]
    footage = sum(c[2] for c in clips)
    if footage > 20 * FPS:
        sys.exit(f"STOP: {footage / FPS:g} s of studio footage is over the 20 s cap (target 18)")
    over = max(0, footage - 18 * FPS)
    end_n = 4 * FPS - min(over, FPS)
    ident_n = 3 * FPS - max(0, over - FPS)
    total = ident_n + end_n + footage + (len(clips) - 1) * 10 * FPS
    if total > 45 * FPS:
        sys.exit(f"STOP: {total / FPS:g} s is over the 45 s total cap")

    for path, start, n in clips:
        cuts = shot_cuts(path, start, n / FPS)
        if cuts:
            print(f"WARNING: possible shot change inside {os.path.basename(path)} at +{', +'.join(cuts)} s (one shot each)")

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    st = None if a.test_only else kit.Stage(a.art)
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(a.out))) as tmp:
        ident, graphic, end = (os.path.join(tmp, x) for x in ("ident.mov", "graphic.mov", "end.mov"))
        if not a.test_only:
            kit.encode(kit.ident_frames(st, a.category, a.title, ident_n), ident_n, ident, sound=True, codec="temp")
        if not a.test_only and len(clips) > 1:
            kit.encode(kit.graphic_frames(st, a.category, a.title, 300), 300, graphic, codec="temp")
        if not a.test_only:
            kit.encode(kit.end_frames(st, a.category, a.title, end_n), end_n, end, sound=True, codec="temp")

        order = [("card", ident, ident_n)]
        for k, c in enumerate(clips):
            if k:
                order.append(("card", graphic, 300))
            order.append(("clip", c, c[2]))
        order.append(("card", end, end_n))
        if a.test_only:
            order = [o for o in order if o[0] == "clip"]
            total = footage

        inputs, filters, pads, idx = [], [], "", 0
        for k, (kind, item, n) in enumerate(order):
            if kind == "card":
                inputs += ["-i", item]
                filters.append(f"[{idx}:v]setsar=1,format=yuv420p,setpts=PTS-STARTPTS[v{k}]")
                filters.append(f"[{idx}:a]atrim=0:{n / FPS:.6f},asetpts=PTS-STARTPTS[a{k}]")
                idx += 1
            else:
                path, start, _ = item
                # -an on the input: the clip's audio is never read. Silence is generated instead.
                inputs += ["-an", "-ss", f"{start}", "-i", path]
                filters.append(f"[{idx}:v:0]setpts=PTS-STARTPTS,fps={FPS},scale=1920:1080:force_original_aspect_ratio=decrease,"
                               f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,setsar=1,format=yuv420p,"
                               f"tpad=stop_mode=clone:stop_duration=0.2,trim=end_frame={n},setpts=PTS-STARTPTS[v{k}]")
                filters.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{n / FPS:.6f}[a{k}]")
                idx += 1
            pads += f"[v{k}][a{k}]"
        filters.append(f"{pads}concat=n={len(order)}:v=1:a=1[v][a]")
        subprocess.run(["ffmpeg", "-v", "error", "-n", *inputs, "-filter_complex", ";".join(filters), "-map", "[v]",
                        "-map", "[a]", "-r", str(FPS), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac",
                        "-b:a", "192k", "-ar", "48000", "-map_metadata", "-1", "-movflags", "+faststart", a.out], check=True)

    t = 0
    print("TIMELINE")
    for kind, item, n in order:
        label = os.path.basename(item[0]) if kind == "clip" else os.path.splitext(os.path.basename(item))[0]
        print(f"  {t / FPS:6.2f} to {(t + n) / FPS:6.2f}  {kind:4s} {label}")
        t += n
    print(f"studio footage {footage / FPS:g} s, total {total / FPS:g} s")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
