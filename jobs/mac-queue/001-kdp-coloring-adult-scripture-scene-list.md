STATUS: SUPERSEDED 2026-12-16, done on PC, result at KDP\research\scripture-book1-page-plan-2026-12-16.md
# 001 KDP coloring book 1 (Adult Scripture and Peace): scene list and page plan

## Goal
Turn the draft scene list for Book 1 into a build-ready page plan: a final numbered list of 40 scenes, each with a verse reference, a one-line art brief, and a page number, plus the full front matter and page order. Text work only. This feeds a later step where art prompts are written and the book builder is built. Zac uploads the finished book to KDP himself, agents never.

## Inputs (read these, paths relative to ~/WKP)
- `KDP/reports/KDP-Coloring-Books.md` (plan, shared rules, Book 1 section)
- `KDP/reports/KDP-Coloring-Books-Scene-Lists.md` (internal notes, the draft 40 scenes with verse references, rules facts, gaps)

## Facts you must hold to (from those files)
- Trim 8.5 x 11, black ink, white paper, no bleed. Print cost $2.84 up to 110 pages. Target about 84 pages.
- 40 designs, one per right-hand (odd) page, with a blank page behind each (left, even). Single-sided feel, stops marker bleed-through.
- Front matter: title page, copyright page, how to use page, color test page. Then the 40 scene pages with blank backs. Work out the exact page count and which pages are odd or even so each scene falls on a right-hand page. Show the arithmetic. Say whether the total is odd or even and whether a closing blank or author note page is needed to keep the count clean.
- Art: clean black outlines only. No gray, no shading, no filled black areas, no words inside the art. The verse is typed below the art by the book builder, never drawn.
- Bible text: World English Bible (WEB) or King James only (public domain). Pick WEB as default unless a verse reads better in KJV, and say which per verse. NIV, ESV, NLT are not allowed.
- Wording: use "relaxing", "calm", "unwind". Never "treats", "anxiety", "PTSD", "therapy".
- Scenes are calm: water, pasture, sky, birds, flowers, paths. No faces of people. No licensed characters, no insignia.
- Title options and subtitle already in the plan: "Still Waters", "Quiet Morning", "Peace Be Still", subtitle "40 Calm Scenes With Bible Verses to Color and Unwind, Single-Sided Pages." Do not pick the title (Zac's call). Carry all three.
- Description line every book carries: "Best with colored pencils or light markers."

## Steps
1. Read both input files.
2. Check the draft 40 scenes: each reference is real, the scene fits the verse, no two scenes are near-twins (for example several sunrise, tree or path scenes). Fix or swap weak ones. If you swap, keep the total at exactly 40 and say what you changed and why.
3. Verse text. The draft references were typed from memory and are NOT VERIFIED. If you have free web access, fetch each verse from a public WEB text source (name the URL you used) and paste the WEB text. If you cannot retrieve it, write the reference only and mark the verse text NOT VERIFIED. Never write verse text from memory. Flag any verse whose WEB text is over about 30 words (long verses crowd the page) and propose a shorter verse reference or a clean sub-verse, with the exact words only if retrieved.
4. For each scene write a one-line art brief for later prompt writing: subject, composition (single clear focal point, large open shapes), what NOT to include (faces, text, fine hatching). Keep detail level adult-calm but outline-only; avoid tiny dense patterns that will not survive a 1-bit conversion at 300 dpi.
5. Balance check: count scenes by type (water, sky, animals, plants, paths, structures). Note any imbalance. Spread easy and detailed pages through the book rather than clustering.
6. Page plan table: page number, side (left or right), content (front matter item, scene N, or blank back). Cover is separate and not counted.
7. List open questions for Zac at the end (title pick, anything needing a call), no more than five.

## Output
Write `jobs/mac-queue/001-kdp-coloring-adult-scripture-scene-list-RESULT.md` with sections: Page count and arithmetic; Final 40-scene table (No., page, verse ref, WEB or KJV, verse text or NOT VERIFIED, art brief); Changes from the draft; Balance check; Full page plan; Not verified list; Open questions. Plain markdown, internal working file.

## Done when
The result file exists, has exactly 40 scenes, every verse is either retrieved with its source URL or marked NOT VERIFIED, the page arithmetic is shown, and the first line of this job file is changed to `STATUS: DONE <date>` with one line under it. Then commit and push per README.md.

## Do NOT
Generate any image, run ComfyUI, spend credits or money, sign up for anything, post or upload anything, write listing copy or marketing copy, edit the two input files, or touch anything outside `jobs/mac-queue/`.
