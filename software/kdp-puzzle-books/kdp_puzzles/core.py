"""Shared types, fonts, drawing helpers."""
from dataclasses import dataclass, field
import os
import reportlab
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONT = "Vera"
FONT_B = "Vera-Bold"
FONT_I = "Vera-Italic"
FONT_M = "Vera-Bold"   # no mono face ships with reportlab; cryptograms use bold Vera
_registered = False


def register_fonts():
    """Register Bitstream Vera (shipped with reportlab, free license, embeddable)."""
    global _registered
    if _registered:
        return
    d = os.path.join(os.path.dirname(reportlab.__file__), "fonts")
    for name, f in ((FONT, "Vera.ttf"), (FONT_B, "VeraBd.ttf"), (FONT_I, "VeraIt.ttf")):
        pdfmetrics.registerFont(TTFont(name, os.path.join(d, f)))
    _registered = True


class PuzzleGenerationError(Exception):
    pass


@dataclass
class Puzzle:
    kind: str
    level: str
    data: dict
    solution: dict = field(default_factory=dict)
    proof: str = ""          # how uniqueness/solvability was established
    verified: bool = False   # set True only after an independent verify() pass


GRAY = 0.78   # light gray for key highlights (grayscale of black ink only)
