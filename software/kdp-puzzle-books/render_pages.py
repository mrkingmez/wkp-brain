"""Render chosen PDF pages to PNG for a visual check.

    python render_pages.py <interior.pdf> <out folder> 1 5 30 [--dpi 80]
"""
import os
import sys

import pymupdf


def main(argv):
    dpi = 80
    if "--dpi" in argv:
        i = argv.index("--dpi")
        dpi = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    pdf, out, pages = argv[0], argv[1], [int(x) for x in argv[2:]]
    os.makedirs(out, exist_ok=True)
    doc = pymupdf.open(pdf)
    for p in pages:
        pix = doc[p - 1].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
        fn = os.path.join(out, f"page-{p:03d}.png")
        pix.save(fn)
        print(fn)


if __name__ == "__main__":
    main(sys.argv[1:])
