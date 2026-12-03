# Doom expose Script C, voice notes (INTERNAL, not for Zac)

Built 2026-12-02 by voice-director. Source text: `draft-07-C-doom-narrates.md` (words untouched). Paste file (overwritten in place, same name): `L:\Winter Wolfs Den review show\EXPOSE\Doom\Reports\Doom Script C - ElevenLabs Paste Text ACCENT.txt`. Backup of Zac's hand-tuned old file (all 4 parts): `D:\WKP\scratch\doom-voice\OLD-Zac-gold-standard-backup.txt`. Rebuild kit (source with tags, build and word-check script): `voice-build\source.txt`, `voice-build\build.py`. Nothing generated, no credits spent.

## Model and controls

- Model: Eleven v3 (`eleven_v3`), 5,000 characters per request, 1 credit per character on the web app (STANDARD.md section 1, help center).
- Controls v3 shows: Stability only. Start on Natural. Creative only if the tags sound flat, but Creative may add or alter words, and the accent respelling makes a changed word hard to spot. Robust is wrong for this piece (less responsive to tags). No Speed, no Similarity, no Style, no Speaker Boost on v3.
- Same voice, same Stability, same session for all five parts so the register does not drift. Voice id: Zac's chosen Doom voice, I did not select or invent one.
- No `<break>` tags (v3 ignores them). All pauses are tags, ellipses and line breaks.

## Structure

Five parts, every part under 4,500 characters including tags (text only, header and `=====` lines are not pasted):

| Part | Characters | Content |
|---|---|---|
| 1 | 3,277 | Cold open, the name, origin through Tibet, the yearly fight, Triumph and Torment, "I lost her love forever", "The truest telling. I dislike it." |
| 2 | 3,329 | Books of Doom to First Steps and the EW lines ("Obviously."), then powers and abilities through the Beyonders |
| 3 | 2,173 | Power ranking |
| 4 | 3,876 | Biggest storylines through "I am Doom!", then goals, allies, Valeria, weaknesses |
| 5 | 4,137 | Other heroes, cool extras, the Den bridge, the close |

Total 16,792 characters. Every part opens with the register tags `[deep gravelly voice]` plus the Part's mood tag, so Part 2 onward matches Part 1. Part 1 runs through the whole mother arc (longer than the bare "start of the origin") because the split falls on a long pause after "I dislike it." and no sentence is split.

## Credit estimate (no spend)

- Full read once: 16,792 credits (1 per character, web app). A re-take of one part costs that part's characters again.
- Six-line audition (below): 1,287 characters, about 1,287 credits per pass. Each re-take of one line costs that line again (80 to 323).
- Plan balance NOT retrieved (connector not called). Zac says yes first.

## SIX-LINE AUDITION (run before the full read)

Same voice, same Stability (Natural), one take per line first. Text is taken from the real paste file (lines 5 and 6 are trimmed at the front), so what passes here should behave the same in the full read.

1. "I kept it." (80 characters)
`[cold, measured] Look around you. Is ze vorld saved? [pause] [amused] I kept it.`
Pass: dry, quiet, not a laugh, not shouted.

2. "Fairly." (282 characters)
`[cold, measured] Ze Beyonder took back vhat I had taken from him in zat first var, and made me a man again. Years later, ze power of ze Beyonders came to me through ze Molecule Man, and at ze end he took most of it avay, so zat Reed could face me fairly. [pause] [sarcastic] Fairly.`
Pass: the second "Fairly." is a dry sneer, short, not a joke.

3. The confession line (323 characters)
`[cold, measured] And zere, viz ze godhood already gone from me and Reed standing in front of me, I gave him ze only confession he vill ever have from me. [pause] [quietly] He vould have done better viz zat power zan I did. [pause] I made him say it. Zen I said it too. [long pause] [cold, measured] I vill not say it again.`
Pass: quiet, restrained, no tears. Cold returns on the last line.

4. "Read the letter." (230 characters)
`[cold, measured] I delivered ze child. My price vas one thing. Ze right to name her. I named her Valeria. After my first love. Ze girl I told you I left behind. I kept my vord to ze letter. [pause] [slow, menacing] Read ze letter.`
Pass: "Read" said as the command (rhymes with "reed"), not "red". If it says "red", only fix: respell that one word as "Reed ze letter." (pronunciation only, not a wording change), rerun the line.

5. "I am Doom!" (122 characters)
`[deep gravelly voice] [slow, menacing] Everything, to Valeria. [long pause] Zen I came back. [pause] [shouting] I am Doom!`
Pass: one roar, the only one. If the roar is too thin, change to "I am DOOM!" (one caps word) and keep [shouting]; do not stack more tags.

6. "The mask stays on." plus the close (250 characters)
`[slow, menacing] Every crown, and every loss I chose to admit. [quietly] I even spoke of my mozzer. [pause] [slow, menacing] Doom does not ask twice. So zis is not a request. [long pause] You vill not have my face. [pause] [quietly] Ze mask stays on.`
Pass: last line low and final, not hammy.

Also listen in these takes for name handling: Latveria, Valeria, Mephisto, Doomstadt, Kristoff, Namor, T'Challa, Feige, Brubaker, Kebbell, Fortunov, Romani, Morgan le Fay, and "VAN Damme" (hard VAN, not "von Doom"). Names were kept clean on purpose. Only if one is wrong, respell that one name once (example, UNTESTED: Feige as "Fy-ghee") and retest the line.

## Tags used (count in the paste file) and status

Documented by ElevenLabs (STANDARD.md section 3): `[pause]` 52, `[quietly]` 15, `[whispers]` 3, `[sarcastic]` 2, `[angry]` 1, `[excited]` 1, `[shouting]` 1, `[sad]` 1.

NOT on any documented list, AUDITION FIRST (Zac's free-form tags, they worked in his old Part 1, kept for continuity of the voice): `[deep gravelly voice]` 14, `[cold, measured]` 42, `[slow, menacing]` 12, `[long pause]` 9, `[sharp exhale]` 4, `[voice breaking]` 2. New free-form tags in the same family, also audition first: `[amused]` 11, `[bored]` 9, `[smug]` 2.

Documented swaps if a free-form tag fails (one change per retry): `[long pause]` to `[pause]` plus a blank line or `...`; `[sharp exhale]` to `[exhales]`; `[voice breaking]` to `[sorrowful]` or `[crying]` lightly; `[bored]` or `[smug]` to `[dismissive]` or `[sarcastically]`; `[amused]` to `[chuckles]` only if the voice can take it. `[slow, menacing]` to `[slowly]`.

Rules held: no more than two tags in a row, no em dashes, ALL CAPS only on "VAN" (one word, the Van Damme fix), one `[shouting]` for the roar. Tags are never spoken text, but a tag read aloud by the model is a known risk (STANDARD section 3): if a tag is spoken, swap it, do not delete words.

## Performance choices worth knowing

- Gold standard followed: a register tag opens every paragraph, mood tags change at sentence level, ellipses for weight (used sparingly), accent spelling v for w, z for voiced th (ze, zat, zis, zen, zan, zem, zey, zeir, zere, zese, zose, zough), `viz` for with mid-sentence and `Vith` at a sentence start, mozzer, fazzer, ozzer, anozzer, togezzer, razzer, avay, plus Zac's own `Veekly`, `Verner`, `One Vorld Under Doom`.
- Kept clean as Zac did: proper names and titles (Secret Wars, Battleworld, Winter Wolf's Den, Wakanda, Wonder Man), "brothers" (his Russo line), voiceless th words (three, Thanos, Thing, both, death).
- Grief beats: "I lost her love forever" `[voice breaking]` after a `[pause]`; "My mother." `[voice breaking]` with `[long pause]` either side; "The shards found her.", "With them.", "That time, I paid it myself." and "That little girl." get `[quietly]` and long pauses. I did NOT use `[voice breaking]` on "With them." and "That time, I paid it myself.": the draft's originality watch says cold on those two (no tender read, Snape and Lily shape). If Zac wants them to break, that is his call.
- "Then I came back." gets `[long pause]` then `[slow, menacing]` (grief to triumph, weight on that line), then a `[pause]` and one `[shouting]` roar.
- Lines the draft marked as stage directions (beat, long beat, quietly, scoff, roared, flat) were all converted to tags, ellipses or line breaks. None remain as plain text.

## Verification

- Word check: 2,830 words in draft 07 spoken text, 2,830 in the tagged source, sequence identical (script diff, PASS). Respelling is applied by rule in `build.py`, so no word was added, cut or changed by hand.
- Em dash scan of the paste file: none. Header line matches the old file.
- Not verified: how the model reads any free-form tag or the accent spelling (needs the audition); the exact live Stability labels in Zac's panel; plan credit balance.

## For dialogue-doctor (lines that are trip hazards for a voice, NOT changed)

1. "Read the letter." Homograph (read/red). Delivered as written with the audition fallback above. Wording stays unless dialogue-doctor wants a change.
2. "Susan's brother came to me for help. ... Reed." The one-word "Reed." joke depends on a clear pause; fine as written, listen for it.
3. The Percy Jackson clause and the cold-open date line ("Less than three weeks from now") are flagged RECOMPUTE in draft 07. If either changes, the paste file must be rebuilt from `voice-build\source.txt` (edit the source words, run `build.py`, it re-checks every word against the draft).
4. Dense `z` runs read slowly, for example "Zeir own sorcerers looked inside your leaders' heads and found zem following me villingly." Performable, no change asked.

## What Zac must NOT hand-add

- No tags, pauses, ellipses, respellings or capital letters. Nothing is missing.
- Do not paste the header line or the `===== PART n of 5 =====` lines. Paste only the text under each part, one part per generation.
- Do not use the Enhance button (it adds tags by LLM and must not change words; untested quality) and do not merge or re-split parts.
- Do not touch any Speed, Similarity, Style or Speaker Boost control (v3 has none).
- Same voice and the same Stability on every part and every re-take.
