# KDP-SPECS.md - paperback specs for puzzle books (8.5x11 and 6x9)

Retrieved 2026-12-02 by kdp-director from KDP help pages (public, no sign-in). Value + URL for every fact. Derived numbers (marked DERIVED) are my arithmetic from the retrieved values, not KDP text.
URL key: SUB = https://kdp.amazon.com/en_US/help/topic/G201857950 (Paperback Submission Guidelines) | MARG = https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 (Set Trim Size, Bleed, and Margins) | OPT = https://kdp.amazon.com/en_US/help/topic/G201834180 (Print Options) | COV = https://kdp.amazon.com/en_US/help/topic/G201953020 (Paperback Cover Requirements) | COST = https://kdp.amazon.com/en_US/help/topic/G201834340 (Paperback Printing Cost) | ROY = https://kdp.amazon.com/en_US/help/topic/G201834330 (Paperback Royalty)

## 1. Page sizes (MARG, 2026-12-02)
| Trim | No-bleed PDF page | Bleed PDF page | Points no-bleed | Points bleed (DERIVED, 72 pt/in) |
|---|---|---|---|---|
| 8.5 x 11 | 8.5 x 11 in | 8.625 x 11.25 in | 612 x 792 | 621 x 810 |
| 6 x 9 | 6 x 9 in | 6.125 x 9.25 in | 432 x 648 | 441 x 666 |
Bleed = 0.125 in past trim on top, bottom and OUTSIDE edge only (so width +0.125, height +0.25). SUB says the same: "PDF 0.25 in taller and 0.125 in wider than trim."
Large-trim rule (OPT): "large" = wider than 6.12 in or taller than 9 in. So 8.5x11 is LARGE, 6x9 is REGULAR.

## 2. Margins (MARG and SUB, identical tables, 2026-12-02)
| Page count | Inside (gutter) | Outside, no bleed | Outside, with bleed |
|---|---|---|---|
| 24-150 | 0.375 in | at least 0.25 in | at least 0.375 in |
| 151-300 | 0.5 in | at least 0.25 in | at least 0.375 in |
| 301-500 | 0.625 in | at least 0.25 in | at least 0.375 in |
| 501-700 | 0.75 in | at least 0.25 in | at least 0.375 in |
| 701-828 | 0.875 in | at least 0.25 in | at least 0.375 in |
Top and bottom: minimum 0.25 in no bleed, 0.375 in with bleed (MARG states one minimum, no per-bracket values). "Safe zone": the word is NOT on the page; the equivalent is the margin minimums above (SUB also: content not meant to be trimmed stays 0.25 in from the cover outside edge). Minimum font size 7 pt (SUB).

## 3. Page count and page rules (SUB, OPT, MARG)
| Item | Value |
|---|---|
| Minimum | 24 pages (SUB) |
| Maximum, 6x9 black ink white paper | 828 (MARG) |
| Maximum, 8.5x11 black ink white paper | 590 (MARG) |
| Standard color on 6x9 | 72-600 (SUB example) |
| Multiples | No multiple required; KDP rounds UP to an even number if needed (SUB). Pages must be sequentially numbered, evens on left, odds on right |
| Blank pages | No count rule given; "excessive blank pages and missing pages" listed as a failure cause (SUB) |
| Page numbers | Optional wording not stated; if used: sequential, roman numerals allowed for front matter (SUB) |

## 4. Cover (COV, SUB, BARCODE page https://kdp.amazon.com/en_US/help/topic/G5HDYGP4BXLX4RUW, 2026-12-02)
| Item | Value |
|---|---|
| Spine, black ink white paper | page count x 0.002252 in (COV) |
| Spine, black ink cream paper | page count x 0.0025 in |
| Spine, premium color | page count x 0.002347 in |
| Spine, standard color | page count x 0.002252 in |
| Full cover width | bleed + back width + spine + front width + bleed (COV) |
| Full cover height | bleed + trim height + bleed |
| Bleed | 0.125 in (SUB: bottom bleed cannot exceed 0.125) |
| Example 8.5x11, 100 pages, white (DERIVED) | spine 0.2252; 17.4752 x 11.25 in |
| Example 6x9, 100 pages, white (DERIVED) | spine 0.2252; 12.4752 x 9.25 in |
| Barcode | Optional on upload; KDP adds one if absent. Suggested 2 x 1.2 in, minimum 1.4 x 0.8 in, at least 0.25 in from spine and trim, white background, no art or text in the spot |
| Free ISBN barcode | KDP places barcode automatically when no barcode supplied (BARCODE page) |
| Spine text | minimum 79 pages (Cover Creator and Cover Studio need 80) (COV) |
| Cover PDF | one PDF back+spine+front; 300 dpi minimum; CMYK, flattened, fonts embedded, no crop marks, no security or encryption; over 650 MB will not convert, 40 MB or less recommended (COV) |
| Cover calculator | https://kdp.amazon.com/cover-calculator loads, but gives results only after a form submit; NOT RETRIEVED as a result page. Used COV formulas instead. Calculator inputs: trim width 4-8.5, height 6-11.69 |

## 5. Interior PDF (SUB, 2026-12-02)
| Item | Value |
|---|---|
| Fonts | Embed all fonts |
| Transparency | Flatten all transparent objects and layers |
| PDF/X | NOT mentioned on the page; not required per KDP text |
| File size | Max 650 MB |
| Image resolution | 300 dpi minimum; 600 dpi max recommended |

## 6. Printing cost, US, black ink, white or cream paper (COST, 2026-12-02)
| Pages | Regular trim (6x9) | Large trim (8.5x11) |
|---|---|---|
| 24-110 | $2.30 fixed, no per-page | $2.84 fixed, no per-page |
| 110-828 | $1.00 + $0.012/page | $1.00 + $0.017/page |
The page lists 110 in both brackets (ambiguous boundary; treat 111+ as per-page, test at 110 in the calculator). KDP worked example: 300 pages regular = $4.60.
Answer on old claim: $2.84 for 24-110 pages is STILL TRUE, but only for LARGE trim (8.5x11). 6x9 is $2.30.
Royalty (ROY): (rate x list price) - printing cost. Rate 60% at list $9.99 or more on Amazon.com, 50% at $9.98 or less. Expanded Distribution 40%. Minimum list price = printing cost / 0.60 (COST).
DERIVED: 8.5x11, 100 pages: min list $2.84/0.60 = $4.74; at $9.99 royalty = 0.6 x 9.99 - 2.84 = $3.15. 6x9, 100 pages at $9.99 = $3.69. 8.5x11, 200 pages: cost 1.00 + 3.40 = $4.40.

## 7. ISBN, low-content, AI disclosure
| Item | Value and URL |
|---|---|
| Free KDP ISBN | Paperback and hardcover only; registered to Bowker with imprint "Independently published"; Bookshelf > ellipsis > content editor > ISBN > Get free KDP ISBN > Assign. https://kdp.amazon.com/en_US/help/topic/GTJ8LBXL6Z4WV5QX. Cannot be changed after publish (unpublish and republish) per https://kdp.amazon.com/en_US/help/topic/GGE5T76TWKA85DJM. KDP-use-only wording came from search snippet, not page text: treat as UNVERIFIED |
| Puzzle books | Listed "Not Generally Low-Content" (same as coloring books); do NOT tick the Low-content box for puzzle books (box ticked wrongly = rejection). Low-content books get no free ISBN, no series. https://kdp.amazon.com/en_US/help/topic/GGE5T76TWKA85DJM |
| Series | Puzzle books can be a series (only low-content/public domain barred). https://kdp.amazon.com/en_US/help/topic/G201097560 |
| AI disclosure | Must tell KDP when publishing or republishing with AI-generated text, images or translations, including cover and interior images and artwork, "even if you applied substantial edits." AI-assisted (you made it, AI edited or brainstormed) need not be disclosed. You must verify IP compliance. https://kdp.amazon.com/en_US/help/topic/G200672390 |
| Code-generated puzzles | NOT ADDRESSED on any page retrieved. A script that makes grids from rules is not text or images "created by an AI-based tool" on a plain reading, but any AI-written story, blurb, clues text or AI-made art IS AI-generated and must be disclosed. Ruling is a judgment call: flag to Zac; when unsure disclose |
| Title rules | Title only as on cover; no repeated generic keywords; title + subtitle under 200 characters (G201097560) |

## 8. Categories and keywords
| Item | Value and URL |
|---|---|
| Categories | Up to 3, chosen at book creation; changes take up to 72 h; must match content. https://kdp.amazon.com/help?topicId=A200PDGPEIQX41 |
| Browse path for puzzle books | NOT RETRIEVED: KDP help lists no path. Other route: the page says to use each Amazon store's Categories nav; live Amazon browsing not done this job |
| Keywords | Up to 7 fields. https://kdp.amazon.com/en_US/help/topic/G201298500 |
| 50 characters each | NOT RETRIEVED: no KDP help page states a number (pages G201298500, G201743260, G201097560 all silent; they say watch the field's character limit). Check the live field in the book editor |
