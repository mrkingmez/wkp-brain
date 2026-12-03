# QA: Percy Jackson S3 Eps 3 and 4 review prep set (2026-12-01, qa-director)

Requested by wwd-director (SOP-WWD-Review-Workflow step 7). Reports only, nothing edited. Scripts are in `D:\WKP\scratch\qa-pj34\` (chk.py to chk4.py).

## VERDICT: PASS WITH NOTES

Ship to Jarvis. No blocker in the run sheet, USE folder, sound pull or cards. One stale count in the rights note (N1) must be fixed before the upload package is written, because that package copies it into the fair use disclaimer.

## What I ran and found

### (1) Run sheet md and docx
| Check | Result |
|---|---|
| docx matches md | PASS. Text diff ratio 0.998, only list numbering and divider rules differ. 67 stops in both, 1 table. docx copy in the movie folder is byte-identical (cmp). |
| No backticks, code fences, `###`, `**` in docx | PASS (0 each) |
| Em dashes (md and docx) | PASS (0). slop_check: 4 HEDGE hits, all inside quoted host speech in Said lines (kept verbatim), acceptable. |
| Zac-facing: only what he places | PASS. No NOT VERIFIED, no recording-time wording, no rights text, no method notes. "Still open" lists 7 items only he can do. |
| Every path exists | PASS. 28 distinct drive paths and 47 USE filenames, 0 missing. |
| No picture twice, no hold over 7 s | PASS. 47 placements, 47 different files, longest hold 6 s (stop 55). Stated hold length equals the timecode span on every stop. |
| Clips 6 to 8 s, never back to back, match Clip-Placements | PASS. A 6.01, F 6.01, E 8.01, G 8.01, D 8.01, C 8.01, B 7.51. Source in and out timecodes on the sheet equal the Clip-Placements table for all seven. Shortest gap between clips is stops 62 and 63 (38 s, many spoken lines). The three source mp4s have video only (ffprobe), so muted. |
| Clip total | Sheet and notes say 51.55 s. Sum of the seven listed lengths is 51.57 s (rounding, see N5). |
| Transition variety and Cross Dissolve | PASS. 22 designed (46.8 percent), 2 Cross Dissolve (limit 3), 23 hard cuts. lint_run_sheet.py: PASS. See N4. |
| Sound files exist | PASS. Every sound path on the sheet exists. dB levels on the sheet equal the sound pull table for C1 to C8, T1 to T8, spare whoosh and Z1. |
| Search phrases | PASS. All 66 phrases checked in the recording transcript with a script (punctuation kept in what Premiere searches). Each phrase sits inside the speaker block the stop names, the Said text is verbatim, and the speaker matches. Stop 1 phrase "Olympians. Season three" is once with its period; the closing line at 19:xx (line 1183) says "Olympians season three" with no period, so a search with the period lands once. |
| Nothing on banter, nothing comic over the Bianca death talk | PASS WITH NOTE (N2). Pictures 55 and 56 (37:37, 37:46), 61, clips C and B and picture 64 are hard cut or slow dissolve with no sound. No stop on the WALL-E aside (28:36 to 29:06), the Spruce Goose aside (04:20 to 04:41) or the chips talk after 48:31. |
| Spoiler warning note, Like and Subscribe stop, no stickers, no actor tags | PASS |

### (2) USE folder
PASS. 64 PNG, every one 1920x1080 RGBA (PIL, 0 bad), 0 byte-identical duplicates, 1 non-PNG (pictures-tags.md). All 64 filenames appear in the tags file, 64 numbered rows, 9 columns each, no duplicate row numbers. 47 are placed, 17 are not (internal notes: 8 pacing, 4 owned by a clip, 5 spares). `export\` is empty (no render yet, as the rights note says).

### (3) Rights note
Counts that match: USE 64 PNG, clips 7 and 51.55 s, 39 frame grabs plus 23 stills plus poster plus cover = 64, 17 Adobe wavs, cards 12 s and 6 s. Does NOT match: "59 placed once each + 5 spares" and "Placed share 35 of the 39" (N1).

### (4) Sound pull README vs run sheet
PASS on files and levels. Eight cue files C1 to C8, eight transition files T1 to T8, spare whoosh, intro 01 sting, outro Z1 all exist. Durations by ffprobe fit the trims the sheet asks for (C1 0.24, C2 2.44, C3 2.77, C4 1.25, C5 0.66, C6 2.66, C7 0.64, C8 2.35, T2 1.76, T3 0.41, T4 3.0, T5 1.5, intro 6.0, Z1 18.0). T1, T6, T7 and the spare are 25 to 35 s long, so the "first 1.5 s or 2 s plus fade" trims on the sheet are needed and stated. See N3 for README wording.

### (5) Cards
PASS. `Next Up - Percy Jackson S3 Eps 5 and 6 (MP4).mp4` 6.0 s and `End Card - Percy Jackson S3 (MP4).mp4` 12.0 s, both h264 1920x1080 30 fps with AAC audio, durations equal the sheet. I viewed one frame of each: Next Up shows "NEXT UP / PERCY JACKSON / SEASON 3 EPISODES 5 AND 6 / THE WINTER WOLF'S DEN" with a sub line and no verdict or score; End Card has two frames for Latest Upload and Best for You, a Subscribe ring, the FrostCast plug, no Disney logo. The Eps 5 and 6 title is a stand-in and the sheet tells Zac so (Still open 3). Not heard: card audio.

## Notes (none block)
- N1 (checklist: counts match, honesty). `Percy-Jackson-S3-E3-4-Rights-Note.md` line 11 says "59 placed once each + 5 spares", line 31 says "Placed share: 35 of the 39", line 64 tells the package writer to state "59 placed, 64 in the folder". The run sheet and the run sheet internal notes place 47 (17 not placed). The 59 comes from Picture-Fit row numbering, not placements. Fix: wwd-rights restates placed count as 47 and re-derives the frame-grab placed share before wwd-director builds the upload package. The note itself says it is to be rewritten against the export, so this is not a blocker for the run sheet.
- N2 (tone rule). C7 "Fall damage" body-fall sound at 39:26 sits between the two no-cue Bianca zones in the sound plan (37:27 to 38:36 and 41:43 to 43:21), on Zac's own joke about Percy's fall during the Talos talk. It is not cartoon and the sheet notes it is about Percy. Matt later says (41:50) "we're laughing, but they are not playing that for laughs", which supports the joke. Director may keep it; if the tone is judged too close to the death scene, drop C7 and the cue C8. Not heard by me.
- N3 (consistency). Sound pull README transition rows label T-files with EP 1 and 2 picture numbers ("picture #3 Percy and Nico in a barn") and say they go "on the picture named in the file". The run sheet says the T names are labels only. The sheet governs, but the README text could mislead whoever reads it. Fix: change those labels to neutral.
- N4. Cross Dissolve appears on stop 61 and stop 64, the same transition on consecutive picture stops (two clip stops between, 38 s apart). lint passes. Only matters if "never the same twice" is read across picture stops only.
- N5. Clip total reads 51.55 s on the sheet, the seven lengths sum to 51.57 s. Rounding; keep as is or state "about 51.6 s".
- N6. Several pictures sit on very short interjections: stop 28 (3 s block), 35 (3 s), 37 (2 s), 46 (1 s), 50 ("Who's Tyson?", 1 s, with a designed transition and sound). Fine for the rules, but they land on cross-talk, so re-key them against the edited cut.
- N7. T8 white limo is 5.1 s, whole file with a 1.5 s fade, on 4 s pictures (stops 8 and 44), so the sound runs about 1 s past the picture at -18 dB.
- N8. `USE\pictures-tags.md` header still says "16 files" and "USE only 16 files" in the original sections; the added 2026-12-01 section and the 64 rows are correct.
- N9. Stop 24 note says "the lion growl below is the sound for this beat" but the Sound line sits above the note; stop 49 same for "the stomp below". Wording only.
- N10. Placement times are recording times estimated by word position, not heard sync, and Zac has not cut the banter. The sheet will need re-keying when he sends the edited-cut transcript. Known and stated by the director.

## Not verified
- Nothing heard (cards, sounds, intro, clips); no clip frames viewed by me; 0 of 64 pictures viewed at full size; Premiere menu names for the Modern transitions not checked; intro sting vs Veo intro facts rest on the rights note; the Eps 5 and 6 card title is unconfirmed by anyone.
- Pictures vs spoken line match was not re-judged by me beyond reading the stop notes (wwd-pictures owns that).

## Gates
No public copy in this set, so marketing and no-ai-slop public gates do not apply. wwd-rights note exists (superseding START). No spend, no posting. No decision queued.
