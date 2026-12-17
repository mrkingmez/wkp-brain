# Percy Jackson S3 EP 7 and 8 Edit Run Sheet: internal notes (wwd-run-sheet, 2026-12-14)

Not for Zac. Method, keying, and open items for wwd-director.

## Keyed to the trim
- Every time on the sheet is on the CUT clock (30:45.3 long). It is keyed to assistant-editor's trim (segments in `Percy-S3-E7-8-segments.csv`). When Zac's own edit lands, re-key: re-run each search phrase against his new Premiere transcript and reset the timecodes.
- Times inside long transcript blocks are interpolated by word position, not taken from word timestamps (the cut transcript only stamps whole blocks). Expect about +-3 s. The search words are the anchor, not the timecode.

## Search words
- Each phrase was checked against `Percy Jackson Season 3_ Episode 6 & 7 - Villian Arc Complete_.txt` (Zac's Premiere transcript) by a normalizer (lowercase, punctuation stripped): all 23 appear exactly once, re-checked with the stricter test (case folded only, raw punctuation, inside a single Premiere block): 23 of 23 exactly one block. Three use the Premiere wording where it differs from the cut transcript ("aries", "villain art", "huntress" phrase), so the cut-clock time for those was taken from the neighbouring cut lines (22:31, 28:35, 15:24 block).
- All phrases fall inside kept sections (they come from the cut transcript).

## Size decision
- Order said 25 to 32 pictures. Built 15 pictures, 4 clips, 2 cams (24 stops) for a 30:45 cut, following Zac's 2026-12-09 ruling (`memory\topics\review-run-sheet-density.md`: 36 stops and 25 to 32 are ceilings, aim about 20 stops and 14 to 16 pictures for a cut near 30 minutes). Every main character is covered once (Zoe, Artemis, Atlas, Percy, Luke, Hephaestus, Aphrodite, Poseidon, Clarisse, Nico, Ares, Annabeth, Grover; Thalia, Hermes, Zeus and the council by clip).
- Spare pictures still in USE with a clean line if wwd-director wants more: 026 council wide (12:08 "courtroom dramas resolved", dropped because clip C1 shows the room 34 s later), 009 or 021 (Luke and Thalia, Thalia in tears, 06:56), 033 Athena (23:49 "I think it was Athena"), 032 Hera (14:17, 22:52), 041 or 042 Dionysus (14:36), 027 Zeus (14:42), 053 Luke holds a card (21:14), 031 Percy and Poseidon at the party (16:56), 056 Percy and Nico, 043 or 044 Artemis and Thalia (15:33, clip C3 owns that line).
- Clips C2, C4, C5 not used: C2 and C1's goddesses are not identified by the clip scout, C4 and C5 have no matching host line. C1 is placed only on the line about the council with the three kids in the circle (the goddess is not named on the sheet).
- Transitions: 13 of 15 picture ins are designed (advisor review: hard-cut ins on light beats repeat the 12-01 complaint). Hard cuts kept for outs back to the two-shot and the two heavy ins (Zoe's death, Poseidon). Designed types: Luma Fade, Ray, Light Leak, Flash, Zoom Blur, Blur Dissolve, Glow, Whip, Radial Blur, Burn Chroma, Light Sweep, Dip To White, Chroma Leak (none twice in a row, none more than once). Cross Dissolve twice, Dip To Black once, Film Dissolve once.

## Sound
- No EP 7 and 8 Sounds folder exists yet (order: sound is run by wwd-director). The three transition sounds point at real files in `P:\WWD Kit\Percy Jackson S3 (The Titan's Curse)\Sounds\EP 3 and 4\` (S22 in shimmer, S02 in clash, S10 in horror), levels are carried over from the EP 5 and 6 sheet, not re-measured, nothing heard. If the sound bench builds an EP 7 and 8 folder, repoint the three paths.
- Outro: `P:\WWD Kit\Percy Jackson S3 EP 5 and 6\Sounds\34 31-03 Z1 OUTRO Main Channel Theme 0-18s.wav` measured with ebur128 today: -16.1 LUFS integrated, true peak -2.4 dBFS, so 0 dB is right (no second -3 dB). It is 18 s, the End Card is 12 s, so the sheet says to cut at the card end with a 1 s fade. Main Channel Theme origin NOT KNOWN (Zac's edit choice, not asked).
- Intro sting file measured: peak -1.9 dBFS, mean -22.8 dB. The 8 s silent title mp4 is trimmed to 6 s per the intro rule; the title is on screen at 5.5 s (frame pulled and viewed).
- Premiere audio sync risk from assistant-editor's notes (KZ audio may sit 3 frames early if Premiere ignores the 0.106 s start offset) is not on the sheet.

## End card
- `P:\WWD Kit\Cards\End Card - Percy Jackson S3.png` frame viewed: "Thanks for watching", Latest Upload and Best For You boxes, Subscribe, "Next: FrostCast, every Wednesday 9 PM ET". Fits the finale, no Percy episode named. The Latest Upload and Best For You boxes are the YouTube end-screen slots (upload package, not the sheet). No Next Up card used. The Eps 5 and 6 Next Up card names the wrong video and is not used.

## Checks run
- Lint: `stops 24 | cross dissolves 2 | stops with a designed transition 13 of 15 | trailer clips 4 (28.9s)`, RESULT PASS, 0 WARN.
- Em dash count 0. 15 picture stops, 15 different files, every `USE\` file exists, every clip file exists, every P:\ and Sounds path exists, both cam files exist.
- Contact sheets of the 15 chosen pictures viewed: each shows what its line names.
- Clip lengths from frame counts at 23.976 (180, 184, 180, 150 frames); timecodes written at the 24 base like the Clip Scout report.
- Clip Scout report was re-read at its 21:04 save (first read was the 20:48 version): rows for C1, C3, C6, C7 (frames, lengths, shot edges, captions) unchanged, cut files untouched since 20:15; only paths wording and the C5 description changed.
- Not verified: audio (cannot hear), Premiere import and the timeline XML (cannot open Premiere), identity of the goddess in clip C1, whether the Hermes clip (C6) is exact finished-episode footage (clip scout flags both), Disney+ corner marks inside every clip (wwd-rights).
- wwd-rights and wwd-sound not ordered.
