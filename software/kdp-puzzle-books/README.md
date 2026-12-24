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
| Coloring Book 1, Adult Scripture and Peace (see Coloring book mode below) | `configs\scripture-peace.json` | `D:\WKP\KDP\books\scripture-peace\interior.pdf` | 84 |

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

## Coloring book mode (added 2026-12-16): Book 1, Adult Scripture and Peace

Same factory, new mode. Config `configs\scripture-peace.json` has `"mode": "coloring"`, so `build_book.py` makes a
coloring interior instead of puzzles. 84 pages, 8.5 x 11, no bleed: pages 1 to 4 are the title, copyright, how to use
and color test page, then 40 scenes. Each scene is on a right-hand (odd) page, 5, 7, ... 83, with a blank page behind it
(6, 8, ... 84). The builder checks the odd and even rule itself and refuses to build if it breaks. Print cost stays flat
up to 110 pages.

What you drop in, and where:

| What | Where | Notes |
|---|---|---|
| 40 scene pictures | `D:\WKP\KDP\books\scripture-peace\art\Scripture-01.png` to `Scripture-40.png` | Any size, 3:4 best. Black lines on white. No words in the picture |
| Cover picture | `D:\WKP\KDP\books\scripture-peace\art\Scripture-Cover.png` | Front cover art only. Title, subtitle, author, spine and back are typed by the tool |
| Verses | ONE source: fact-research's page plan, `D:\WKP\KDP\research\scripture-book1-page-plan-2026-12-16.md` (set in `verses_file`). The tool reads its table: 40 verses, WEB or KJV per row, cut verses get a closing period. Nothing to type. (`configs\scripture-peace\verses.json` is an old placeholder file, not used) |
| Front and back words | `configs\scripture-peace\COPY-DROP-IN.json` | How to use, color test page, copyright wording are the writing room's real text. Back cover lines are still PLACEHOLDER. FLAG: the copyright text names only the World English Bible, but 14 scenes use the King James Version, so the checker FAILS the real build until the copyright page names both |
| Title | `title` and `subtitle` in `configs\scripture-peace.json` | Still Waters is in as a stand-in until Zac picks one |
| Author name | `author.txt` (same as the puzzle books) | Never typed into the config |

Test it first with pretend pictures (nothing real is touched):

1. Open the Start menu, type `cmd`, press Enter.
2. `cd /d D:\WKP\software\kdp-puzzle-books`
3. `python make_placeholder_art.py D:\WKP\scratch\coloring-test\art`
4. `python build_book.py configs\scripture-peace.json --art D:\WKP\scratch\coloring-test\art --out D:\WKP\scratch\coloring-test\out --allow-placeholders`
5. `python make_coloring_cover.py configs\scripture-peace.json --art D:\WKP\scratch\coloring-test\art --out D:\WKP\scratch\coloring-test\out`

(Short version of the section at the end.) Build the real book once the 40 pictures and the cover picture are in the art folder and the two copy files hold real text:

1. Open the Start menu, type `cmd`, press Enter.
2. `cd /d D:\WKP\software\kdp-puzzle-books`
3. `python build_book.py configs\scripture-peace.json`
   It writes `D:\WKP\KDP\books\scripture-peace\interior.pdf` and `manifest.json`, then runs the checker. Only use a file that says PASS.
4. `python make_coloring_cover.py configs\scripture-peace.json` writes `cover.pdf` (full wrap, CMYK), `cover-preview.png` and the guide files in the same folder.
5. Check the finished interior any time (the build already ran it; this repeats it): `python coloring_validator.py D:\WKP\KDP\books\scripture-peace\interior.pdf`
6. Look at pages: `python render_pages.py D:\WKP\KDP\books\scripture-peace\interior.pdf D:\WKP\scratch\look 1 4 5 6 83`

What the tool does to each picture: lays it on white, shrinks or enlarges it (Lanczos, offline) to exactly the size it prints
at 300 dpi, fitted and centered in a 7.0 x 8.0 inch box (never cropped), turns every pixel pure black or pure white,
removes stray specks, and stores it as lossless gray (only the values 0 and 255). It prints a NOTE for each picture
with a problem: ink touching the picture edge, thin lines, big black areas, a small source that will look soft. It also
writes every picture's measurements (line weight, enlargement, specks removed) into `manifest.json`.

What the coloring checker (`coloring_validator.py`) tests: 84 pages and the odd and even rule; one picture per scene page,
gray only, lossless, two level, 300 dpi or more, inside the art box and the margins, no two pictures the same; blank backs
truly blank; fonts embedded, nothing under 7 pt, black ink only, no transparency; page numbers; each verse and reference
read back out of the PDF word for word; and no `PLACEHOLDER` text or missing author name. A missing `manifest.json` is a FAIL.
It also fails the build if a Bible translation used in the verses (WEB or KJV, 14 scenes are KJV) is not named on the copyright page (page 2). The old `validator.py` is for puzzle books only and still rejects pictures on purpose.

Choices Zac can change in the config: `blank_back` is `none` (default, as ordered: blank backs carry nothing, not even a
number), `number` (page number only) or `line` (number plus the small line in the copy file). `cover.spine_text` turns the
spine words off. `verse_size` and `min_verse_size` set the verse type size (14 down to 10 pt, never below 7).

Known limits (coloring mode, honest):

- The enlargement is Lanczos plus the threshold, not Real-ESRGAN. Real-ESRGAN is installed only as a ComfyUI model
  (`D:\AI Studio\models\upscale_models\RealESRGAN_x4plus.safetensors`), there is no command-line program, and it would
  invent texture that the threshold then keeps. For line art at 1500 px or more across, Lanczos is fine. A 500 px picture will look soft.
- "1 bit" is stored as 8 bit DeviceGray with only 0 and 255 in it, because reportlab turns a true 1 bit image into RGB. It prints as pure black ink.
- Blank backs are blank (and unnumbered) as ordered. KDP's guidelines list "excessive blank pages" as a failure cause (KDP-SPECS.md section 3), and 40 of the 84 pages are blank. Expect this to be fine for a single-sided coloring book (it is the normal format) but it is not tested against KDP's real checker. `blank_back: line` is the fallback.
- The color test page (page 4) is on the back of the how-to page (page 3), so marker bleed from a test lands on the how-to text. NOT FIXED on purpose: the page plan's fix (test page on page 84) puts the marker behind scene 40's picture, and a clean fix needs 86 pages (a blank closing page 85, test page 86), which changes the plan. Decision queued as KDP-2026-12-16-SW-01.
- No real printed proof has been checked. The art, verses and front-matter words are not in yet, so the real book has not been built.
- The tool does not check the pictures' subject, whether the art is AI-made (KDP wants AI-generated images disclosed), or Scripture translation rights.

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
- Coloring mode: `kdp_puzzles\coloring.py`, `coloring_validator.py`, `make_coloring_cover.py`, `make_placeholder_art.py`, `configs\scripture-peace.json` and `configs\scripture-peace\` (verses and copy drop-in), `tests\test_coloring.py`.
- `KDP-SPECS.md` every KDP number with the help-page URL it came from.
- `tests\` generator tests (independent brute-force uniqueness counters) and book, validator, cover tests.

## Author name and covers

- `author.txt` (one line) puts the author on all title pages and covers. The copyright line stays Warrior King Productions.
- `python make_covers.py` builds cover.pdf for each book that has front-art and back-art pictures.

## Build Scripture Book 1 for real (when Zac drops the pictures) - this is the one to follow

1. Put `Scripture-01.png` to `Scripture-40.png` and `Scripture-Cover.png` in `D:\WKP\KDP\books\scripture-peace\art\`.
2. Put the author name in `author.txt` (one line). Before this step, ask kdp-director to fix the copyright page copy (it must name both the WEB and the KJV) and to supply the back cover lines.
3. Open the Start menu, type `cmd`, press Enter.
4. `cd /d D:\WKP\software\kdp-puzzle-books`
5. `python build_book.py configs\scripture-peace.json` and then `python make_coloring_cover.py configs\scripture-peace.json`
6. Only use `interior.pdf` if the build prints PASS. It builds into `D:\WKP\KDP\books\scripture-peace\` and never touches the puzzle books' folders.
7. Read the NOTE lines the build prints: a PASS with notes about pictures touching the edge or soft lines means look at those pictures. The author-name error message refers to the file `D:\WKP\KDP\books\1 Put my name in the books.bat`. Until the copyright page names the King James Version, the build prints a FAIL on purpose.
8. Needs Python packages from `requirements.txt` (`pip install -r requirements.txt`, includes numpy and scipy). The config's art folder is a D: path, so on the Mac pass `--art <folder>`.

## Activity books (added 2026-12-23)

`python build_activity.py configs\activity\large-print-variety.json` (or `bible-activity.json`). Same checker as the
puzzle books. The config can carry its own word search themes, cryptogram lines and larger type sizes.
