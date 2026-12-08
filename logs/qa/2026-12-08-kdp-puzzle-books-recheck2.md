# QA third pass: KDP puzzle books, rebuilt. 2026-12-08, qa-director

Verdict: **FAIL**, on one small item in Book 2. Books 1 and 3: PASS WITH NOTES. No benches. The work was not edited.

## Blocker
D. Book 2, p37 (Puzzle 44), column 7, rows 3 to 5 reads LSD downward, a direction children are told to search. Breaks: Zac's standard for a children's book (same bar as the last pass). Fix: add LSD, SUC and SUK to BLOCKLIST, rebuild Book 2 (23 s here), rescan all 10 grids in 8 directions.

## Blockers from the recheck
- A, answer given away: CLEARED. 80 grids solved from my own solver; no one or two clues fix any answer; one solution each; printed clues match the data.
- B, rude runs in word searches: the named runs are CLEARED (see D for a new one). FCK, JAP, DIK, BUM, FU gone. All 10 grids read from the final PDF, 8 directions. Listed words appear once, right or down only.
- C, back-cover gate: CLEARED. script-room and marketing-director each logged the 15 lines by name with their own ledger rows. The one proposed Brass Key line is in make_covers.py and in marketing's list. slop_check exit 0.

## Checked and OK
No identical puzzles in any book; no repeated story with the same question and answer. Hard cases max 14 clues; script found no overlapping text, off-margin text or lines through sentences in any of the three PDFs; all 24 Easy and 18 Hard clue pages viewed, none overflow. Five Closers viewed or checked, culprit matches closing line. Copied name bat rebuilt 110/110/112 pages, identical to the real books except page 1 (name). A forced build failure prints STOPPED. Covers with placeholder art: 17.50 x 11.25 in, new line fits. Real files hash unchanged; no author.txt, art or cover.pdf left in real folders. Sheet docx untouched since the last pass, page counts still match.

## Notes (do not block)
1. Book 2 p82, row 7 reads TENNISSUCW left to right ("tennis suc..."); SUC and SUK also sit on diagonals (p20, p37). Covered by the fix for D.
1a. Word searches 60 (p48) and 68 (p54) share 5 words; so do 108 (p82) and 116 (p88). Each pair is in the same case.
2. Book 1 has 5 repeat pairs with the identical four people (1/41, 3/23, 9/29, 15/35, 18/38).
3. No contents page or answer-page pointers.
4. Stale 12-02 docx still has a lock file: close it in Word.

## Not verified
"Large Print" (Book 1 and 3 titles, back-cover line) against KDP's large print rule: rule not retrieved. Smallest text in both is 9 pt per the validator. Test suite not run by me. Sudoku, mazes, cage math, futoshiki not re-solved. Mouse double-click (run through cmd). KDP form, previewer, print proof, real Firefly art. Scratch D:\WKP\scratch\kdp-qa3 holds test names and placeholder art.

## Narrow check after the Book 2 rebuild (D)
FINAL: all three books PASS WITH NOTES. D CLEARED. All 10 word searches rescanned in 8 directions from the final PDF; every row and column of all 10 read; listed words appear once, right or down. Only leftovers are chance letter pairs and BRA on non-search directions (backward, upward, diagonal). Book 2 is 110 pages, 120 puzzles; only word searches 12, 20, 36, 44, 108 changed (pages 14, 20, 31, 37, 82, answers 107, 109; page 1 differs only by my test name). Books 1 and 3 files hash unchanged. Changed code: wordlists.py, wordsearch.py. Validator PASS. Notes 1a to 4 and Not verified still stand; note 1 is resolved.

## Narrow check after the 16 pt rebuild of Books 1 and 3
PASS WITH NOTES, all three books. Book 1 110 pages, Book 3 112, numbered puzzles and their page numbers unchanged. Smallest solving text 16 pt in both (only "Notes" labels at 13 pt in Book 1; series line 14 pt, copyright page 10 pt, answer pages 9 to 12 pt). No overlapping, off-page or struck-through text found by script; sample pages viewed incl. how-to, solved example (re-solved by hand, correct), Easy, longest Hard, a Medium grid, answers. Fresh builds from current code render identically to all three real books; Book 2 word search rescan unchanged. Note: on Book 1 Easy pages the page number sits about 6 pt (under 0.1 in) below the grid, no overlap but crowded; check it on the printed proof or shrink those grids slightly.
