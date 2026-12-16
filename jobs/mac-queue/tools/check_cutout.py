"""Check the background removal result. usage: check_cutout.py CUTOUT.png
The cut-out PNG has an alpha channel. Object pixels (ellipse centre, block centre) should be opaque, background corners should be clear.
Prints the numbers and PASS or FAIL. Needs Pillow."""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGBA")
print("size", im.size)
a = im.getchannel("A")
pts = {"ellipse_centre": (130, 110), "block_centre": (130, 200), "corner_tl": (5, 5), "corner_br": (250, 250), "corner_tr": (250, 5)}
vals = {k: a.getpixel(v) for k, v in pts.items()}
print(vals)
ok = vals["ellipse_centre"] > 200 and vals["block_centre"] > 200 and vals["corner_tl"] < 60 and vals["corner_br"] < 60 and vals["corner_tr"] < 60
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
