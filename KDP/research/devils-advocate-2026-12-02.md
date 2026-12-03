# Devils advocate ruling: KDP automated logic-puzzle pipeline (kdp-director plan, 2026-12-02)

VERDICT: GO WITH CHANGES. Build the pipeline (cheap, reversible, all owned code). Change what gets published and how fast.

Sources read: `KDP\CLAUDE.md` (Zac reactivated KDP 2026-12-02), `KDP\Launch-Guide.md` (Aug 2026 comps, royalty table, trademark notes), my money-idea gate list. NOT retrieved this run: any live Amazon comp for mixed logic puzzle books, live KDP print-cost table, live KDP content-guideline text, USPTO search. Points below that rest on my own knowledge of KDP rules (as of mid 2026) are marked [verify]. kdp-director pulls those before Zac uploads.

## THE ONE THING

A generic "mixed logic puzzles, 96 to 110 pages" book from a brand-new account with zero reviews and no ad budget lands in the single most crowded corner of KDP (sudoku, word search, mazes). Quality does not rescue it, because nobody sees it. The existing comp table is for MATH MYSTERY books ($11.99 to $14.50), not puzzle books, so the $9.99+ price has no evidence behind it for this line at all.

Fix: every book names one buyer and one hook on the cover, and the pipeline's real edge (every puzzle solver-checked for one unique answer, difficulty graded by the techniques the solver needed) is the hook. Examples of the shape, not titles: large-print graded logic puzzles for adults, or a kids 8 to 10 maze and logic book. Not "mixed puzzles for everyone".

## HOLES, ranked

1. **Unknown sellability at $9.99+ (high).** No puzzle-book comp pulled. My read [verify]: big-publisher variety and large-print puzzle books sit around $6 to $10 with thousands of reviews; a $9.99 newcomer needs a reason. Fix: kdp-director pulls 10 live comps per target niche (price, pages, trim, BSR, reviews) before the price is set. If the niche's sellers sit under $9.99, pick a different niche or go 6x9 standard trim (cheaper print cost [verify]) rather than drop under the 60% royalty line.

2. **Three near-identical books from one generator, week one, new account (high).** Same layout, same puzzle types, different seeds is the pattern KDP's "disappointing content" and duplicate-content checks are built to catch [verify current guideline text]. Same content in 8.5x11 AND 6x9 is two titles with the same interior: duplicate. Fix: each book differs in audience, puzzle mix, layout and front matter, never just seed or difficulty. One trim per interior. Publish book 1 alone, wait until it is live and the proof copy is checked, then the next. KDP also caps new titles per day [verify current number]; a quiet start is safer than a burst.

3. **One wrong puzzle = a one-star review that kills a zero-review book (high).** Sudoku, kakuro, calcudoku and logic grids must each have exactly one solution. Fix: the pipeline solves every puzzle with a uniqueness check and builds the answer key from the solver, a test fails the build on any puzzle with 0 or 2+ solutions, and word search runs a bad-word filter on accidental strings.

4. **Trademark and copyright inside the puzzles (medium-high).** "KenKen" is a registered trademark: never in the title, subtitle, keywords or page headers; call it calcudoku or math squares. Cryptograms need source text: public-domain quotes only (author died long ago, pre-1930 publication), never modern quotes. Series name gets a USPTO search before use, same discipline as Math Case Files.

5. **AI disclosure (medium, easy to get right).** KDP asks whether text, images or translations are AI-generated [verify current form]. Firefly cover art is AI-generated: answer yes for images. Code-made puzzles are algorithmic, not a generative AI tool, but any intro text or kids' theme blurbs written by a model count as AI text unless a human rewrote them. Termination risk comes from answering no when it is yes, not from disclosing. Fix: a disclosure line in each book's upload sheet, filled before Zac sits down.

6. **Christmas is already gone (medium).** Upload Mon 12/7, review up to about 72 hours, live around 12/9 to 12/10 with no reviews and no rank. Gift sales before the delivery cutoff are close to zero. Puzzle books sell in January (new-year brain-training buying) [verify with comps' BSR history if available]. Fix: keep 12/7 as "files ready", drop it as a sales date, do not cut the proof copy to make it.

7. **No proof copy (medium).** Code-made interiors break on gutter, margin and bleed in ways the KDP previewer does not always show. Fix: order one proof of book 1 (costs print plus shipping, Zac's yes, exact cost read at checkout) and check it before books 2 and 3 go up.

8. **Covers (medium).** The thumbnail sells a puzzle book: a big readable title and puzzle type beats art. Firefly credit balance is unknown. Fix: the pipeline builds the full wrap cover PDF (spine width from page count) with a typographic template; Firefly art is optional background only. graphic-design owns the template.

9. **Kids line mixed into the same catalog (low-medium).** Kids books bring the children's content rules and different buyers. Fix: kids line is its own book, own audience on the cover, no adult content mixed in. Under the root rules, no data collection or anything beyond a printed book.

10. **Zac's time (medium).** Not budgeted anywhere in the plan. Unknown whether the KDP account, tax interview and bank are actually set up (the CLAUDE.md names an email, not a finished account). Fix: kdp-director writes a one-page upload sheet per book (every field prefilled, which file goes where) and states Zac's minutes per book; first check is whether the account exists and passed the tax interview, because that alone can take days.

11. **Royalty math line (low, check).** Launch Guide says the flat $2.84 band runs 24 to 110 pages for 8.5x11. My knowledge is that the flat band ends at 108 pages [verify]. A 110-page book could fall out of it. Fix: cap at 108 or recompute from the live table.

## Should Math Case Files have gone first?

It is the better product (differentiated, comps at $11.99 to $14.50 with sales, already paid for through Genten). But Genten's commercial-use terms are still unverified and it has never been run hands-on, so it cannot ship this week. The puzzle line going first is defensible as the pipeline and account warm-up, not as the money line. Do not let it eat Math Case Files: verify Genten's terms and run one hands-on session this month.

## WHAT IS WORKING (keep it)

- Owned code, no license question on the puzzles themselves.
- One account, Zac uploads by hand, agents never publish.
- Price floor at $9.99 to stay at the 60% royalty. Keep the floor; change the niche before the price.
- Listing copy through the writing room and slop gate.

## Minimum changes before Zac uploads

1. Live comps pulled for each target niche, price set from them.
2. Each book has one named buyer and the solver-graded hook; no two books share layout and mix; one trim per interior.
3. Uniqueness solver and answer-key-from-solver, enforced by tests.
4. No "KenKen" anywhere; public-domain cryptogram text only; series name USPTO-checked.
5. AI disclosure answered yes for Firefly images.
6. Book 1 alone first, proof copy checked, then books 2 and 3.
7. Account and tax interview status confirmed; upload sheet per book with Zac's minutes stated.
