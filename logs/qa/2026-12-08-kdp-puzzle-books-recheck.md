# QA recheck: KDP puzzle books. 2026-12-08, qa-director

Verdict: **FAIL**. Book 1 blocked (A, C), Book 2 blocked (B, C), Book 3 interior PASS WITH NOTES, its cover words blocked (C). Three small fixes. No benches. The work was not edited.

## Blockers still open
A. Book 1, Case 2, p7 still states its answer. Clue 2 "The one in the blue coat is Wilfred." Clue 3 "The Monday guest is the one in the blue coat." Question: who sheltered Monday. Cause: kdp_puzzles/logicgrid.py gives_away() line 307 tests two-clue chains only when closer=True. Breaks: the product promise that a case has to be worked out. Fix: run the two-clue chain test on every grid, not only Closers; rebuild; rescan all 60.
B. Book 2, p37 (Puzzle 44), row 2, columns 9 to 11 reads FCK left to right, a direction children are told to search. FCK is not in BLOCKLIST (wordlists.py). Same list also misses, in non-search directions: JAP upward p31 col 3 (rows 7 to 5), DIK p88, BUM diagonal p71, FU diagonals p54, p65, p71, p82. Breaks: Zac's standard for a children's book. Fix: add these, rebuild, rescan 8 directions.
C. Gate not shown for the back-cover words in make_covers.py (all three books). Breaks: "gates were not skipped". Several lines are new wording, not verbatim from the listing (for example "All 100 grids are big, and each gets a page to itself.", "No puzzle needs a guess"). The 12-08 log lines name in-book prose and listings only. Fix: writing room and marketing pass on those lines, logged by name.

## Earlier blockers
1. Answer printed in a clue: NOT FIXED for Book 1 (A). The other 59 Book 1 grids and all 20 Book 2 grids have no same-clue chain to the answer.
2. Gate not logged: PARTLY CLEARED. In-book prose and listings have one-line 12-08 entries in script-room.md and marketing-director.md. Both read "kdp-director order", the writing room one says "inline" and names no findings file, and neither department has its own ledger row, so I could not confirm who ran them. Back-cover words: open (C). make_covers.py was saved 07:55, after the 07:50 entries.
3. "New suspects": FIXED. Gone from listing, sheet, p3. "New clues" is true. Note: 7 repeat pairs have the identical cast; Cases 3/23 (Edith) and 9/49 (Florence) share question and answer.
4. Rude runs: NOT FIXED (B). SUCK and WTF are gone.

## Bat files (run on scratch copy, only the cd line repointed)
Bat 2 with no name: refuses with a clear message. Bat 1 empty input: writes nothing. Bat 1 with "Pat O'Brien & Co (QA)": 176 s, three PASS, 110/110/112 pages. Rebuild equals the real books page for page except page 1 (name), puzzle data identical, so A and B survive Zac's click. Explorer's PATH resolves python to Python312 ahead of the Store stub, and it imports reportlab, PIL and pymupdf. The runs were scripted through cmd, not a mouse double-click. Bat 2 with placeholder art: three one-page covers, 17.50 x 11.25 in, words, spine and barcode box placed correctly.
Real KDP, software and report files: SHA-256 identical before and after. No author.txt, art or cover.pdf in real folders.

## Sheet
Docx equals md both ways. Pages, prices, royalties (4.95, 3.15, 3.69) and click steps match. slop_check exit 0 (sheet, listing, back-cover words). No em dashes. File extensions are shown on this PC, so naming front-art.png will work.

## Notes (do not block)
- Case 9 p14 (clues 1 + 3) and Case 51 p82, a Hard case (clues 3 + 8), are answered by two clues combined. Real deductions, but thin; worth tightening in the same rebuild.
- Kids Puzzles 53, 72, 96, 101 (3 people) are answered by two clues; 72 and 96 are Closers. Normal elimination at this size, but thin for a Closer.
- Bat 1 prints "Done" even if a build fails (the sheet does say look for PASS). A name containing a double quote was not tested.
- Stale 12-02 docx still has a lock file (open in Word): close it.
- Still no contents page or answer-page pointers.

## Checked and OK
All listed words in the 10 word searches run only right or down, matching the how-to. 80 logic grids: printed clue count, names and polarity match the manifest; one solution each by my solver; stored answer correct. 24 sampled rebuilt pages look clean and sellable.

## Not verified
Test suite not run. Sudoku, mazes, cage math, futoshiki not re-solved (including the new no-guess check). KDP form, previewer, print proof, real Firefly art. Scratch: D:\WKP\scratch\kdp-qa2 (holds the test name and placeholder art, safe to delete).
