# Avengers: Doomsday run sheet, internal notes (not for Zac)

Built 2026-12-22 by wwd-run-sheet for wwd-director.

## Method
- Stops keyed by phrase to the raw first transcript `D:\WKP\scratch\doom_t.txt`. The heading time is the transcript block that holds the phrase (what Premiere search lands on). Picture in-points are estimates inside the block (character position over block length). The director's placement times were off by a block in several rows (Loki 18:34 vs block 18:10, "I'm Doom" 20:50 vs 20:29, Shuri 21:25 vs 21:12, Thor prayer 26:53 vs 26:31, Thor bodies Doom 29:55 vs 29:32, Steve Rogers line and others), so every stop was re-timed from the block text. Check script: `D:\WKP\scratch\doomsday-rs\proof.py` (26 of 27 headings match their block; stop 27 is the post-last-word card on purpose).
- Premiere transcript misspellings the sheet works around: "cat" for Cap, "Marco" for M'Baku, "our DJ" for RDJ, "Saudi" for solid (avoided).
- PNG 049 exists in both USE and USE-new; the USE copy is used. USE-new 050 (Gambit solo, Dunkin box) left as a spare, not placed.
- Times over an hour are written as minutes (63:57) in headings because lint_run_sheet.py reads only mm:ss. Not changed in the lint.

## Cuts and placement choices
- Poster stop is at 03:16 inside the 03:10 block, 7 s, on "review flat out underway ... the entire internet is wrong".
- 14:25 block holds Beast (043) and Shang-Chi talk; Shang-Chi (026) placed on the 14:49 block ("hate that guy") to keep a 17 s gap. Quote for 026 is the 14:49 block, not the "Stop trying to make this guy a thing" line (which is in the 14:25 block).
- C01 starts at about 07:46, not at the 07:40 block start, so it covers the "60 odd names" sentence and the picture 046 (07:32 to 07:38) is clear of it.
- No solo cams: there is no cut timeline or solo cam file yet (raw recording only). Add 1 or 2 cams once the cut timeline exists.
- Stop count 28 against a cap of 36 and the "about 30" aim. Pictures 19 (the whole USE folder). Pictures are 6 s holds, 7 s only on the poster.

## Clips (from the clip scout file, edges verified there)
- C01 = M1, C02 = M3, C03 = M2, C04 = M5, C05 = M4 (sheet order by time). Total 36.45 s (874 frames at 23.976).
- Timecodes are the scout's 24 base non-drop counts. Lint reads them at 24 base, so it reports 36.4 s.
- C04 (M5) is trailer footage of the throne hall, not the film's final shot, and the figure is not clearly Doom (scout). The host line is "the big ending visual ... he's just chilling in the throne". Rights: wwd-rights to note.
- C03 (M2) shows RDJ in a suit, not in costume; sits under "I like the voice". The sheet says so.
- C05 (M4) is Steve only, Thor is not in the shot (the hammer shot is 3 s, rejected).
- Sources S3 and S4 have audio streams, S2 too, S1 is video only. The sheet says unlink and delete audio.

## Sounds
- Only 3 cues, all from P:\Sounds\Sound FX, existence checked: S01 strong-cinematic-hit_MJkpvSVu.mp3, S02 Adobe\Fire and Explosions\Explosion Mine Blast Short 01.wav, S03 short thunder.mp3. Levels (-14, -16, -18 dB) are starting points, not measured against the voice (no ffmpeg run, no audio heard). Trim lengths not measured.
- No sound pull folder `P:\WWD Kit\Avengers Doomsday\Sounds\` exists. For the item numbering lock (sound files named S01 etc.) assistant-editor should pull trimmed copies named `S01 in ...` and the sheet paths can then be switched. Left as source paths so nothing points at a missing folder.
- No sound after 28:00 and none on the later stops (per the order).
- A record-scratch gag on the Professor X line (69:14) was left out to respect "none in the later part".

## Cards
- Next Up: `P:\WWD Kit\Cards\Next Up - Next Review (MP4).mp4` is the generic card. I did not open a frame (ffmpeg is gated here), so what it reads is unknown. wwd-director or wwd-vfx should view a frame and, if it names a show, build a Doomsday-neutral card. No stated next review in PROJECT-BOARD.md or TASKS.md (Dune: Part Three opened the same Friday, only listed as an opening, not as next), so the sheet says "title to be named by Zac".
- End card: no Doomsday card exists. Used `End Card - Doctor Doom Expose (MP4).mp4` (green palette, reads "The Doom file is closed", frame viewed from its PNG). Ask wwd-vfx for a Doomsday End card ("Next: FrostCast, every Wednesday 9 PM ET") if Zac wants the headline to say something other than the expose line.

## Intro and music sections
- Copied word for word from `D:\WKP\scratch\doomsday-intro\`. Two edits as ordered: the repeated parenthetical in the still prompt deleted, the Lettering section replaced by click-by-click. Added only: a save-as line (Doomsday Intro Music.mp3, Doomsday Outro Music.mp3, folder `D:\WKP Reports\WWD Doomsday Intro\`) and "Save as" at the end of each Cut line. Section headings demoted one level so the sheet has one title.
- `Doomsday-Intro-Lettering.mov` was NOT in `D:\WKP Reports\WWD Doomsday Intro\` on 2026-12-22 (folder holds the music docx and four prompt txt files). The sheet says it is built by motion-graphics and appears in that folder.
- The intro clip file name is not set anywhere; the sheet calls it "the intro clip you made from Prompt 1". If a name gets fixed, put it in stop 1.

## Not verified
- Cannot hear audio or open Premiere. The click paths are the standard ones, not run in Zac's Premiere.
- Premiere import of the clip sources: AV1 and VP9, need an H.264 copy first, nobody has made them.
- Picture identities rest on `USE\pictures-tags.md` (wwd-pictures), not re-checked.


## Revision 2026-12-22 (moved out of the Zac sheet)
- Clip paths now point at `clips\premiere\` (H.264, 23.976 fps). Drift check: for each of C01 to C05 the frames at In, In+4, Out-5 and Out-1 were pulled from the source and the premiere copy by frame number (select=eq(n,N), 24 base counts) and compared with ffmpeg psnr: 50.5 to 53.9 dB average on all 20 pairs, i.e. same shots, no drift. Frames viewed: C02 In (Cyclops, Gambit, Beast, Mystique at the wall), C05 Out-1 (Steve's hand, dim hangar). Premiere copies are the same frame counts as source (e.g. C01 file 2571 frames).
- Next Up card: `P:\WWD Kit\Cards\Next Up - Dune Part Three (MP4).mp4` exists (1920x1080 h264, 6.000 s, with .mov beside it), made by wwd-vfx 2026-12-22 00:45. Frame content not viewed by me.
- `Doomsday-Intro-Lettering.mov` now exists in `D:\WKP Reports\WWD Doomsday Intro\` (ProRes, 1920x1080, 10.0 s, with a preview mp4). Not visually checked by me. ProRes may freeze on Zac's machine (see Vision Quest intro lock note); if it does, motion-graphics should supply an MP4.
- Rights: ElevenLabs terms (updated 9 Oct 2026) allow online commercial use on Creator, which covers YouTube. A track keeps the plan it was made on, so tracks made now stay under the paid plan after the drop to Free. Keep generation date and a plan screenshot. Prompts name no film, show, song or composer. Credit math: about 900 credits per generation, main each 1,800, with both alternates 3,600; 66,979 credits on 12-17. Zac generates, nothing spent by agents. Generate before 1 Jan 2027 (plan drop).
- Clip provenance: all five clips are from official Marvel Entertainment uploads (Now in Production, We've Got Trust Issues, Special Look, Thor and Steve). Sources in clips\source\ (AV1 or VP9), Premiere copies made 12-22.
- Intro Kling and Veo cost numbers were read by Zac on 2026-11-25, not re-read.

## Moved from the sheet: palette and music rights
### Palette (sampled from the movie poster one-sheet)
| Use | Hex |
|---|---|
| Void black | #04070C |
| Deep green-black | #0D1B17 |
| Shadow green | #1D3524 |
| Mid smoke | #39482F |
| Smoke olive | #51643F |
| Highlight smoke | #747E4B |
| Pale smoke | #929D70 |
| Magic green (glow and SPOILERS) | #2AAE36 |
| Title silver | #A2AEAE |
| Armor gold trim | #BA964E |


### Rights
The prompts name no film, show, song or composer and ask for original music. ElevenLabs terms (updated 9 Oct 2026) allow online commercial use on Creator, which covers YouTube. A track keeps the plan it was made on, so tracks made now stay under the paid plan after the drop to Free. Keep the generation date and a screenshot of the plan.


## Revision 2026-12-22, intro and sounds (replaces the Sounds section and the intro lines above)
- Intro: stop 1 is now `full intro.mp4` (wwd-vfx) in `L:\Winter Wolfs Den review show\Raw Footage\Advengers DoomsDays\`. At build time neither it nor `full intro - final frame.png` existed, so it was not ffprobed. The line assumes the video may end before the 10 s intro music and holds the still to 00:00:10:00. Re-probe when it lands. `intro video.mp4` there is 8.0 s.
- The old intro section (still and video prompts, hit times, lettering) was removed from the sheet. The pre-change sheet is in `D:\WKP\scratch\doomsday-rs\before-revise.md`.
- The Music section was kept word for word as ordered. Its "Hits match the final intro: 2.0 s title, 5.0 s REVIEW, 7.0 s SPOILERS" line was written for the old intro and has not been checked against `full intro.mp4`.
- 15 sounds: S01, S02, S03, S15, S18, S20, S24, S26, S27 from the cue file; S28 to S33 copied from `P:\Sounds\Sound FX\` into the show Sounds folder. S04 to S27 copies not on the sheet stay in that folder.
- S28 to S33 measured with ffmpeg (length, silencedetect, per 0.1 s peak): all peak between -0.9 and 0.0 dBFS. S28 1.62 s, peak at 0.2 s. S29 4.99 s, quiet to 1.4 s, peak 1.8 s. S30 5.09 s, loud from 0.0, mean -14.8 dB. S31 8.64 s, three whooshes, the one used starts 3.86 s, peak 4.3 to 4.6 s. S32 3.16 s, onset 0.1 to 0.2 s, peak 0.3 s. S33 4.0 s, hit at 0.0.
- Levels are starting points from file peaks, matched to the cue file's range. Nothing heard, nothing checked in Premiere.
- Lint: 33 stops, PASS. Music mp3s and the two full intro files are the only sheet paths not on disk.
- docx rebuilt with md_to_docx.py, every md line found in it. No Word lock file seen.
