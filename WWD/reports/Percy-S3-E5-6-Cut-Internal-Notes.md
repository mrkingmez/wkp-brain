# Percy S3 EP 5 and 6: cut and sync, internal notes (2026-12-08, assistant-editor, Phase 1)

Scripts, wavs, transcripts: `D:\WKP\scratch\pj56\` (segments.py is the single segment table; build_audio.py, build_video.py, build_xml.py, verify*.py). Copies of XML and CSV are in `D:\WKP\WWD\reports\`.

## Solo isolation
Each solo holds one voice. While KZ talks, WW solo median is -87 dB (p90 -36); while WW talks, KZ solo median is -80 dB. Hard noise gate (-90 dB in silence). L and R of each solo are near identical (dual mono). Stacking both solos does not double anything. Raw sum peaks at +1.14 (clips), so cut.wav and the preview carry a uniform -1.3 dB scale (0.858); XML has no gain change.

## Sync (container time, wavs padded so sample 0 = container 0)
Offset o = two-shot time minus solo time, windowed cross-correlation every 20 s over the whole file, refined with 2 s windows at the steps.
- Winter Wolf: no step. Linear drift 0.3245 s + 1.09e-5 s/s (0.322 at 120 s to 0.364 at 4000 s, 42 ms over the show). Filename 837 ms is not the offset.
- King Z: STEPS, not drift. +0.073 s until solo time about 1752 (step 1751 to 1753, 92 ms), about -0.031 s (slow drift -0.023 to -0.043) until about 3507 to 3514 (step of 101 ms, inside a 9 s KZ silence), then -0.136 s to the end. The first step falls in a removed section. The second is handled by a split at T 3510.0 (KZ silent, solo skips 3 frames). Filename 486 ms is not the offset.
- Slices (frames at 30 fps, solo source frame = two-shot frame minus offset): intro take kz +2 ww +10; show A kz -1, ww +10 until T 2339.5 (frame 70185, inside a 2.8 s WW silence) then ww +11; show B kz -1, then kz -4 from frame 105300. WW split repeats one frame of silence.
- Solo files are 6.5 to 6.9 s shorter than the two-shot but fully cover the cut (cut ends at 3646 s).

## Head and tail decision (from EP 3 and 4)
EP 3 and 4 final: Matt's intro read opens the video as voiceover under the kit Trident intro and trailer clips (0 to about 18 s, faster-whisper on the finished mp4 confirms the voice), two-shot appears at "All right, King, we're back to talk". Tail: goodbye ends 2877.8, Zac's salute about 2878 to 2879, end card at 2879, file 2887 s. Frames viewed. EP 3 and 4 `_final.txt` ends at "Happy belated Thanksgiving, all", raw `_.txt` goes on to chips talk (cut).
EP 5 and 6 head: 0 to 30 s is a StreamYard countdown video (movie quotes, 00:25 clock), present only in the two-shot audio (both solos digital silence), so the "intro music only in the two-shot" case does not arise (it is cut). Intro rehearsal 3:48 to 4:39; take kept 4:43.2 to 4:57.2 (Matt "Percy and Thalia are still reeling...episodes five and six"); Zac says "13 seconds" at 4:59, Matt "let's use it". First "welcome back" 16:16 (Zac: "I was just kidding"), second 29:19.6 is real. Whisper word starts run about 0.2 s early; edges were set from 10 to 30 ms energy tables (gate silence at -90 dB, edges sit 0.15 to 0.3 s inside silence).
Reading choice: if two readings were possible the more-in one was chosen: show resumes at "All right, guys" (29:19.3), not "Welcome back" (about 29:20.4).

## Cuts (source clock, two-shot)
1. 0 to 283.2 (4:43.2). 2. 297.2 to 1759.3. 3. 2814.9 to 2849.1: Matt "who played Annabeth on Purse, oh oops", Zac "pick up from when you say his name", "I'll read myself back in". Start left late on purpose (kept Zac's Flash line up to "in Flash, yeah"), see flagged item. 4. 3646.0 to end. Salute frames: hand to head 3644.1, out 3644.7 to 3645.3, arm down 3645.7 to 3645.9; Matt reaches toward camera from 3646.1.
Read: whole raw transcript (1081 lines) plus the per-speaker word transcript (kz_words.json, ww_words.json, merged.txt). No other spoken cut request found. Both-solo silence over 3 s inside kept ranges: only 55:14 to 55:17.
Left in and flagged: 34:51 splice-a-picture note, 46:29 to 46:54 Flash chatter, 53:12 to 53:47 spoiler or "cut this in" fourth-wall line (Matt refused Zac's hint), 55:14 pause, 57:30 Nico correction.

## Result and checks
Runtime 55995 frames, 1866.5 s (31:06.5); preview 55995 frames, 854x480, 30 fps, 93.8 MB, burned source timecode. Preview duration equals the table to 0.0 frames.
- XML parsed back: 3 V1 clips, 5 clips on each solo video and audio track, no gaps or overlaps, in/out inside source durations, all three pathurls decode to existing files, stereo layout declared, solo video clips enabled FALSE, 4 solo audio tracks (KZ L, R, WW L, R, exploded stereo, L to output 1, R to output 2), no two-shot audio on the timeline.
- Residual lag of each cut stem against the two-shot's own audio for the same span (6 s windows, 16 kHz): KZ 11 windows median -0.6 ms, max 9.1 ms, plus 3 s windows: +10 ms at 1787 s, +2 to +4 ms at 2500 s, -6 to -7 ms after the step. WW 30 windows, median -2.8 ms, max |lag| 20.9 ms (start 1.4 to 21, middle -19.5 to +14.6, end -13 to +8). All under one frame (33.3 ms), frame rounding is the cause.
- No non-voice sound missing: two-shot audio is the solo mix plus a constant +2.8 dB (range 2.6 to 3.1) in all 372 five-second windows, so no trailer or music is present only in the two-shot inside the kept ranges.
- Joins (faster-whisper on the preview mp4 audio, large-v3): start, 14.0 s, 594.2 s, 1069.6 s, 1730.5 s and end, no clipped or doubled word. The 1069.6 s join was also checked on the separate stems because the mix transcript lost the overlapped lines: both stems contain them.
- Not viewed: the preview was not played in a player and no frames of it were pulled beyond encode checks. Premiere import not tested. Nothing heard.

## Open risks
- Start-time convention: XML uses container time for every file (frame n = n/30 s). If Premiere ignores audio start offsets, KZ audio (starts 0.052 s) would sit about 52 ms (1.6 frames) early against everything else, and the two-shot picture (video starts 0.021 s) 0.6 frame off. Cannot test here. If KZ looks early after import, slide KZ audio 2 frames later.
- Audio track mapping in the xmeml (exploded Stereo tracks) is written from the Premiere pattern, not tested in Premiere. No sample xmeml existed on disk.
- Preview and cut.wav have a uniform -1.3 dB scale; transcripts are unaffected.
