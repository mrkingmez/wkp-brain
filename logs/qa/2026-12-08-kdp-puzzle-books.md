# QA: KDP puzzle books (3), upload sheet, listing, helpers. 2026-12-08, qa-director

Verdict: **FAIL** (Book 1 blocked on 1, 2, 3; Book 2 on 1, 2, 4; Book 3 interior PASS WITH NOTES, gate item 2 applies to its cover words). No benches. No re-solve. The work was not edited.

## Blockers
1. One clue prints the answer to the question. Book 1: cases 3 (p8), 6 (p11), 22 (p27), 29 (p38), 30 (p40), 45 (p70), 47 (p74), 52 (p84), 58 (p96). Book 2: Closers puzzle 72 (p57, clue 5) and 120 (p91, clue 4). Example: "Who kicked the ball at 3:20?" with "4. Leo is the player who kicked at 3:20." Puzzle 48 (p40) does it in two clues (1 and 3). Script matched time and order wording only, so "at least 11". Fix: generator and verify() reject any clue or two-clue chain linking the question's value to the answer; rebuild.
2. Gate not logged. The script-room log has only the 12-02 single pass; nothing for the 12-07/08 text (12 new stories, new Closers, back-cover words in make_covers.py, listing changed 12-08). Fix: writing room and marketing pass, logged.
3. "New suspects" is not true. Listing, sheet description and Book 1 p3 say each story returns with new suspects. Cases 1, 21, 41 use the same four people; 2 and 42 the same; repeats share 3.6 people on average (script over all 60). Fix: rotate suspects, or cut the words in all three places.
4. Kids word search spells SUCK straight down (Book 2 p71, column 6, rows 8 to 11), a direction children are told to search. Also WTF on a reversed diagonal (p31, from row 9 column 9). Fix: block list on filler letters, all 8 directions.

Re-QA must run on the build made AFTER bat 1, since bat 1 overwrites the interiors Zac uploads.

## Notes (do not block)
5. Book 2 cover prompt shows a treehouse clubhouse and a fox; the book says "an old shed behind the school" (p3) and has no fox.
6. Sheet section 1 carries a paragraph of reasoning and feeling. Zac's rule 4: only what he acts on.
7. Cover maker wraps Book 1 title "Cozy Logic / Grid / Mysteries" (placeholder-art render).
8. No contents page; puzzle pages do not say where answers are; Book 2 answers are grouped by type.
9. Book 1 solved example reuses the Missing Teapot story of cases 19, 39, 59.
10. Books 1 and 3 share keyword "large print puzzle books for adults"; listing note says they should not compete.
11. The 12-02 docx Zac has open (and the old upload-sheet.md) is stale: all books "110 pages", old Photoshop cover steps. Close it, use the 12-03 sheet.
12. Book 2 claims no guessing; futoshiki.py checks one solution only, no deduction check seen. Not verified for those 10.

## Checked and OK
Pages 110/110/112. Titles, subtitles, series match across sheet, listing, title pages, configs, cover maker. Listing descriptions and keywords are in the sheet; docx holds every md line and table cell. Royalties 4.95, 3.15, 3.69 recomputed. Counts 24/18/18, 120 puzzles, 25x4. Spreads start on left pages. No text under 7 pt (lowest 7.4, Book 2 answers). slop_check exit 0 on sheet and listing. Name line of bat 1 tested on a scratch copy with ' ( & in the name. make_covers.make() ran on placeholder art into scratch.

## Not verified
Bats not run as delivered; KDP form, previewer, print proof; real Firefly art; most pages not rendered (about 35 viewed). Samples in D:\WKP\scratch\kdp-qa\qa
