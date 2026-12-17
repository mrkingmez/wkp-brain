# Percy S3 EP 7 and 8: cut and sync, internal notes (2026-12-14, assistant-editor)

Scripts, wavs, probes: `D:\WKP\scratch\pj78\cut\` (segments.py is the single segment table; build_audio.py, build_video.py, build_xml.py, sync2.py, probe.py, edges.py). Copy of the XML and the segment CSV are in `D:\WKP\WWD\reports\`.

## What the first-pass txt is
`Percy Jackson Season 3_ Episode 6 & 7 - Villian Arc Complete_.txt` (Premiere transcript, 235 blocks, 30 fps, ends 31:53.33) is NOT a raw transcript. It is the transcript of Zac's already-trimmed first-pass sequence. Mapping, found by short probes (14 s windows, 3-word match against the txt, every 60 s plus bisects):
- Mix = txt + 512.6 to 512.9 s (about 8:32.7) from txt 0:00 ("Ever feel like the weight of the world's") through mix 2404.2 ("pointlessly dragged"). 32 probes, all within +-1 s of 512.6 (a 14 s probe has about +-0.5 s noise; block times inside a txt block are interpolated).
- After that the shift is +517.7 (mix 2409.1 on): Zac's pass removed Matt's aside 2404.3 to 2409.2 ("So technically it actually falls on Monday. So yeah. I don't know what I want to do it, but").
- Then +544.9 (mix 2449.8 on): his pass removed 2423.4 to 2449.8 (Matt on the series star walking back season four comments, "it is what happens next, literally from a book series that came out in 2012", "you know how people do, King").
- The first-pass sequence ends at "see you then" (mix 2457.8). Mix runs to 2537.25 (42:17.25).
- Where the "extra" 10:24 (42:17.25 minus 31:53.3) comes from: 8:32.7 head cut before the pass starts, 5 s aside, 26.4 s star-comments, about 79 s after the goodbye (post-show talk: "alright that would be the end", old end music, recording cue). Sums to the second.
- The first-pass txt still carries 1:17 of pre-show talk at its head (txt 0:16 to 1:17 = mix 8:46 to 9:50: "yeah yep all right", the episode titles, "ready to chit chat", scratchers drinks pens hats, pre-game checklist). Cut here per the EP 5 and 6 method.
- Speaker labels in the txt are useless (Speaker 1 to 6, Speaker 1 is Matt). Not used.
- No edit cue in the whole txt (grepped cut, edit, splice, pick up, start over, redo, strike, trim, retake): the only hits are "strike down", "Empire Strikes Back", "Strike that" (a correction on air), "trimmed that" (a show line). No spoken request to cut anything.
- Body check: both-solo silence over 1.2 s inside the kept ranges only at 1108.6, 1156.1, 1940.1, 1991.3 to 1993.7 (2.4 s, Matt hunting a name), 2006.7. Nothing else to trim.

## Scope note (transcriber rule)
The order bars running the transcriber on the raw mix. I did NOT run wwd-video-transcriber on it and no raw-mix transcript exists. I used faster-whisper large-v3 on short windows of the mix only to locate cut edges and align the txt (probe.py: about 32 windows x 14 s, plus 14 windows of 6 to 95 s at the head, the two tail joins and the post-show tail, roughly 12 minutes of audio total, all in scratch, nothing written to L:). The cut transcript is made from the cut audio only.

## Sync (container time; wavs padded so sample 0 = container 0)
- KZ audio stream starts at 0.106 s in its container (the other streams start at 0 or 0.021 s video). kz48.wav was padded with 0.106 s before use (kzp48.wav, kzp16.wav). Unpadded this would be 3 frames wrong.
- Offset o = two-shot minus solo, windowed correlation (8 s and 12 s windows, +-0.6 s search). Winter Wolf: linear drift 0.0410 + 1.01e-5 s/s (0.046 at 512 s to 0.066 at 2450 s), so 1 frame until 888.7 s (frame 26661, inside a WW silence 888.2 to 889.2) then 2 frames. King Z: STEP, not drift. -0.201 s (-6 frames) until about 1550 s, -0.307 s (-9 frames) after about 1566 s (padded solo; 100 ms step inside a 16 s KZ silence, split at 1558.0 s = frame 46740). Filename offsets (450 ms, 851 ms) are not the offsets.
- Slices (frames at 30 fps, solo source frame = two-shot frame minus offset): see `Percy-S3-E7-8-segments.csv`.

## Cut decisions (two-shot clock)
1. Intro take 512.30 to 526.47: starts in digital-silence (both solos below -78 dB) 0.14 s before Matt's first sound, ends 0.27 s after "season three" with both solos silent. Excludes Zac's "Yeah, yep" at 528.9.
2. Show 595.63 to 2404.30: starts in the 595.49 to 595.70 gap (WW -67 to -74 dB) between "there we go" and "hey"; ends in Matt's 2404.26 to 2404.37 silence after "dragged".
3. 2409.47 to 2423.40: starts at the onset of Matt's "I think" (2409.48, WW -25 dB). Zac's solo is active at 2409.3 to 2409.6 (about -33 dB, an interjection) so the join sits in overlapping speech: check by stem. Ends in Matt's silence after "what we do here" (2423.34 to 2423.58).
4. 2449.83 to 2458.40: starts in Matt's silence (2449.82 to 2449.88) before "anyways"; ends in silence after "see you then" (WW -100 dB from 2458.14).
Not extended to Zac's finger raise at 2459 (frames pulled at 2455 to 2464: no salute here, unlike EP 5 and 6; Matt looks down and reaches at 2458 to 2462).
Zac's own two first-pass trims (cuts 3 and 4 in the list) were followed, not re-added. Cut 4 removes a Matt on-air comment (series star, season four); flagged to wwd-director and to Zac in the cut list.

## Open risks
- Start-time convention: XML uses container time for every file. If Premiere ignores the KZ audio start offset (0.106 s = 3.2 frames), his voice sits about 3 frames early against everything else. Cannot test here. If it looks off, slide KZ audio 3 frames later. WW audio and the two-shot start at 0 (video 0.021 s, under a frame).
- Audio track mapping in the xmeml (exploded stereo tracks) is written from the EP 5 and 6 pattern, not tested in Premiere.
- cut.wav and the preview carry a uniform scale of 0.9136 (-0.78 dB) because the raw sum of both solos peaks at +0.6 dB over full scale; the XML has no gain change.
