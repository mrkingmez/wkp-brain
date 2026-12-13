r"""2nd Annual Frozen Wolfie Awards: nominee cards for all 8 awards, 2026-12-09.
Reads nominee_cards.json (written beside the outputs in Cards and Art\Nominee Cards), builds
'NN Nominees <Short>.png' and '.mp4' into 00 Playback using make_wolfie_winner_kit (same layout as Nominee Card.png).
Nominees only. Never overwrites: an existing output stops the run.
  python make_wolfie_nominee_cards.py [--only 01,05] [--outdir <dir>]
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_wolfie_winner_kit as k

BASE = r"L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026"
SRC = os.path.join(BASE, "Cards and Art", "Nominee Cards", "nominee_cards.json")
OUT = os.path.join(BASE, "00 Playback")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--outdir", default=OUT)
    ap.add_argument("--src", default=SRC)
    ap.add_argument("--bg", default="", help="backdrop art file ('stage' = owned stage 2.png); empty = original night-ice")
    ap.add_argument("--posters", action="store_true", help="poster layout: four official posters + 3D trophy (needs --bg stage-clean for no pillars)")
    ap.add_argument("--png-only", action="store_true", help="write PNGs only, skip the mp4")
    a = ap.parse_args()
    cards = json.load(open(a.src, encoding="utf-8"))
    want = [x for x in a.only.split(",") if x]
    bg = k.STAGE_BG if a.bg == "stage" else (a.bg or None)
    st = k.Stage(None if a.posters else k.ART, bg)
    img = (lambda *x: k.nominee_image_posters(st, *x)) if a.posters else (lambda *x: k.nominee_image(st, *x))
    os.makedirs(a.outdir, exist_ok=True)
    for c in cards:
        if want and c["n"] not in want:
            continue
        noms = (c["nominees"] + [""] * 4)[:4]
        assert len(c["nominees"]) == 4
        k.check_text(c["category"], *noms)
        base = os.path.join(a.outdir, f'{c["n"]} Nominees {c["short"]}')
        png, mp4 = base + ".png", base + ".mp4"
        k.must_not_exist(png)
        if not a.png_only:
            k.must_not_exist(mp4)
        img(c["category"], noms).save(png)
        print("wrote", png)
        if a.png_only:
            continue
        k.encode((img(c["category"], noms, i + 40) for i in range(300)), 300, mp4)


if __name__ == "__main__":
    main()
