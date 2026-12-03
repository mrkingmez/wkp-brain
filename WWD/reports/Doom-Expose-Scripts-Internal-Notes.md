# Doom expose scripts, internal notes (writing room, 2026-12-01)

Internal. Not for Zac's reading copy. Finals: `Doom-Expose-Script-A-Two-Hosts.md`, `-B-Solo.md`, `-C-Doom-Narrates.md` in this folder. Format: CHARACTER EXPOSE FORMAT in `WWD\CLAUDE.md` (locked 2026-12-01). Source facts: `Doom-Expose-Fact-Brief.md` (C1 to C304). Bench files for both passes: `Post-Production\writing-room\doom-expose\` (`expose-pass2-dialogue.md`, `-originality.md`, `-clearance.md`, `-claimcheck.md`, plus the earlier drafts and pass files).

## Counts (machine count by a Bash agent, tags, headings and speaker labels stripped)

| | A two hosts | B solo | C Doom narrates |
|---|---|---|---|
| Spoken words | 1,173 | 1,135 | 1,118 |
| Runtime at 150 wpm | about 7:49 | about 7:34 | about 7:27 |
| Picture cues | 20 cues, 28 pictures | same | same |
| Clip cues | 3 (01, 05, 08) | same | same |

Biggest blocks in all three: Origin (377 / 388 / 371), Powers (253 / 220 / 211), Power Ranking (154 / 158 / 154). No picture or clip cue repeats inside any file. slop_check exit 0 on all three. Em dashes 0, en dashes 0.

## Claim map

Each script ends with an HTML CLAIM MAP comment (line group to C number), rewritten in pass 2. The line by line verdict table, the B and C difference tables and the 24 numbered fixes are in `expose-pass2-claimcheck.md`. Beat summary: Name C1, C2, C4, C5; Origin C3, C8 to C16, C35, C36, C158 to C165, C174 to C176; Films C95 to C100; MCU C100, C102, C103; Powers C64 to C68, C194 to C226; Power ranking C76 to C80, C233 to C249; Storylines C29, C30, C48, C50 to C58, C61, C74; Goals, allies, rival C69 to C75; Close C106, C108, C125 to C127.

## Pass log

| | Pass 1 | Pass 2 |
|---|---|---|
| A, B, C | Drafts rewritten to the locked format, benches cut off by a usage limit | dialogue-doctor, originality, clearance, fact-research claim check (24 fixes: 8 MUST, 12 SHOULD, 4 LOW), room-writer applied the fixes in place, Bash agent recount |

Pass 2 applied: all 8 MUST (Annual 2 "tells it first", Books of Doom "childhood love" and "ruler", ranking sentence cut, Doombot line corrected, time machine, A "few" not "small and loyal", rival dated to college, First Steps as a credits scene), the spoken-ear fixes (Beyonder and Beyonders line, which Secret Wars series, "a Thanos"), KingZ cut-ins and one opinion call in A, mask bookend dropped from A and B, Doom persona slips fixed in C.

## Disagreements and flags kept visible

- Dialogue says KingZ owned no call in A; applied. Originality calls the mask bookend generic; dropped in A and B.
- Clearance: no STOP. Biggest flag is C only: Doom announces the film's release himself over Downey's face and the poster. Attorney question, and C needs BOTH hosts' OK as a parody.
- Clearance medium: 16 cued pictures (numbers 70 to 108) have no rights rating, and `Doom-Expose-Rights-Note.md` and the run sheet describe an older cut. wwd-rights re-rates.
- Clearance low: "In the film, Downey says" puts an EW quote inside the movie, the Kebbell line reads as about the actor, "Per the studio" credits EW reporting. Hedged in the lines.
- Originality and clearance did not disagree outright.

## Unverified or single-source (nobody opened a comic)

1. Free healthcare and free school under One World Under Doom: Wikipedia only.
2. "Battleworld Thanos": the brief's inference.
3. Sheriff Strange and the Secret Wars 9 admission: Wikipedia summaries only.
4. Infinity Gauntlet 4 "no borrowed power": inference from silence. Galactus barrier detail: fan blog.
5. Downey "mechanics" line: one outlet (EW).
6. Whether Books of Doom names the childhood love: not verified.
7. Banner is not in the intellect ranking: the brief (C202) says keep him off air. Zac's format lists him, so this is an open call.
8. "Less than three weeks away" is true only through 3 December 2026. Recompute on the publish date.
9. Captain America 12 (June 2026) confirmed by a post-release review. Doomsday date, Russos and Downey cast recheck on lock day.
10. Timecodes are word-count estimates, not a read. Scripts not read aloud.

## Open items

- wwd-rights to rate the 16 unrated cued pictures and the spares.
- Matt and Zac to OK the C parody. B is the fallback if Matt cannot record.
- Judgment slop pass (generic or not) owed by the main session or marketing-director. slop_check is mechanical only.

## Run sheet rebuild 2026-12-01 (wwd-run-sheet, internal, not for Zac)

Rebuilt the Doom Edit Run Sheet in place from Script A (the old 77-stop sheet on the rejected script is gone). Generator and plan: D:\WKP\scratch\doom-rs2\ (parse2.py, plan.py, gen.py, assemble.py).

- Method: script tokens at 150 wpm (1,165 tokens by my parse, the script ledger says 1,173), each stop anchored on its first words, search words checked unique across the whole spoken stream, picture holds checked at 7 s, clip overruns push the next start. 99 stops: 85 pictures, 10 clips (67.8 s, 146 to 192 frames each, all 23.976 fps, used whole, last frames viewed on a contact sheet, scene detect at 0.04 shows only the first-frame artifact), 47 of 96 designed, Cross Dissolve 3.
- Checks: lint PASS, slop_check clean, 0 em dashes, dHash on the content area over the 85 placed pictures found no pair under 14, every picture, clip and sound path exists, all 35 distinct SFX are already in P:\WWD Kit\Doctor Doom Expose\Sounds\ (sound-pull.md rewritten for the new stop numbers).
- Cue deviations from the script: cue 30 (Boris and Kristoff) points at the Latveria castle panel, used on "Born in Latveria"; the Boris and Kristoff lines run on picture 53 and clip 30. Galactus uses 71 and 27 instead of 71 and 102 (same-issue pair on adjacent lines). Picture 85 shares the Issue 5 line with clip 21.
- Clips used (rights advised 10): 01, 21, 04, 05, 08, 18, 25, 27, 11, 30. Per source: 60 Years 21, 25, 30; Part 3 27, 11; Part 1 04, 05; Part 2 08; SDCC 01; Doomsday 18. Secret Wars 1984 is clip 27 plus panels 96 and 95 (two of the three, not in story order), no cover 20.
- No Creative Commons picture is placed (flag 59 and cast photos 55 to 57 unused), so the sheet has no credit line.
- Not checked: pictures were placed from manifest text, I did not view all 85. Decorative placements are listed in the sheet's Gaps. Audio not heard. Premiere not opened. Timecodes are word-count estimates.
