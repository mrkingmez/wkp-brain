"""Build the Doom transition pairs md. Verifies every sound path, measures length and peak/mean dB with ffmpeg.
Run: python make_doom_transition_pairs.py
Writes L:\\Winter Wolfs Den review show\\EXPOSE\\Doom\\Reports\\Doom-Transition-Pairs.md
"""
import os, re, subprocess, sys

SND = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Sounds"
OUT = r"L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\Doom-Transition-Pairs.md"
FFMPEG = "ffmpeg"

# (name, premiere path, frames, sound file, level, suits)
P = [
 ("Whip pan", "Modern Transitions > Lights & Blurs > Directional Blur Impacts", 8, "02 - Whoosh Fly By 01.wav", -20, "Quick move between two hosts-talk pictures, a fast topic jump, any picture that arrives mid-sentence."),
 ("Glitch", "Modern Transitions > Essentials > Chaos Impacts", 10, "60 - Data Transmission Computer 01.wav", -22, "Doom's tech and Latveria talk, comment-section style stops, anything about armor and machines."),
 ("Flash bulb", "Modern Transitions > Essentials > Flash Impacts", 10, "74 - Burst 03.wav", -22, "A reveal picture, a big-name drop, the first look at a new character."),
 ("Panel wipe (comic panel)", "Modern Transitions > Transformers > Panel Wipe Impacts", 12, "03 - Hit Impact Short 02.wav", -20, "Comic cover or comic page pictures. The wipe reads as the next panel."),
 ("Page turn", "Modern Transitions > Transformers > Page Peel Impacts", 16, "06 - Whoosh Short 01.wav", -20, "Moving from one comic issue or era to the next, a 'turn the page' story beat."),
 ("Clock wipe (iris-style)", "Modern Transitions > Essentials > Clock Wipe Impacts", 14, "13 - Whoosh Short 03.wav", -22, "Flashback or origin stops, a character history beat, closing a chapter."),
 ("Zoom punch", "Modern Transitions > Lights & Blurs > Zoom Blur Impacts", 10, "20 - Hit Impact Short 03.wav", -20, "A punchline, a big claim, a power moment that should land hard."),
 ("Slam cut (stretch)", "Modern Transitions > Essentials > Stretch Impacts", 8, "04 - Hit Impact Metal 01.wav", -20, "Doom's power feats, anything that says 'he beat X'."),
 ("Split screen", "Modern Transitions > Transformers > Split Impacts", 12, "26 - Whoosh Multiple 03.wav", -22, "Two-sided stops: Doom versus Doom's rival, hero versus villain, versus lists."),
 ("Mirror flip", "Modern Transitions > Transformers > Mirror Impacts", 12, "27 - Whoosh Warble 03.wav", -22, "Doom and a doppelganger idea, Tony in the armor, identity jokes."),
 ("Ray burst", "Modern Transitions > Lights & Blurs > Ray Impacts", 12, "35 - Crystal Glow 02.wav", -22, "Discovery stops, a surprising fact, magic or Doctor Strange-type talk."),
 ("Burn", "Modern Transitions > Essentials > Burn Chroma Impacts", 12, "22 - Whoosh Fire 02.wav", -20, "Hot moments: Doom's temper, fire, a savage line, a villain win."),
 ("Flare", "Modern Transitions > Lights & Blurs > Flare Impacts", 12, "19 - Metallic Hit 01.wav", -20, "Armor and metal pictures, the mask, a shiny reveal."),
 ("Neon sweep", "Modern Transitions > Essentials > Neon Wipe Impacts", 12, "29 - Laser Short 01.wav", -22, "Green-card Doom Expose title moments, tech and sci-fi pictures, Earth-616 style cards."),
 ("Shatter slice", "Modern Transitions > Transformers > Slice Impacts", 12, "33 - Metallic Blast 01.wav", -22, "A broken-plan beat, Doom's scheme falling apart, an explosion or defeat picture."),
 ("Pop spring (joke)", "Modern Transitions > Animation > Pop Motion Impacts", 10, "12 - Rimshot01.wav", -6, "ONLY on a host's own joke. Rimshot is the one loud cue, keep it to one use per video."),
 ("Slow dark fade", "Modern Transitions > Essentials > Luma Fade Impacts", 18, "24 - Stab Dark Short 01.wav", -22, "Dark story beats and Doom's tragic origin. Heavy beats can also go silent on a plain Film Dissolve."),
 ("Slide in", "Modern Transitions > Transformers > Slide Impacts", 12, "10 - Whoosh Medium 02.wav", -20, "Neutral card or picture hand-off, lists of rankings, calm setup stops."),
]

def probe(path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", path, "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True)
    t = r.stderr
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", t)
    dur = int(d.group(1))*3600 + int(d.group(2))*60 + float(d.group(3)) if d else None
    mean = re.search(r"mean_volume: (-?[\d.]+) dB", t)
    mx = re.search(r"max_volume: (-?[\d.]+) dB", t)
    return dur, (mean.group(1) if mean else "?"), (mx.group(1) if mx else "?")

rows, missing = [], []
for i, (name, path, fr, f, lvl, suit) in enumerate(P, 1):
    full = os.path.join(SND, f)
    if not os.path.isfile(full):
        missing.append(full); continue
    dur, mean, mx = probe(full)
    use = "whole file" if dur <= 2.5 else "first 2.0 s with a 0.5 s fade"
    rows.append((i, name, path, fr, full, lvl, dur, mean, mx, use, suit))

if missing:
    print("MISSING", missing); sys.exit(1)

L = ["# Doom Transition Pairs", "",
 "Working md, wwd-vfx, 2026-12-02. Zac's call from the Modern Transitions list (`premiere-transitions.md`, Adobe Help Center list read 2026-10-14). No kit clips exist for these, so every one is a Premiere built-in. The only transition clip in the kit is `P:\\WWD Kit\\Transitions\\Blood Pour.mov`, which is red gore and does not fit Doom, left out on purpose. Frames are counted at the sequence frame rate. Folder names on your Premiere build may differ: type the name (example `Zoom Blur Impacts`) in the Effects search box.", "",
 "Rules that travel with these: about half of the placements get a designed cut, never the same move twice in a row, no one move more than twice a video, heavy beats (a death, a child hurt, Doom's mother) stay plain and silent, funny cues only on a host's own joke, no music under the talk.", "",
 "Sound is dropped on A3 or A4 on the first frame of the transition. The dB column is the starting level to type in Effect Controls > Volume > Level. Peak is the file's own measured peak, not mixed. Not heard by anyone, set by ear against the voices.", "",
 "Comic-book tone: panel wipe, page turn, flash bulb and zoom punch read as comic moves. Doom's green and steel: neon sweep, glitch, ray, flare.", ""]
L.append("| # | Name | Premiere built-in (Effects panel) | Frames | Paired sound (full path) | Level | Length | Peak | Mean | How to use the file | Suits |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|")
for (i, name, path, fr, full, lvl, dur, mean, mx, use, suit) in rows:
    L.append(f"| {i} | {name} | Effects > Video Transitions > {path} | {fr}f | `{full}` | {lvl} dB | {dur:.2f} s | {mx} dB | {mean} dB | {use} | {suit} |")
L += ["", "## Source of each sound", "",
 "Every file above is a copy in the Doom Sounds folder of an owned Adobe Production Elements file or Adobe Drum One-Shot (rimshot). Originals: `P:\\Sounds\\Sound FX\\Adobe\\Production Elements\\Production Element Title Transition <name>.wav`, rimshot `P:\\Sounds\\Music\\adobe\\Drum One Shots\\Drum_One-Shots_Brushes\\Rimshot01.wav`. See `Sounds\\sound-pull.md`.", "",
 "## Open", "",
 "- Zac's own glitch transition (third-party, name unknown) is not in this list. If he names it, swap it into pair 2 and keep the buzz sound.",
 "- Pairs are a menu of 18. The run sheet's own 47 placements were already set on 2026-12-01; pull from this list when Zac wants to swap or re-vary any of them.",
]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("wrote", OUT, len(rows), "pairs, all sounds exist")
