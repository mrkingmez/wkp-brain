# Internal notes, KDP Step By Step (updated 2026-12-08, kdp-director)
Not for Zac's sheet.

## Buyer's-eye pass 12-07/08: found and fixed
- Tin Whistle: the four logic grids of each case named different culprits and days. Now files 1 to 3 are separate side scenes and one Closer per case with fixed time and culprit.
- Thistle: 8 stories reused for 60 cases (adjacent duplicates). Now 20 stories, each three times, never back to back. 12 new stories.
- Thistle answer tables overlapped. Columns are sized from the words.
- "Large Print" with 14 pt clues: now 16 pt clues, 13 pt grid labels.
- Logic grids were never checked for no-guessing: generator and verify() now require deduction.
- Expert sudoku could need guessing: Expert is now solvable by box-line, pairs, triples, X-wing, XY-wing; no level needs a guess.
- Brass Key answer digits about 8 pt: now 12 answers per page, 112 pages (print cost 1.00 + 0.017 x 112 = 2.90 against 2.84 at 110; royalty about 6 cents lower).
- Empty Notes headings, "About 60", solved example without X marks, no worked example in the kids book, spelling mix, writing room fixes.
- New: make_covers.py and two .bat files. Cover text equals the KDP title, subtitle and series fields.

## Independent check
D:\WKP\scratch\kdp-qa\check.py reads only the printed PDFs (indep.py): every sudoku, logic grid, cage math, futoshiki solved from print and compared with the answer pages, mazes single path, word searches once each, page references, text overlap. Negative control (one given removed) was caught. Maze answer paths and word search answer shading were not compared.

## Amazon pages read 12-07 (help site)
- AI content (G200672390): disclose AI-generated text, images, translations even if edited; AI-assisted need not be. The form's option labels are not on that page.
- Print cost (G201834340): 24 to 110 pages fixed 2.84 large trim; above that 1.00 + 0.017 per page.
- Spine 0.002252 per page; spine text from 79 pages; 0.0625 in clear each side.
- Margins 24 to 150 pages: inside 0.375, outside 0.25. Minimum 7 pt.
- Title, subtitle, author, series on the cover must match the metadata (G201097560).
- Large print rule: NOT RETRIEVED (help page 404). The sheet does not tell Zac to tick any large print box.

## Not verified
Live KDP form wording; category picker names; 50-character keyword field; Firefly Image behavior with prompts written for Nano Banana; cover.pdf through the KDP previewer (tested with placeholder art only); no printed proof; the two .bat files were not double-clicked; difficulty was judged by solver methods, not timed with people.
Trademark: Brass Key LOW to MEDIUM, no attorney search (trademark-check-2026-12-02.md).
Royalties are arithmetic from the rate and print cost.

## qa-director, 2026-12-08 (logs/qa/2026-12-08-kdp-puzzle-books.md): FAIL, then fixed
Fixed after: clues that stated the answer (generator now rejects them), rude letter runs in word searches (block list extended), the "new suspects" claim, kids futoshiki and cage math no-guessing check, kids cover prompt matched to the shed, Book 1 cover title wrap, shared keyword between Books 1 and 3, name paragraph shortened. QA did not re-check these fixes; kdp-director rechecked from the printed pages.
Left as is: no contents page or answer-page pointers; Book 2 answers grouped by puzzle type; the solved example shares the teapot story title family with three cases. Writing room ran one pass, not two (these are not scripts).

## QA recheck 12-08 (logs/qa/2026-12-08-kdp-puzzle-books-recheck.md): fixes made, awaiting qa-director
Two-clue test now semantic and on every grid; broad block list with filler repair; repeated story+question+answer blocked; Hard clue cap 15 to 14 (a 15-clue list overflowed); name .bat stops with STOPPED on a failed build; back covers passed script-room (one Brass Key line changed) and marketing-director, each logged by them. Page counts and prices unchanged, sheet unchanged.

## QA third pass 12-08: item D fixed
LSD, SUC, SUK plus more drug, slur and body strings in EXTRA_BLOCK (filler letters only change). Book 2 rebuilt: 110 pages, only 5 word search grids differ.

## Large print, 12-08
Book 1 grid labels, level tag, story title, page numbers, how-to level list and solved example raised to 16 pt; Book 3 level tag and page numbers to 16 pt (digits 36 pt). Smallest Book 1 grid cell 22 pt. Still under 16: title page series line, copyright page, Notes headings, answer pages. 16 pt is common convention, not a retrieved KDP rule.
