"""Wolfie Awards show pieces that carry no nominee or winner title unless it is passed in at run time.
Reuses the kit look (make_wolfie_winner_kit.py, make_wolfie_kit_v2.py). Silent mp4s; sound is muxed by the caller.
No names are stored in this file (secrecy rule): callers pass any text from local files.
"""
import os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_wolfie_winner_kit as k
import make_wolfie_kit_v2 as v2

W, H, CYAN, WHITE = k.W, k.H, k.CYAN, k.WHITE


def layer(head, big="", foot=""):
    """Left column: show name, head (wrapped), rule, big line, foot."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, cw = 110, 1100
    v2.shadow_text(d, (x, 200), k.SHOW.upper(), k.fnt(v2.SANS, 52), CYAN + (255,))
    f, lines = k.fit(head.upper(), v2.SANS, 160, cw, 3)
    y = 230 + int(f.size * 0.95)
    for s in lines:
        v2.shadow_text(d, (x, y), s, f, WHITE + (255,))
        y += int(f.size * 1.05)
    y -= int(f.size * 0.6)
    d.line((x, y, x + 440, y), fill=CYAN + (230,), width=6)
    if big:
        f, lines = k.fit(big, v2.BOLD, 140, cw, 3)
        y += int(f.size * 1.0)
        for s in lines:
            v2.shadow_text(d, (x, y), s, f, WHITE + (255,))
            y += int(f.size * 1.05)
    if foot:
        v2.shadow_text(d, (x, min(y + 80, 990)), foot, k.fnt(v2.SANS, 56), CYAN + (255,))
    assert im.getbbox()[3] <= 1060 and im.getbbox()[2] <= 1290, f"text out of frame {im.getbbox()}"
    return im


def frames(text, n):
    st = v2.stage()
    clear = k.keep_clear(text)
    tr = v2.Trophy((1330, 80, 1870, 1000))
    for i in range(n):
        cv = st.base(i, glint_every=10 ** 6, clear=clear)
        tr.draw(cv, i, n, push=0.05)
        cv.alpha_composite(k.faded(text, min(1.0, (i + 2) / 8)))
        p = i / max(1, n - 1)
        v2.add_light(cv, v2.band(-500 + p * (W + 1000 + 0.35 * H), 150), 40)
        yield cv.convert("RGB")


def card(out, seconds, head, big="", foot=""):
    """Write out (.mp4, silent) and a matching .png still."""
    text = layer(head, big, foot)
    n = int(round(seconds * k.FPS))
    for i, im in enumerate(frames(text, min(n, 40))):
        if i == min(n, 40) - 1:
            im.save(os.path.splitext(out)[0] + ".png")
    k.encode(frames(text, n), n, out)
