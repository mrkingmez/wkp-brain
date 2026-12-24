# Draft 3 Editing Instructions, internal notes (fiction-director, 2026-12-23 to 24)

Not for Zac's paper copy. Read coverage, method, sources and open notes.

## Deliverable
- Zac docx: `D:\WKP Reports\Shattered Empire Draft 3\2026-12-23 - Shattered Empire Draft 3 Editing Instructions.docx`
- md source: `D:\WKP\Shattered-Empire\2026-12-23 - Shattered Empire Draft 3 Editing Instructions.md` (assembled from `third_draft\draft3_read\part1_breakdown.md`, `part2_choices.md`, `cards\cards_chNN.md`; rebuild with `md2docx.py`).
- Layout: Part 1 overall breakdown, Part 2 author choices, Part 3 chapter cards in the LOCKED ch_07 edit card layout (Zac 2026-12-23).
- 716 cards (137 Must, 222 Should, 357 Polish; one Ch 8 check card dropped after QA). `verify_cards.py` checked 1,219 FIND and QUOTE strings against the chapter text: 0 not found, 0 wrong paragraph.

## Zac's answered sheet
Copied unchanged to `D:\WKP\Shattered-Empire\2026-12-23 - Story Bible Answer Sheet (Zac answers).docx`. The blank original in `D:\WKP Reports\Story Bible Answer Sheet\` is untouched. Condensed reader packet: `third_draft\draft3_read\zac_canon_packet.md` (inline Start Here answers merged; "ZAC CORRECTED THESE" list on top).

## Which text was read
- Read: `D:\The Shaterred Empire Series\Edited folder_` chapter docx (LOCAL-PATHS, Zac-confirmed 2026-10-06 as current), extracted to `third_draft\draft3_read\numbered\ch_NN.txt` with [Pn] tags. File dates May to June 2026. Total 235,177 words.
- Not read as the source: `Manuscript Book 1 The Patient Dark\The Patient Dark - The Shattered Empire Book 1.docx` (Jul 8 2026, 235,736 words). It differs from the chapter files in about 816 paragraph blocks (mostly quote marks, paragraph splits, small wording), and has no "Chapter Thirty-Four" heading. Which copy is newer in Zac's editing is unclear. Google Drive (live copy per Shattered-Empire CLAUDE.md) was NOT reachable from this agent (N: not mounted, no Drive tool in this agent). Zac said he changed the Ch 25 relay, and the Edited folder copy still has it (Ch 25 P106), while Ch 30 P43 reads as if it were fixed. The docx tells him to skip any card whose FIND words are gone.

## Read coverage (continuity-reader through general-purpose and continuity-reader agents)
| Section | Chapters | Result |
|---|---|---|
| 1 | Prologue to Ch 8 | read whole, 88 findings |
| 2 | Ch 9 to 17 | read whole, 103 |
| 3 | Ch 18 to 26 | read whole, 97 |
| 4 | first run hit a usage limit and saved nothing; rerun as 4a (Ch 27 to 30) and 4b (Ch 31 to 34) | read whole, 45 + 68 |
| 5a, 5b | Ch 35 to 38, Ch 39 to 42 | read whole, 69 + 51 |
| 6a | Ch 43 to 45 | read whole before the usage limit stopped the agent after saving |
| 6b | Ch 46 to 48 | read whole, 68 |
| 7a, 7b | Ch 49 to 51, Ch 52 to Epilogue | read whole, 47 + 42, plus BOOK-END THREAD CHECK (190 threads) |
NOT READ: no chapter skipped, per every reader's report. Each chapter has a last-paragraph proof line in `secN_findings.md`. The canon files (Story Guide v2 and Draft 3, Annex, Voice Bible, Idioms, Aether) were grepped against findings, not read end to end, by design (too large to load per section). Ledger: `ledger_sec6a.md` plus `ledger_sec6b_additions.md`, `ledger_sec7a_additions.md`, `ledger_sec7b_additions.md`.

## Answers to the questions Zac skipped or called out
`third_draft\draft3_read\answers_from_book.md`: 108 entries, 136 S numbers, each AGREES, CONTRADICTS, SILENT, SETTLED ELSEWHERE or AUTHOR CHOICE with chapter, paragraph and quote. These feed the merged Bible. Not compiled: S164 to S169 sub-rows (answered inside the section findings). Full author choice list (17 items incl. the 50-plant list) in `author_choices.md`; Part 2 of the docx is the short form.

## Director rulings made in this job
- Accord third member is Moradaer as the page says every time (Zac's own "or the other one"). No cards. Packet line to update in the Bible.
- "No communication with the pass" = court, King or sending-stone contact. Team bracelet relays are fine (Zac ruled bracelets two-way).
- Drifting counts, length cuts and team cuts: never carded.
- Story fixes never carry replacement prose; card builders turned reader-offered rewording into CHANGE cards.

## Things Zac ruled out that ARE on his page (each has a Must fix card)
- Ch 53 P88 "The ring on it was the twin of Harmon's."
- Ch 21 P56 Ash: Dain is "outside the walls with the horses".
- Ch 52 P20 Riven "brother" line (Zac asked where it came from; it is in Ch 52, not Ch 48).
- Ch 42 P101 Keryn "no older than Weslin's age"; Ch 18 P26 "pen"; Ch 9 P43 "Mindstone"; Ch 53 P63 Nine as knights.

## Not verified
- Drive copy vs Edited folder copy (see above).
- The docx was not opened in Word by this agent; built with python-docx.
- Old 2,111 edit cards (`third_draft\edit_cards\`) were not merged; many normalized dialect, which Zac reversed. The new cards replace them as the working list.
- Story Guide lines flagged stale by readers (Talron "off the page" Draft 3 line 1548, S70.7 Korr voice, Ember Hill in Forgehallow, Mirelle "one line", "Bloody hell" guard) go into the Bible merge, not the book.

## Next
Merged Bible from Idioms, Master Character Annex, Master Voice Bible and Story Guide v2, with Zac's answers and `answers_from_book.md` folded in (TASKS row added).

## QA
qa-director 2026-12-24: PASS WITH NOTES. Fixed after QA: Part 2 items 1 and 7 no longer re-ask what Zac answered (team chooses; mindflayer), item 3 states he already calls them the Nine, Ch 8 sending-stone check card dropped (settled by the bracelet ruling), page numbers added, double bullet on checkboxes removed, "[EM DASH]" in LOCATION lines shown as "(dash)", "Zac's rule" wording fixed. Not rerun through QA after these fixes. Docx still not opened in Word.
