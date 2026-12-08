# Ian trailer voice, internal notes (2026-12-04, rebuilt for the R2 final lines)

Internal. Nothing generated, no credits spent, no ElevenLabs tool called. Builder: `Post-Production\projects\ian-trailer\voice-build\build.py` (rewrites the voice files, the paste md and the settings docx, and word-checks every line against the final script). Rerun it for any later wording change.

## What changed
- Final lines (MAIN, no-dad version, per the caller): M1 "He came back / from the war." M2 "Back then, / he was the Wrench Turner." C1 "She had somebody else." C2 "He had to see / about a buddy." C3 "The car was / the easy part."
- Regenerated: M1, M1-B, C1, C1-B, C2, C2-B, All-Lines-Paste (five lines). Voice Design prompt rewritten (clearance S1 STOP cleared on the file side).
- Retired with a first line "RETIRED: do not use": B1, B1-variant-B, B2, B2-variant-B. Nothing deleted.
- Unchanged, content verified equal to the final text by script: M2, M2-B, C3, C3-B.
- Performance notes were taken only from the sound-only column of r2-draft-02 (per the travel rule), not from old tags, the paste text or the Zac sheet.

## Words
- Every file is word-checked against the final script (tags, ellipses and slashes stripped, caps ignored): PASS for all five main lines and all five variant B lines.
- CAPS: WRENCH (M2, unchanged) and HAD (C2, new, for "a little weight on had to"). One caps word per phrase at most. HAD is a new risk: caps can lift pitch and the C2 note says no lift. If a take lifts or pushes, retake with the variant B file or drop the caps.
- Respelling: none (not proven in the docs).

## Tags (all UNTESTED on this voice, documented on the v3 blog list, none heard)
- M1: no tag. The note says plain, level, even pace. Ellipsis stands for the small breath. Adding a tag risks colour the note does not ask for.
- M2: [happily], kept. Note: "a shade brighter, a light smile". [happily] may run stronger than a shade. If it sounds bright or truck-ad, drop the tag or use variant B (Creative stability is not the fix, it adds word-change risk).
- C1: [quietly]. Matches quiet, flat, lower than M2. No ellipsis: the 2.05 s cap leaves no room and the note says no stop inside the phrase.
- C2: [softly], changed from [sorrowful]. The line now states no death, and the note says plain, caring, never hard, heavier but not slower. [sorrowful] would slow it and add grief. [softly] is a guess at "lower and heavier"; [quietly] is the alternate if softly comes out breathy. Ellipsis for the short breath at the slash costs time against the 3.50 s ask (3.87 s cap): if tagged takes run over, use variant B.
- C3: [dismissive], kept (matches dry, almost a shrug). No ellipsis, runs straight through. Risk: [dismissive] can sound snide. Fallback is variant B, which has no tag.

## Timing (UNMEASURED, words at 120 wpm, no audio exists)
- C1 cap 2.05 s from 00:00:24:17 (words at 120 wpm = 2.00 s, 0.05 s margin). Tightest margin and densest line (6 syllables), so C1 is a timing risk as well as C2 and C3. The Zac sheet budget retakes only C2 and C3 per the order; C1 retake cost is 4 x 32 = 128 characters if needed.
- C2 cap 3.87 s, aim 3.50 s or less to keep 0.37 s before the 34:13 cut.
- C3 cap 2.54 s from 00:00:37:11. A plain 120 wpm read is 3.00 s and does not fit; only a brisk take fits. Its start sits inside the closing light leak, which is the picture-side item on Zac's script sheet (not mine). No tag or text change can fix a drawl read, only take picking, the variant B file or the leak.
- Eleven v3 has no Speed control, so pace comes from take picking and the tight variants only. Multilingual v2 has Speed and break tags but no audio tags: fallback if C3 never fits.

## Voice Design prompt
- Removed: "a father and a son", "weathered", "gravel" (and "very little gravel"), "workbench", "garage", the old preview line "He came home from the war", the old preview sentence about fixing things with your hands.
- Kept: mild Texas drawl, Southern American English (first sentence, per STANDARD order), unhurried, late 40s, plain, warm, close and clean. Added "sincere" and "one on one" as persona. No "native", no FX words, no person, no soundalike wording, no violence words.
- Description 337 characters (limit 20 to 1,000). Preview 319 (limit 100 to 1,000).
- Preview text: invented scene (rain, field, thermos on a fence post, cattle at the gate). Script-word scan by build.py: no word from the five final lines and none of garage, father, son, dad, truck, ranch, Mustang, friend, war, ball, Oklahoma. One search on its most distinctive phrase ("light had gone long and gold across the pasture"): no exact hit, thematically close results only, none a source. Other phrases NOT searched. No lyric database was read, so a song-lyric neighbour is not ruled out, only not found.
- Guidance 6 carried from the earlier sheet, a suggestion from the docs (higher follows accent strictly), UNTESTED. The designer model choice (v3 vs default) is UNTESTED on Zac's panel.
- Zac's panel was not read. Sheet controls come from STANDARD.md section 1 (v3: Stability only), not from the app.
- Take-pick check (never in a prompt): no deep chesty baritone, no truck-commercial register, nothing that resembles any real performer.

## Characters and credits (math)
1 credit per character on the web app (help center, retrieved 2026-12-01). Tags and dots are assumed to count as characters, the app's counter shows the exact figure. Plan balance NOT RETRIEVED.

| Line | Main | Variant B |
|---|---|---|
| M1 | 29 | 26 |
| M2 | 48 | 36 |
| C1 | 32 | 22 |
| C2 | 40 | 28 |
| C3 | 39 | 26 |
| Total | 188 | 138 |

- One pass of the five main lines: 29 + 48 + 32 + 40 + 39 = 188.
- Retakes, 4 more takes each of C2 and C3: 4 x (40 + 39) = 316.
- Voice previews, 2 runs at 319: 638.
- Total on the sheet: 188 + 316 + 638 = 1,142 characters (about 1,150 credits). Earlier plan was about 2,500 with 7 lines and variant tries. Variant B retakes of C2 and C3 would cost less than main takes.

## Not verified
- No audio, so every duration is words at 120 wpm, not a measured take. No tag has been heard on this voice.
- "He had to see / about a buddy." was owed a web check by a Bash agent per the writing room, I did not see the result. Waits and Worley lyric status for M1 NOT VERIFIED (writing room). Read both from a licensed source before recording M1 (Zac's script sheet item, not mine).
- Commercial use under the paid month: NOT confirmed, I did not read the terms. Zac checks the plan page and Terms (his sheet, Step 4).
- Whether ElevenLabs keeps or reuses the Voice Design preview audio: not looked up.
- Still owed elsewhere: spoken title decision, real-person basis, AI line covering the narrator, who is on the tailgate, light leak.
