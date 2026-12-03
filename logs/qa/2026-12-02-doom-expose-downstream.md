# QA report: Doom Expose downstream set (2026-12-02)

Requested by wwd-director. Checked by qa-director (ran the checks myself with ffprobe, ffmpeg, Python scripts in `D:\WKP\scratch\qa-doom\`). Nothing edited.

## VERDICT: PASS WITH NOTES

No blocker. The picture track is clean and matches the timing list. The notes below are stale numbers in the rights note and asset-check files, plus method notes in a Zac-facing doc.

## 1. VIDEO: `Doom Expose Picture Track v1.mp4` (PASS)

- ffprobe: 1920x1080, 30 fps, h264, duration 1466.733 s (csv last end 1466.720, difference is one frame), NO audio stream. All as ordered.
- Timing list: `Doom-Expose-Timing-List.csv` has 185 rows (184 stops plus the outro music row). The measured list `Doom Expose Picture Track v1 - Timing List.csv` has 184 rows. Largest drift between csv time and measured time over all 183 stops: 0.017 s. Every csv start is continuous with the previous end, every file path exists, no file appears twice.
- Black (blackdetect 0.2 s): 0:00 to 0:06 (stop 1, allowed) and 1454.43 to 1455.07 (0.63 s). The second is the 24 frame Dip To Black into the end card (stop 184, in the csv), not a fault.
- Freezes (freezedetect 1.2 s): stops 12 (Earth-616 card), 80 (Ranking Rule card), 173 (Comment Section card), 177 (Den Plug card) are static cards, expected. Stop 93 (28 s picture, pull out 118 to 100 percent) freezes 1.6 s at 678.1 and 1.2 s to 1.6 s at 704.1. See N5.
- 20 random picture and card stops pulled at the midpoint (stops 15, 20, 22, 25, 26, 32, 34, 35, 49, 65, 73, 95, 107, 117, 124, 129, 150, 160, 164, 173). Every frame shows the file the csv names. Pictures are contain-fit on a blurred fill, none squashed. During the moves, scale runs 104 to 122 percent (pans held at 110), so the edges of wide panels crop slightly. This is the move design written in the run sheet, not a render fault (N6).
- 8 pictures checked for motion (stops 8, 25, 45, 73, 110, 143, 164, 179): first frame versus last frame differ in every one (mean pixel difference 19 to 62). All 151 picture rows carry a motion, none is "none".
- 14 more stops pulled (clips 2, 7, 17, 33, 72, 86, 106, 118, 125, 134, 137, 159; cards 166, 168; outro 184; stops 178, 179, 181). All correct files. Clips are muted (no audio stream in the file).
- 10 cut points (stops 18, 34, 60, 104, 111, 147, 150, 152, 163, 164): frame-to-frame change peaks inside plus or minus 0.17 s of the csv start. Soft fades (18, 104, 150) show no spike, as expected for a long fade. Transitions are ffmpeg stand-ins (fadewhite, pixelize, radial and so on), not the Premiere Impacts named in the csv, as the measured list's xfade_used column says.
- No picture repeated: 151 picture rows, 151 distinct files, zero md5 duplicates, none from `_unverified`.

## 2. RUN SHEET (PASS WITH NOTES)

md `D:\WKP\WWD\reports\Doom-Expose-Edit-Run-Sheet.md` against docx `D:\WKP Reports\WWD Doom Expose\2026-11-30 - Doom Expose Edit Run Sheet.docx` (copies in the movie folder and `Reports\` are the same size, 69,140 bytes, same time).

- Docx matches md: sentence diff shows only trailing punctuation after file paths. Both files zero em dashes, zero en dashes, no TODO, TBD or placeholder text. slop_check exit 0.
- 184 stops in md, 184 in csv. Start times agree within 1 s on all 184 (zero mismatches).
- 232 backticked absolute paths, 232 exist. 149 relative `USE\` paths exist. 39 sound files named exist in `Sounds\`.
- Cue lines: no cue line calls a picture a "still". The only hits are the filename `doom-still-first-steps-doom-child.png`, a quoted line "still hot", and the heading "Still open".
- Clip budget: 23 clips, 156.6 s, each 6.1 to 8.0 s. Ceiling is 24 and 165 s, so inside the ceiling, but above the advised "about 20 and 140 s" (the sheet says so itself under Still open item 3). Per source: Recap Part 3 = 6, Part 1 = 5, Part 2 = 4, others 2 or fewer. Max 6, met.
- Flagged clips 06, 09, 17, 23, 25, 26, 32, 47: all absent from the md and the csv.
- Stop 1 is the 6 s sting alone with black, voice starts at stop 2 at 0:06, nothing over the sting.
- Transition counts: csv shows 168 Impacts, 7 Film Dissolve, 3 Cross Dissolve, 3 Dip To Black, 2 hard cut, none of the same Impacts move twice in a row.
- Lint overrides, as you said: 42 pictures run past 10 s and 12 run past 12 s (counted from the csv). 90 pictures are over 7 s. Longest is stop 93 at 28.2 s. Matches the Still open item 2 numbers.
- Notes: see N3 (counts) and N4 (Zac-facing method wording in captions).

## 3. ASSET CHECK (PASS WITH NOTES)

- 19 picture-to-line matches viewed (stops 15, 20, 22, 25, 26, 32, 34, 35, 49, 65, 73, 95, 107, 117, 124, 129, 150, 160, 164). 17 match the line. Two are weak, see N7 (35 and 15).
- 12 clip matches viewed (stops 2, 7, 17, 33, 72, 86, 106, 118, 125, 134, 137, 159). All match. Stop 7 (throne, the figure is not named in the frame) is flagged by the scout and the line names Doom.
- Vader (stop 166) and MF DOOM (stop 168) are text cards only. Frame pulled: white title on black, no Star Wars or rapper imagery. No file in USE, `_spare`, `_unverified`, clips or Cards has vader, star wars, darth, mf doom, rapper, madvillain, lucasfilm or jedi in its name, none of the tag rows or clip list names such a picture. I viewed 39 frames of the 151 picture stops, so the "nothing anywhere" claim rests on filenames, tags and those frames, not on every pixel.
- The Vader card subtitle fades in from dark red on black. At 1.5 s of the 3 s card it is nearly unreadable, at 2.8 s it reads. Low risk (N8).

## 4. RIGHTS NOTE and THUMBNAIL (PASS WITH NOTES)

- Rights note docx matches md (differences are bold and backtick formatting only). Zero em dashes, no placeholders, slop_check exit 0. Thumbnail docx matches md (docx adds the writing lines and the save paths, md has the same steps). Zero em dashes. The only blanks are intentional "write the seed here" lines.
- Thumbnail prompts: no Marvel, Disney, Doom, actor or film names inside any of the three Firefly prompts. No actor likeness (masked, hooded figure, "no human face" in the reject list). The only mention of Marvel is the instruction "do not upload the Doomsday poster or any Marvel picture". Thumbnail text is "THE MASK STAYS ON", "WHO IS DOOM?", "DOOM TAKES THE MIC", teasers, no verdict. Pass.
- Rights note content: see N1 and N2.

## 5. CLAIM TRACE (PASS WITH NOTES)

| Claim | Where | Disk | Result |
|---|---|---|---|
| Pictures: 136 in USE | rights note | 136 png plus `pictures-tags.md` | OK |
| "pull report places 107 of them" | rights note | run sheet and csv place 130 from USE, 19 from `_spare`, 2 owned (151 in all) | STALE, N1 |
| Clips: 47 on disk | rights note | 47 mp4 (48 files, one is clip-list.md) | OK |
| 23 clips, 156.6 s | run sheet | csv 23 clips, 156.646 s | OK |
| 184 stops | run sheet | csv 184 | OK |
| 168 of 182 designed transitions | run sheet | csv 168 of 183 non-sting stops | off by one, N3 |
| "every numbered picture in USE is placed except 7" | run sheet | 6 png unplaced (the seventh is the tags file) | off by one, N3 |
| 42 pictures over 10 s, 12 over 12 s | run sheet | csv 42 and 12 | OK |
| 3 CC credit lines (Downey 57, Kebbell 56, flag 59) | rights and run sheet | all three placed at stops 4, 44, 74 | OK |
| McMahon photo no longer in USE | rights note | `spare-cast-julian-mcmahon-wondercon2005...` sits in `_spare`, run sheet cites McMahon only through two 2005 film stills | OK |

## Findings

Numbered, none blocks Zac seeing the set.

- N1 (claims, stale file): `Doom-Expose-Rights-Note.md` and its docx were saved at 13:55, the run sheet and csv at 14:18. The note says the pull report places 107 pictures, but the final cut places 151 pictures, 19 of them from `USE\_spare` (and 2 owned). Its risk table totals 136 USE pictures, so the 19 spare pictures and the 2 owned ones carry no rating (same gap QA found on 2026-11-30). It also says "7 s max per picture", while the run sheet and director ruling allow 10 s and 90 pictures are over 7 s. Fix: refresh the counts from the csv, rate the spare-folder pictures, restate the hold rule as the 10 s ruling.
- N2 (Zac-facing sheet holds only what he acts on): the Rights Note docx carries method lines Zac does not act on: "my reading, no claim data on this channel", "I read these pages on 2026-11-30, not again today", "I did not reopen those pages today", "Game owners besides Marvel were not retrieved", and "tell wwd-director which is current" (an instruction to an agent, in Zac's document). Fix: move those into `Doom-Expose-Rights-Internal-Notes.md`.
- N3 (claims, small counts): run sheet says "168 of 182" designed transitions (csv has 183 stops after the sting) and "except 7" unplaced USE pictures (6 pngs). `Doom-Expose-Asset-Check-Pictures.md` (09:26) still says 107 pictures and 20 clips placed, "about 40 short", 87 beats over 7 s, but the final cut places 151 pictures and 23 clips and 90 pictures are over 7 s. The clips check file says 20 usable clip placements in places and is dated 09:24. Both are internal. Fix: refresh the Counts and Density sections to the csv, or mark them superseded by the run sheet.
- N4 (Zac-facing wording): the run sheet captions and headings include "original year not retrieved" and similar phrases (14 hits in the docx). They sit in picture headings Zac reads. Fix: move the retrieval remarks to the internal notes, leave the caption text.
- N5 (video, known open item): stop 93 holds one picture 28.2 s with a very slow pull out, and freezedetect shows the move stalling for about 1.6 s at the start and 1.2 to 1.6 s at the end. The csv reports 42 pictures over 10 s, 12 over 12 s (list in the run sheet). Listed as the known open item, not a new fault, but the longest holds are the most likely place for a viewer to feel a stall. Fix: more pictures for those 12 stops (wwd-pictures has 183 candidates in `scratch\doom-pics2\cand\`), or break stop 93 into two pictures.
- N6 (decision, not a fault): during the moves scale reaches 104 to 122 percent, so wide panels lose their edges. The frame at rest is contain-fit. If Zac's "never crop" rule applies during the move, the Motion lines need a lower end scale on wide panels. Logged as a decision for wwd-director to put to Zac, because the run sheet states the moves on purpose.
- N7 (match quality): stop 35 shows a face-forward Books of Doom 6 page over the line "not once does he show my face". Stop 15 puts the Fantastic Four 16 cover on "My country has no name yet". Both are topic matches, not exact. Review before the final cut.
- N8 (small): Vader card subtitle is dark red on black while it fades in, readable only in the last second.
- N9 (clip budget): 23 clips and 156.6 s sit near the ceiling (24 and 165 s). Within the ruling. The sheet already names clips 30, 19 and 36 as the first to drop.

No DECISION QUEUED entries made. N6 is for wwd-director to queue.

## Not checked
- Audio of any kind (the picture track has none).
- Premiere transitions (the mp4 uses ffmpeg stand-ins).
- Pictures I did not view (112 of the 151 stops), clips I did not view (11 of the 23), the voice, the sting and outro files.
- YouTube policy claims in the rights note (I did not re-read the policy pages).
- The five "gates" for script copy (not part of this set).

## Files used
- `L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom Expose Picture Track v1.mp4`
- `L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom-Expose-Timing-List.csv` and the measured list
- `D:\WKP\WWD\reports\Doom-Expose-Edit-Run-Sheet.md`, `-Rights-Note.md`, `-Thumbnail-Concepts.md`, `-Asset-Check-Pictures.md`, `-Asset-Check-Clips.md`
- `D:\WKP Reports\WWD Doom Expose\` docx files
- Scripts and frame sheets in `D:\WKP\scratch\qa-doom\`
