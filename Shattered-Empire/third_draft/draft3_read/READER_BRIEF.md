# Draft 3 full read, reader brief (2026-12-23)

You are working as `continuity-reader`. FIRST read your spec in full: `D:\WKP\.claude\agents\continuity-reader.md`. Its comprehension rule is the whole point of this job. Then read this brief, then `zac_canon_packet.md` (this folder) in full.

## Why
Zac's Story Bible answer sheet (built 2026-11-21) asked him dozens of things the book spells out, and repeated "facts" no chapter says. He answered angrily ("did you read the book"). This read fixes that: every chapter read word for word, every finding and answer with a quote.

## Inputs (all in `D:\WKP\Shattered-Empire\third_draft\draft3_read\`)
- `numbered\ch_NN.txt` the chapter text (ch_00 Prologue, ch_99 Epilogue). Each paragraph starts with `[Pn]`, the paragraph number counting text paragraphs only. Cite as `Ch 7 P12`. These come from `D:\The Shaterred Empire Series\Edited folder_` (current chapters per LOCAL-PATHS). Do not open the .docx files.
- `zac_canon_packet.md` Zac's answered sheet, condensed. TOP SECTION "ZAC CORRECTED THESE" is absolute. His answers beat every other doc.
- `blank_questions.txt` the questions Zac left blank. Many are already settled by his Section 3 answers (S1 to S13) in the packet, check those first.
- `canon\*.txt` the Bible: story_guide_v2, annex, voice_bible, idioms, aether (plus story_guide_draft3, which holds his Oct 21 rulings). Do NOT read these end to end, they are too big. Grep them when a chapter fact needs checking against canon. Zac's packet wins over them.
- `ledger_sec{N-1}.md` the running ledger from the section before yours (none for section 1). Read it in full before your first chapter.

## How to read (no exceptions)
1. Read each chapter file with the Read tool, whole, in order. Large chapters may need two Read calls (use offset), read both before writing anything about that chapter. Never use Grep to replace reading. Grep only afterwards to cross-check.
2. After each chapter, copy its LAST paragraph's first 12 words exactly, as proof.
3. Update the ledger (who enters and leaves, who learns what and from whom, objects and where they are, wounds, names and spellings at first use, places, days and bells, open threads, threads closed).
4. Log findings, each with chapter, paragraph, a quoted line copied character for character, what is wrong, why, severity (Must fix, Should fix, Polish) and type (CANON, CONTINUITY, PRESENCE, KNOWLEDGE, NAME, MECHANICS, LEFTOVER (editing notes or pasted instructions left in the text), ZAC RULING (a fix his new answers require), DIALECT).
5. Answer any blank question or any S-question your chapters settle, with quote.

## What to look for, beyond normal continuity
- Places where Zac's new rulings in the packet require a change on the page (examples: no communication with the pass, they go in blind, per S29; Garkins thread per S22 with his name raised in Ch 1 when replacements for Harmon are discussed; the Ch 16 survivors include Garkins ambush survivors and some from the replacement caravan per S24 and S25; Ch 17 ten survivors were Garkins's people per S28; Lysara to Lysana; Aurelia's eyes pale violet; Keryn 17; Weslin a fourteen year old fat boy; contractions put back where a speaker normally uses them; phonetic spelling now ON for Ash (New York or New Jersey dockworker), Neavin (ye and yer allowed), low-class Aldorian; Riven gets a light Aldorian slip when tired or scared; Stormhold is the great hall, Stormhaven the city; the Nine were dragons; the Accord is Opindale, Aldoria and Morlin, renewed every 10 years with a 10 day feast in a rotating capital).
- Old canon or old cards that Zac has now overruled. Flag the old guide line, not the book, when the book already matches Zac.
- Leftovers from earlier AI editing passes pasted into the prose (example seen in Ch 2, a line reading like `Then keep the full second descrip...`). These are Must fix.
- Missing or stray quote marks, doubled words, wrong names against the locked spellings.
- Do NOT flag counts of survivors or enemies that drift (drift is on purpose), length, or anything that cuts a team member. Do NOT propose cutting scenes for length (Zac: "it is as long as it needs to be").

## Save as you go (added after a run hit a usage limit and lost everything)
Append each chapter's block to your findings file as soon as that chapter is done, before reading the next one.

## Output, write it to this folder
1. `sec{N}_findings.md` per chapter: proof line, findings list, answers with quotes.
2. `ledger_sec{N}.md` the FULL running ledger carried forward (previous plus yours), so the next reader can start from it alone.
3. At the end of sec{N}_findings.md: QUESTIONS THE TEXT DOES NOT ANSWER (with the searches that prove the text is silent), and NOT READ (exact chapters and paragraphs, or "none").

Rules: no em dashes anywhere in what you write. No colons inside suggestions. God stays. Never invent a line, name, place or event. Never write replacement prose for a story fix, say WHAT TO DO in plain words. Replacement words only for mechanical and name-lock fixes. Read-only on every manuscript and canon file. When done, reply with a 5 line summary: chapters read, findings count, questions answered, NOT READ line.
