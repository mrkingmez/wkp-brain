r"""2nd Annual Frozen Wolfie Awards: social nominee cards, 2026-12-09.
For each card in nominee_cards.json (already in alphabetical order) writes, into Social Nominees:
  'NN Nominees <Short> 4x5.png'  1080x1350 (Instagram and Facebook feed)
  'NN Nominees <Short> 16x9.png' 1920x1080 (same render as the playback card)
Same night-ice look and slot shape as the playback cards. Nominees only: no date, no winner text.
Four slots get identical size, spacing and style. Content stays inside the centre 3:4 crop (profile grid) too.
Never overwrites. python make_wolfie_nominee_social.py [--only 01,04]
"""
import argparse, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_wolfie_winner_kit as k

BASE = r"L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026"
SRC = os.path.join(BASE, "Cards and Art", "Nominee Cards", "nominee_cards.json")
OUT = os.path.join(BASE, "Social Nominees")
PW, PH = 1080, 1350
LX, TW = 90, 900          # 90 px margins, 900 px column


BG = None  # set from --bg


def portrait_bg():
    if BG:
        im = k.stage_bg(BG, PW, PH, text_right=0)
        # text spans the full width here: darken the whole centre a touch more for legibility
        shade = Image.new("RGBA", (PW, PH), (4, 12, 28, 95))
        im.alpha_composite(shade)
        fr = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        sx, sy = PW / k.W, PH / k.H
        for o, x0, y0, x1, y1, w in k.FERNS:
            d.line((x0 * sx, y0 * sy, x1 * sx, y1 * sy), fill=k.ICE + (34 + 22 * w,), width=w)
        return im, fr
    yy, xx = np.mgrid[0:PH, 0:PW]
    t = (yy / PH)[..., None]
    a = np.array((5, 12, 30)) * (1 - t) + np.array((10, 34, 58)) * t
    glow = np.exp(-(((xx - 540) / 620.0) ** 2 + ((yy - 1180) / 520.0) ** 2))
    a = a + glow[..., None] * np.array((8, 60, 90))
    a += np.random.default_rng(3).normal(0, 2.0, (PH, PW, 1))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    fr = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    d = ImageDraw.Draw(fr)
    sx, sy = PW / k.W, PH / k.H
    for o, x0, y0, x1, y1, w in k.FERNS:
        d.line((x0 * sx, y0 * sy, x1 * sx, y1 * sy), fill=k.ICE + (34 + 22 * w,), width=w)
    return im, fr


def card(category, nominees):
    cv, ferns = portrait_bg()
    head = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    h = ImageDraw.Draw(head)
    f, lines = k.fit(k.SHOW, k.SANS, 46, TW, 1)
    h.text((LX, 150), lines[0], font=f, fill=k.CYAN + (255,), anchor="ls")
    h.line((LX, 172, LX + f.getlength(lines[0]), 172), fill=k.CYAN + (150,), width=3)
    h.text((LX, 250), "Nominees", font=k.fnt(k.SANS, 40), fill=k.ICE + (255,), anchor="ls")
    f2, l2 = k.fit(category.upper(), k.SANS, 72, TW, 1)
    h.text((LX, 335), l2[0], font=f2, fill=k.WHITE + (255,), anchor="ls")
    # keep frost out from behind the typed header and slots
    box = Image.new("L", (PW, PH), 0)
    ImageDraw.Draw(box).rectangle((LX - 30, 90, LX + TW + 30, 1230), fill=255)
    clear = box.filter(ImageFilter.GaussianBlur(30))
    ferns.putalpha(Image.fromarray((np.array(ferns.getchannel("A")) * (1 - np.array(clear) / 255.0 * 0.85)).astype(np.uint8)))
    cv.alpha_composite(ferns)
    cv.alpha_composite(head)
    for i in range(4):
        y, x0, x1 = 400 + i * 190, LX, LX + TW
        pts = [(x0 + 34, y), (x1, y), (x1, y + 112), (x1 - 34, y + 146), (x0, y + 146), (x0, y + 34)]
        s = ImageDraw.Draw(cv)
        slot = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        sd = ImageDraw.Draw(slot)
        sd.polygon(pts, fill=(8, 36, 62, 205))
        sd.line(pts + pts[:1], fill=k.ICE + (230,), width=3)
        f3, l3 = k.fit(nominees[i], k.BOLD, 58, TW - 90, 2)
        top = y + 73 - (len(l3) - 1) * f3.size * 0.55
        for j, line in enumerate(l3):
            sd.text((x0 + 40, top + j * f3.size * 1.1), line, font=f3, fill=k.WHITE + (255,), anchor="lm")
        cv.alpha_composite(slot)
    return cv.convert("RGB")


def poster_parts45(category, nominees, only=None):
    """4x5 poster card as layers: (base = backdrop plus frost, trophy, head, deck). Same header, four equal posters,
    small titles, the 3D trophy below. 90 px margins, bottom 230 px clear."""
    nominees = k.sort_nominees(nominees)
    cv, ferns = portrait_bg()
    head = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    h = ImageDraw.Draw(head)
    f, lines = k.fit(k.SHOW, k.SANS, 46, TW, 1)
    h.text((LX, 140), lines[0], font=f, fill=k.CYAN + (255,), anchor="ls")
    h.line((LX, 160, LX + f.getlength(lines[0]), 160), fill=k.CYAN + (150,), width=3)
    h.text((LX, 225), "Nominees", font=k.fnt(k.SANS, 38), fill=k.ICE + (255,), anchor="ls")
    f2, l2 = k.fit(category.upper(), k.SANS, 72, TW, 1)
    h.text((LX, 305), l2[0], font=f2, fill=k.WHITE + (255,), anchor="ls")
    deck = k.poster_row((PW, PH), LX + 6, 360, 204, 306, 24, nominees, max_lines=2, top=30, only=only)
    trophy = k.trophy_layer((PW, PH), (LX, 748, LX + TW, 1185))
    box = Image.new("L", (PW, PH), 0)
    ImageDraw.Draw(box).rectangle((LX - 30, 90, LX + TW + 30, 1130), fill=255)
    clear = box.filter(ImageFilter.GaussianBlur(30))
    ferns.putalpha(Image.fromarray((np.array(ferns.getchannel("A")) * (1 - np.array(clear) / 255.0 * 0.85)).astype(np.uint8)))
    cv.alpha_composite(ferns)
    return cv, trophy, head, deck


def card_posters(category, nominees):
    cv, trophy, head, deck = poster_parts45(category, nominees)
    cv.alpha_composite(trophy)
    cv.alpha_composite(head)
    cv.alpha_composite(deck)
    return cv.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--outdir", default=OUT)
    ap.add_argument("--bg", default="", help="backdrop art ('stage' = owned stage 2.png); empty = original night-ice")
    ap.add_argument("--posters", action="store_true", help="poster layout with 3D trophy (use --bg stage-clean)")
    a = ap.parse_args()
    global BG
    BG = k.STAGE_BG if a.bg == "stage" else (a.bg or None)
    want = [x for x in a.only.split(",") if x]
    os.makedirs(a.outdir, exist_ok=True)
    st = k.Stage(None if a.posters else k.ART, BG)
    for c in json.load(open(SRC, encoding="utf-8")):
        if want and c["n"] not in want:
            continue
        assert len(c["nominees"]) == 4
        k.check_text(c["category"], *c["nominees"])
        base = os.path.join(a.outdir, f'{c["n"]} Nominees {c["short"]}')
        p45, p169 = base + " 4x5.png", base + " 16x9.png"
        k.must_not_exist(p45)
        k.must_not_exist(p169)
        if a.posters:
            card_posters(c["category"], c["nominees"]).save(p45)
            k.nominee_image_posters(st, c["category"], c["nominees"]).save(p169)
        else:
            card(c["category"], c["nominees"]).save(p45)
            k.nominee_image(st, c["category"], c["nominees"]).save(p169)
        print("wrote", p45)


if __name__ == "__main__":
    main()
