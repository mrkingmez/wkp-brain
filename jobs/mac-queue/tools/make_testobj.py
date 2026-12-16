"""Plain test picture for the background removal job (same drawing as the PC test: red ellipse with a white edge and a yellow block on a noisy blue background, 256 by 256). Needs Pillow (in the ComfyUI venv).
usage: make_testobj.py OUT.png"""
import random, sys
from PIL import Image, ImageDraw
random.seed(3)
im = Image.new("RGB", (256, 256), (40, 90, 160))
d = ImageDraw.Draw(im)
for i in range(400):
    x, y = random.randint(0, 255), random.randint(0, 255)
    d.ellipse([x, y, x + 6, y + 6], fill=(random.randint(60, 200), random.randint(60, 200), random.randint(60, 200)))
d.ellipse([70, 50, 190, 170], fill=(220, 60, 40), outline=(255, 255, 255), width=4)
d.rectangle([100, 150, 160, 230], fill=(240, 200, 40))
im.save(sys.argv[1])
print("saved", sys.argv[1])
