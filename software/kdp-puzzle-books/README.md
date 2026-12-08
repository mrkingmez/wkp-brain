# KDP puzzle books: the book factory

Makes print-ready paperback interiors for Amazon KDP puzzle books, one command per book, and a cover
wrap guide sized for each book. Free, offline, open-source Python only (reportlab, pymupdf, pytest).
Nothing here uploads, publishes or spends anything.

## What it makes

| Book | Config | Output | Pages |
|---|---|---|---|
| Book 1, Thistle and Quill (cozy mystery logic grids, adults, large print) | `configs\thistle-and-quill.json` | `D:\WKP\KDP\books\thistle-and-quill\interior.pdf` | 110 |
| Book 2, Tin Whistle (kids 8 to 12, mixed puzzles in five story cases) | `configs\tin-whistle.json` | `D:\WKP\KDP\books\tin-whistle\interior.pdf` | 110 |
| Book 3, Brass Key (extra large print sudoku, one per page) | `configs\brass-key.json` | `D:\WKP\KDP\books\brass-key\interior.pdf` | 110 |

Each book folder also gets `manifest.json` (every puzzle, its page, its answer page, and its full data),
`cover-guide.pdf`, `cover-guide.png` (300 dpi canvas) and `cover-size.json`.

## How to run it (every step)

1. Open the Start menu, type `cmd`, press Enter.
2. Type `cd /d D:\WKP\software\kdp-puzzle-books` and press Enter.
3. Build a book: `python build_book.py configs\thistle-and-quill.json` and press Enter.
   It prints the page count, then `PASS` or `FAIL` from the validator. Only use a book that says PASS.
4. Make its cover guide: `python cover_template.py --manifest D:\WKP\KDP\books\thistle-and-quill\manifest.json`
5. Repeat steps 3 and 4 with `tin-whistle` and `brass-key`.
6. Check any PDF again at any time: `python validator.py D:\WKP\KDP\books\brass-key\interior.pdf`
7. Look at pages as pictures: `python render_pages.py D:\WKP\KDP\books\brass-key\interior.pdf D:\WKP\scratch\look 1 4 104`
8. Run the tests: `python -m pytest -q` (slow puzzle levels the books do not use: `python -m pytest -q -m slow`).

The same config and seed always build the same book, byte for byte. WARNING: without --out the build replaces the delivered files in D:\WKP\KDP\books\. Use --out D:\WKP\scratch\... to experiment. Change `seed` for a fresh set of puzzles.

## How a puzzle gets into a book

1. A generator makes the puzzle (sudoku, logic grid, maze, word search, cage math, futoshiki, and also
   cryptogram, kakuro, nonogram, which no book uses yet).
2. Its solver proves there is exactly ONE solution (exhaustive search that stops at two). A puzzle with
   zero or two-plus solutions is thrown away and a new one is made.
3. A second check, `verify()`, runs again before the puzzle is accepted, and the validator runs it a third
   time on the finished book from `manifest.json`.
4. The answer key is drawn from the solver's solution, never typed by hand.

## What the validator checks

Page count (KDP 24 to 590 for 8.5x11) and matches the plan; page size equals the 8.5 x 11 trim (no bleed);
every mark on every page inside the KDP minimum margins (inside 0.375 in up to 150 pages, outside, top and
bottom 0.25 in), mirrored for left and right pages; every font embedded; no text under 7 pt; black ink only
(gray values, no color, no images, no transparency); not encrypted; every page after page 1 numbered;
every puzzle's label on its page and on a later answer page; every puzzle re-verified.

## Layout choices

- No-bleed interior: nothing prints to the page edge, so choose "No bleed" at upload.
- Margins used: inside 0.75 in, outside, top and bottom 0.5 in (more than the KDP minimums, so grids stay
  clear of the spine).
- Font: Bitstream Vera (ships with reportlab, free license that allows embedding), subset-embedded.
- Book 1 Medium and Hard cases are two-page spreads: clues on the left page, a big grid with notes lines on
  the right. A spread always opens on a left (even) page.

## Known limits (honest)

- PDF/X is not produced: KDP does not ask for it (KDP-SPECS.md section 5). The files are PDF 1.3,
  grayscale, fonts embedded, no transparency.
- Kakuro Hard and Expert and Logic Grid Expert take minutes per puzzle; no book uses them.
- Answer keys in Book 3 are 12 to a page. The puzzles themselves are very large.
- "Expert" sudoku needs the longer patterns (triples, X-wing, XY-wing) but never a guess. Logic grids are also rejected if they need a guess.
- In-book prose (stories, how-to text) was drafted by software-director and passed once through the
  writing room. Treat it as AI-generated text for the KDP content question unless Zac rewrites it.
- No real printed proof has been checked yet.

## Licenses

reportlab BSD. pymupdf AGPL 3.0: fine for this local tool; if the tool itself is ever sold, shared with a client or put on a website, release its source under AGPL or buy the Artifex license. Bitstream Vera allows embedding in sold books; its notice line is on every copyright page.

## Files

- `kdp_puzzles\` generators and solvers, `book.py` (planning and layout), `themes.py` (logic grid stories),
  `specs.py` (KDP numbers with sources), `registry.py` (names and levels).
- `build_book.py`, `validator.py`, `cover_template.py`, `render_pages.py`.
- `KDP-SPECS.md` every KDP number with the help-page URL it came from.
- `tests\` generator tests (independent brute-force uniqueness counters) and book, validator, cover tests.

## Author name and covers

- `author.txt` (one line) puts the author on all title pages and covers. The copyright line stays Warrior King Productions.
- `python make_covers.py` builds cover.pdf for each book that has front-art and back-art pictures.
