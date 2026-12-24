# Draft 3 card builder brief (2026-12-23)

You turn continuity-reader findings into Zac's chapter cards. FORMAT IS LOCKED BY ZAC (2026-12-23): the edit card layout of `D:\WKP\Shattered-Empire\third_draft\edit_cards\ch_07.md`. Read the first 120 lines of that file first and match it.

## Inputs (folder `D:\WKP\Shattered-Empire\third_draft\draft3_read\`)
- `secN_findings.md` your section's findings (read in full).
- `numbered\ch_NN.txt` chapter text with `[Pn]` paragraph tags. Open the chapter to copy begin and end words and every quoted string exactly.
- `zac_canon_packet.md` top section "ZAC CORRECTED THESE" (read it).

## What goes on a card
Every finding marked Must fix, Should fix or Polish becomes a card. Skip findings the reader marked as notes, NOT a fault, or no fix needed. Skip anything that would cut a team member, cut for length, or tidy drifting counts. Merge identical fixes in one chapter into one card with Steps (as ch_07 ITEM 1 does). Order cards by paragraph. Must fix first only if the reader asked; otherwise paragraph order.

## Card layout, exact
One file per chapter, `cards\cards_chNN.md`:

```
## Chapter N
(For the Prologue use "## Prologue", for the Epilogue "## Epilogue".)
Cards in this chapter: <count>

### CH N ITEM k | Must fix | ZAC RULING
**LOCATION** Chapter N, paragraph P. The paragraph begins `first six words` and ends `last six words`.
**ACTION** <one of: REPLACE, REPLACE (MECHANICAL), DELETE, ADD, CHANGE, CHECK>
...
**Why** <one or two plain sentences, cite Zac's answer by S number or the chapter it conflicts with>
- ☐ Done
```
Prologue cards are `### PROLOGUE ITEM k`, Epilogue `### EPILOGUE ITEM k`.

Two kinds of body:
1. MECHANICAL and NAME-LOCK fixes (spelling, locked names, quote marks, doubled words, em dashes when the fix is obvious punctuation, Your Highness to Your Majesty, pasted editing leftovers to delete). Use
   `**FIND exactly:** `exact text from the paragraph``
   `**REPLACE WITH:** `new text`` (for a delete write `**REPLACE WITH:** (nothing, delete it)`)
   `**AFTER THE EDIT this stretch should read** `...``
   The replacement may change only the locked word, the punctuation, or remove the leftover. Never new wording.
2. STORY, CANON, CONTINUITY, PRESENCE, KNOWLEDGE, ZAC RULING fixes. Use
   `**QUOTE:** `exact text from the paragraph`` (the line the fix hangs on)
   `**WHAT TO DO** <plain words: what has to change and where, never the new sentence>`
   Zac writes every new line. Never draft prose, dialogue or a sample line for him.

## Hard rules
- Every FIND and QUOTE string is copied character for character from the cited paragraph (curly quotes and apostrophes as in the file). Where the book has an em dash, copy the real character inside FIND only. Keep each string short and unique, 4 to 20 words.
- No em dashes anywhere in your own words. No colons inside WHAT TO DO or Why text. God stays. Plain words, short sentences, Zac reads this on paper.
- Do not add findings of your own. Do not drop a Must fix.
- After writing, run `C:\Users\kingz\AppData\Local\Programs\Python\Python312\python.exe D:\WKP\Shattered-Empire\third_draft\draft3_read\verify_cards.py <your cards file>` for each file and fix every line it reports until it exits 0.
- Reply with: chapters done, cards per chapter, verify result, findings skipped and why (one line each).
