# QA: Math Mystery Case Files (code plus documents), 2026-11-27
Product: D:\WKP\software\math-mystery-game\ , delivery doc D:\WKP Reports\Math Mystery Game\2026-11-27 - Math Mystery Game.docx
Checked by qa-director (single pass, benches not spawned). Nothing edited, published or spent.

## Verdict: PASS WITH NOTES
No code or math blocker. One gate gap (N1) and one ambiguous clue (N2) should be closed before Zac pastes anything to itch.

## Results by check
1. Tests and build: `node --test tests/` real output: tests 53, pass 53, fail 0, cancelled 0, skipped 0, duration 231.6 ms. `node build.mjs` wrote demo (68984 bytes, 1 case) and full (79922 bytes, 3 cases). MD5 of dist html before and after rebuild identical (demo 312caa6f..., full 98b7fc91...). Both itch zips hold one file, index.html, byte-identical to the dist html (MD5 match). PASS.
2. Playtest: `node tools\playtest.mjs dist\math-mystery-full.html D:\WKP\scratch\qa-mm-shots\mobile mobile` and `...\desktop desktop`: PLAYTEST PASS both, tamper step ok (no script run, board still opens), 0 network requests, no console errors, no sideways scroll on all 3 boards. Looked at 4 screenshots myself (mobile clue sheet, mobile case 1 all-clues board, desktop case 3 start board, mobile case 2 win). Layout clean, keypad large, CLEARED stamps readable, win screen reads well. Reason sentence now reads "The evidence needs boot size to be more than 6" (tester P3 fixed). S1 and S8 fixes confirmed by the playtest tamper step (not re-probed by hand). PASS.
3. Math, all 15 clues hand-checked (stated problem gives stored answer, and the rule against suspect facts):
 - Case 1: 48/8=6, 5x6=30, 28+17=45, 100-88=12, 5x4=20. Clears Mabel(boot 6), Orrin(band 32), Dee(seen 30), Priya(boot 12), Jo(band 19). Walt (10, 27, 50) fits every rule. Grade 3 fit good.
 - Case 2: 245/7=35 (hint 7x30=210 plus 35 correct), square perimeter 60 gives side 15, 6:25 to 7:55 is 90 min, (24+3)/3=9, 365 div 8 =45 (8x45=360, 5 left). Clears Marlo(key 30), Tilda(slip 18), Bram(tide 75), Sunny(slip 9), Hollis(key 50). Ned (40, 12, 95) fits. Grade 4 fit good.
 - Case 3: 2+5x2=12, 25 x 3/5=15, 4.50x4+12=30, pattern next 4, 5x4x2=40. Clears Abel(seat 12), Ines(ticket 16.5), Tobias(left 25), Clem(car 4), Gil(seat 41). Nora (24, 12.5, 40, car 6) fits. Every suspect is cleared by exactly one clue.
4. Evidence logic: each tag sentence matches its rule operator (gt, lt, gte, lte, ne), each cleared suspect shows the rule and their own number ("needs ... more than 6. Mabel has 6. Cleared."). Reads sensibly to a child. PASS.
5. Docx claims: see below. PASS WITH NOTES.
6. README known limits: all true (number-only answers, no sound, separate saves, Edge headless only, math not teacher-reviewed). Rebuild and 53 tests statements true. PASS.

## Docx claims trace
- 53 tests: true (run today). Wrong answer 5, hints 15 then 25, wrong accusation 40: match src\engine.js SCORE and the tests.
- $2.31 net: 3.00 minus 10% (0.30) minus 2.9% (0.087) minus 0.30 = 2.313. Fee inputs (10% default, 2.9% + $0.30, $5 payout minimum, 7 days, $2 recommended minimum) trace to research\app-ideas-2026-11-27.md lines 9 and 21, source itch payments docs; the doc itself says "not re-checked today" and labels them estimates. First payout needs 3 sales: 2 x 2.31 = 4.62 is under $5, 3 x 2.31 = 6.93. Correct. I did not re-fetch the itch page (NOT RE-CHECKED by me either).
- Untested itch behaviours are labeled unconfirmed (paid-page browser play, test purchase, button labels, phone play from itch). Good.
- No em or en dashes in docx text (count 0 each). slop_check.py on itch-page-copy.md exit 0 (mechanical only).
- Docx itch section matches itch-page-copy.md (title, tagline, description, how to play, pack list, privacy, genre, 10 tags). Screenshots named in the steps exist.
- Nothing says published; the first line says nothing published or uploaded.
- Docx holds the four requested parts; the "Tested so far" and "Good to know" paragraphs inside section 1 are extra but honest and short.
- Not checked: docx page layout and print look (text extracted only, not rendered). Section 2 paste blocks extract as run-together text in my parser, possibly line breaks lost by my extraction; open once in Word.

## Notes (none block showing Zac)
N1 GATE GAP, fix before paste: no marketing-director pass is logged for the itch page copy. logs\script-room.md line 31 shows two writing room passes (self-run, benches not spawned) and a slop run, but I found no marketing-director or devils-advocate entry for this product in logs\. Root CLAUDE.md gate 1 requires marketing before social, and the itch page is public copy. A strict reading makes this a FAIL on the gates line; I rate it a note because nothing is public and the doc tells Zac the judgment read is his. Jarvis should order marketing-director (and devils-advocate on the product if the research file's idea gate was not run) before Zac uploads. Also script-room line 31 says the slop rerun was "owed"; I ran it today, exit 0.
N2 AMBIGUOUS WORDING: cases\case-3-train.json clue c3 "Booklets cost $4.50 each. Clementine buys 4 booklets and one map for $12." Can be read as all of it costing $12 (then 4 x 4.50 = 18 exceeds it, nonsense). Stored answer 30 assumes the map is $12. Fix: "and one map that costs $12". A grade-5 child with a fair reading loses 5 points.
N3 Names in problems: case 1 c1 "Farmer Pike" shares a surname with suspect Orrin Pike, and c3 (Dee) and c5 (Mabel) put suspects inside the math, which a child may read as a clue. Rename the problem people or accept.
N4 Grade fit: case 3 c1 (2+5x2) and c4 (pattern drops by 4) sit closer to grade 3 to 4. Volume and fractions carry grade 5. Acceptable.
N5 ZAC RULE, art: memory\feedback-code-made-art.md says drawn-in-code artwork looked amateur and public graphics need real image-model art. The suspect portraits are code-drawn SVG, and the docx tells Zac to upload screenshots of them and the copy calls the art "original". They look clean and consistent in screenshots, but this is the case the rule covers. DECISION QUEUED MMG-2026-11-27-01 in logs\DECISIONS.md.
N6 Tester notes P1, P2, P4, P5 (accuse button at last suspect, typed answer dropped on close, clues below suspects on phone, best score vs "New case") still stand as the tester left them; I did not recheck them. No LICENSE line (S6) still open.
N7 Not tested by anyone: real phone, Safari, Firefox, opening from Messenger or a Drive preview, teacher read of the math. README and docx both say so.
