"""KDP paperback numbers. Every value comes from KDP-SPECS.md (retrieved 2026-12-02 from kdp.amazon.com
help pages by kdp-director). Nothing here is guessed. Source key: MARG = Set Trim Size, Bleed, and
Margins; SUB = Paperback Submission Guidelines; COV = Paperback Cover Requirements; OPT = Print Options."""

TRIMS = {"8.5x11": (8.5, 11.0), "6x9": (6.0, 9.0)}        # inches (MARG)
BLEED = 0.125                                              # inches past trim (MARG, SUB)
MIN_PAGES = 24                                             # SUB
MAX_PAGES_BLACK_WHITE = {"6x9": 828, "8.5x11": 590}        # MARG
MIN_FONT_PT = 7.0                                          # SUB
MIN_DPI = 300                                              # SUB
OUTSIDE_MIN_NO_BLEED = 0.25                                # MARG
TOP_BOTTOM_MIN_NO_BLEED = 0.25                             # MARG
SPINE_PER_PAGE = {"white": 0.002252, "cream": 0.0025}      # black ink (COV)
SPINE_TEXT_MIN_PAGES = 79                                  # COV (Cover Creator needs 80)
BARCODE = {"suggested": (2.0, 1.2), "minimum": (1.4, 0.8), "clear_of_edges": 0.25}   # KDP barcode help
COVER_DPI = 300                                            # COV
PRINT_COST_LARGE_24_110 = 2.84                             # COST (8.5x11), informational
PRINT_COST_REGULAR_24_110 = 2.30                           # COST (6x9), informational

GUTTER_TABLE = [  # (max pages, inside margin inches)  MARG/SUB
    (150, 0.375), (300, 0.5), (500, 0.625), (700, 0.75), (828, 0.875),
]


def gutter(pages):
    for hi, g in GUTTER_TABLE:
        if pages <= hi:
            return g
    raise ValueError("page count above KDP maximum 828")


def check_page_count(pages, trim):
    if pages < MIN_PAGES:
        raise ValueError(f"{pages} pages is below the KDP minimum {MIN_PAGES}")
    if pages > MAX_PAGES_BLACK_WHITE[trim]:
        raise ValueError(f"{pages} pages is above the KDP maximum {MAX_PAGES_BLACK_WHITE[trim]} for {trim}")


def spine_width(pages, paper="white"):
    return round(pages * SPINE_PER_PAGE[paper], 4)
