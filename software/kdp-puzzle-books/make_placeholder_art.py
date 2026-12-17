"""Make test-only placeholder line art (40 scenes plus a cover) so the coloring builder can be tried before
Zac's real pictures exist.

    python make_placeholder_art.py D:\\WKP\\scratch\\coloring-test\\art

NEVER write these into D:\\WKP\\KDP\\books\\scripture-peace\\art. They are plain shapes, not book art.
A few pictures are made on purpose with the problems real Firefly pictures have: small size, soft gray
edges, a see-through background, specks, a wide shape, ink touching the edge.
"""
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw

SS = 2     # draw at 2x then shrink: soft gray edges like a real picture


def scene(n, w, h, rng):
    im = Image.new("L", (w * SS, h * SS), 255)
    d = ImageDraw.Draw(im)
    lw = max(5, int(w * SS / 150))
    W, H = w * SS, h * SS
    kind = n % 5
    m = int(W * 0.08)
    j = rng.uniform(-.05, .05)
    # a few small circles so no two scenes are identical and the page has real ink
    for _ in range(3 + n % 7):
        x, y, r = W * rng.uniform(.1, .9), H * rng.uniform(.05, .95), W * rng.uniform(.02, .06)
        d.ellipse((x - r, y - r, x + r, y + r), outline=0, width=lw)
    if kind == 0:      # sun over hills
        d.ellipse((W * (.55 + j), H * .12, W * (.85 + j), H * .12 + W * .3), outline=0, width=lw)
        for i in range(8):
            a = i * math.pi / 4
            cx, cy, r = W * .70, H * .12 + W * .15, W * .15
            d.line((cx + math.cos(a) * r * 1.2, cy + math.sin(a) * r * 1.2, cx + math.cos(a) * r * 1.6, cy + math.sin(a) * r * 1.6), fill=0, width=lw)
        d.arc((-W * .2, H * .55, W * .7, H * 1.2), 180, 360, fill=0, width=lw)
        d.arc((W * .3, H * .6, W * 1.2, H * 1.3), 180, 360, fill=0, width=lw)
    elif kind == 1:    # waves
        for k in range(7):
            y0 = H * (.3 + k * .09 + j)
            pts = [(x, y0 + math.sin(x / W * 6 * math.pi + k) * H * .02) for x in range(int(m), int(W - m), 8)]
            d.line(pts, fill=0, width=lw)
        d.ellipse((W * .4, H * .08, W * .6, H * .08 + W * .2), outline=0, width=lw)
    elif kind == 2:    # tree
        d.rectangle((W * (.46 + j), H * .55, W * (.54 + j), H * .88), outline=0, width=lw)
        d.ellipse((W * .2, H * .15, W * .8, H * .6), outline=0, width=lw)
        for i in range(6):
            x = W * rng.uniform(.3, .7)
            y = H * rng.uniform(.25, .5)
            d.ellipse((x, y, x + W * .07, y + W * .07), outline=0, width=lw)
    elif kind == 3:    # path and fence
        d.line((W * (.3 + j), H * .9, W * .5, H * .4), fill=0, width=lw)
        d.line((W * .7, H * .9, W * .52, H * .4), fill=0, width=lw)
        for i in range(5):
            x = W * (.08 + i * .04)
            d.rectangle((x, H * .5 - i * H * .02, x + W * .025, H * .8), outline=0, width=lw)
    else:              # birds
        for i in range(5):
            x, y = W * rng.uniform(.15, .8), H * rng.uniform(.15, .7)
            s = W * rng.uniform(.06, .12)
            d.arc((x, y, x + s, y + s), 200, 340, fill=0, width=lw)
            d.arc((x + s, y, x + 2 * s, y + s), 200, 340, fill=0, width=lw)
    return im.resize((w, h), Image.LANCZOS)


def save_variants(out_dir, count=40, seed=1):
    os.makedirs(out_dir, exist_ok=True)
    sizes = {n: (1024, 1365) for n in range(1, count + 1)}              # 3:4, small: needs a 1.76x upscale
    sizes.update({2: (1800, 2400), 3: (2400, 3200), 4: (1365, 1024), 5: (1200, 1200), 6: (512, 683)})   # exact, big, wide, square, tiny
    for n in range(1, count + 1):
        w, h = sizes[n]
        im = scene(n, w, h, random.Random(seed * 1000 + n))
        rng = random.Random(seed + n)
        out = im
        if n == 7:                                                       # see-through background (RGBA)
            a = np.asarray(im)
            rgba = np.zeros((h, w, 4), np.uint8)
            rgba[..., 3] = np.where(a < 200, 255, 0)
            out = Image.fromarray(rgba, "RGBA")
        elif n == 8:                                                     # specks
            a = np.array(im)
            for _ in range(60):
                y, x = rng.randrange(h), rng.randrange(w)
                a[y:y + 2, x:x + 2] = 0
            out = Image.fromarray(a)
        elif n == 9:                                                     # soft gray noise and a light gray wash
            a = np.asarray(im).astype(int) - np.random.RandomState(3).randint(0, 25, (h, w))
            out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        elif n == 10:                                                    # ink runs to the edge
            d = ImageDraw.Draw(im)
            d.line((0, h // 2, w - 1, h // 2), fill=0, width=6)
            out = im
        elif n == 11:                                                    # color RGB with a tinted background
            rgb = Image.merge("RGB", (im, im, im))
            out = Image.blend(rgb, Image.new("RGB", rgb.size, (255, 244, 220)), 0.35)
        path = os.path.join(out_dir, f"Scripture-{n:02d}.png")
        out.save(path)
    # cover art: a simple full color sunrise scene, 3:4
    w, h = 1800, 2400
    cov = Image.new("RGB", (w, h))
    px = cov.load()
    for y in range(h):
        t = y / h
        col = (int(250 - 90 * t), int(190 - 40 * t), int(110 + 70 * t))
        for x in range(w):
            px[x, y] = col
    d = ImageDraw.Draw(cov)
    d.ellipse((w * .3, h * .35, w * .7, h * .35 + w * .4), fill=(255, 235, 170))
    d.polygon([(0, h * .75), (w * .4, h * .55), (w, h * .8), (w, h), (0, h)], fill=(70, 100, 120))
    cov.save(os.path.join(out_dir, "Scripture-Cover.png"))
    return out_dir


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    if os.path.normpath(sys.argv[1]).lower().endswith(os.path.join("kdp", "books", "scripture-peace", "art")):
        print("Refusing: that is where the real pictures go.")
        sys.exit(2)
    print("wrote placeholder art to", save_variants(sys.argv[1]))
