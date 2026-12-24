# FrostCast opening, internal notes (not for the Zac sheet)

2026-12-07, ai-filmmaker. Nothing generated, nothing spent, nothing posted, nothing emailed (root delivery rule 2c, main machine; it replaces the spec's older email line).

## Source of truth
Matt's script is a ChatGPT thread, "All Things FrostCast", in 8 screenshots. Reading order: 9edcc8f3, 978b3b97, 09cde736, 78f27add, 243be43d, 1ab0471e, bc5ab4f5, 4371f14c. Only the grey bubbles are typed by Matt; the rest is the reply he forwarded as the brief.
- Quoted lines on the sheet keep every word. Em and en dashes were swapped for commas, periods or "to" (house rule).
- The thread first has CUT TO BLACK plus emblem or title, then "No end title card" and "SMASH CUT". The later one wins.
- A cut-off italic tagline at the top of 09cde736 reads "... Winter calls, and her Wardens answer." Not part of the shots, not used.
- The three numeric root jpgs are board layout examples. 780443781 and 780909904 carry real public figure likenesses; never attach them.
- `WWD_FrostCast_ColdOpen_Production_Guide.md` (the "2" copy is identical) matches Matt's script and supplied the timeline, mix and grade numbers.
- `WWD\reports\Cold-Open-Shot-List.md` is the wrong script (Big Trouble). Its blockers (Warden design, Winter Wolf Express, shots 1 and 7) do not exist in Matt's script: closed.

## Creative calls made (Zac may strike any)
1. Look: soft painted fantasy realism. The guide said painterly, the folder boards say realistic. This sits between and is kinder to real faces.
2. Wardens split into 3A (King Z toast) and 3B (Oracle plus ReelDon): one action per clip, fewer faces per frame.
3. ReelDon's "something suspicious": he is peering at Oracle's maps, then turns to catch the viewer looking.
4. Shot 4 split into pull and nod-plus-sit. The guide dropped "POV begins to sit"; Matt's text has it, so it is back.
5. Timeline 11.0 s: 2.2 / 2.2 / 1.8 / 1.8 / 1.4 / 1.6.
6. Sit happens in video (viewpoint lowers) with a free Premiere fallback.
7. Sign lettering is composited (R14). PNG made in code with Palatino Bold; lettering only, no artwork.
8. Snow overlay is code-made (ffmpeg plus numpy), for the free exterior fallback only. Not watched by a person.
9. No voice-director order: the only voice is one unintelligible shout, recorded by the hosts.
10. Guide prompts were rewritten, not pasted (sign lettering, "No other movement", 4 to 6 attempts all break current rules).
11. No Higgsfield, Elements or Topaz steps (guide is older than the current tool facts).

## ReelDon
Transcripts show "the real Don" as a chat member and collector invited to join from time to time. Three photos in `RealDon\` (one car selfie, two posed profiles) suggest he may have sent them, but no consent is on record. His photos are not used anywhere. WWD-2026-12-07-01.

## Credits and engines
- Date conflict: TASKS 11-30 says credits back 12-20 and more 12-25. Memory `project-ian-ball-stays` 12-04 says about 12-23 and 12-27 ("I think"). Zac's order tonight says move forward on the 20th, so the sheet keeps the 20th and says what to do if credits are late.
- Zac-reported only: Veo 3.1 400 credits for 8 s 1080p (2026-11-25); Kling 4.0 600 per 10 s. 4 s and 720p costs not known. Read at the button.
- Veo 3.1 chosen: only engine with Zac's own evidence, takes first and last frame. Last frame slot looked greyed in his 11-25 photo until another input is set (inferred).
- Untested: whether Veo or Kling accept these likeness start frames; Nano Banana likeness from 3 references; partner model commercial safety NOT VERIFIED (Veo, Kling, Nano Banana are partner models).

## Lint and preflight
prompt_lint: V1 to V6 PASS. preflight: V2 to V6 PASS, V1 WARN PF13 (door state), accepted, the door is meant to stay closed. PF24 INFO only. Logs: `data\firefly-prompt-log\frostcast-open-V1` to `V6`.

## Sound
Pulled to `P:\WWD Kit\FrostCast Opening\Sounds\` (copies). Nobody has listened to them. Adobe library files are cleared per Zac (11-17). `01 wind.mp3` and `05 tavern murmur.mp3` are loose downloads with no license record on disk (05 looks like an Audioblocks file name): confirm the paid plan before public use.

## Files
- Sheet source: `WWD\reports\FrostCast-Opening-Build-Package.md`
- Build script and prompt source: `D:\WKP\scratch\frostcast-open\` (video.py, content.py, build.py; scratch is gitignored)
- Output folders for Zac: `L:\Winter Wolfs Den review show\New opening short\BUILD\`

## Music (music agent, 2026-12-07)
Full report: `scratch\frostcast-open\music.md`. Midnight Tale: title, instruments and BPM from incompetech's catalog feed, the track page did not load, nobody has heard it. No owned track confirmed as a fit (`P:\Sounds\Music\acoustic-loop-10_zyj2_N4u.mp3` is temp only). The guide's muffle values (400 Hz, -22 dB) are on the sheet; music agent suggested 500 to 700 Hz and 8 dB for the music alone, set by ear.
Made-to-order option, not on the sheet, NOT run, needs Zac's yes (ElevenLabs Music, 30 s, instrumental; plan terms say Individual Use Only, open question; cost not retrieved):
"Subdued medieval fantasy tavern music, instrumental only. A solo lute plays a gentle plucked pattern in D Dorian at 80 BPM, with a soft low fiddle answering in short quiet phrases. Sparse, warm, close and dry, like two players in a small wooden room. Begin already in the middle of the tune and keep the same level and density to the last second."

## Stills (graphic-design, 2026-12-07)
Full notes at the end of `scratch\frostcast-open\still-prompts.md`: legs and boots invented (no photo shows them), no smiling photo of Zac so the grin is a guess (one smiling selfie as reference three is the first fix to try), ages written as forties, all stills untested on Nano Banana. Lint 24 of 24 PASS, all under 730 characters, preflight warnings are side words only.

## Checker pass 1 (2026-12-07)
FIX LIST of 5, record `scratch\checks\frostcast-open-check-2026-12-07.md`. Video fixes applied in `video.py`; still fixes (PIC1 hinge side, PIC7 standing eye level, PIC8 pivot end position) sent back to graphic-design.
Creative call added: Matt's "Camera advances" during the chair pull is held off until the ending (viewpoint lowers to the seat), so the pull is one clean action with a still camera.
Quoted lines also show Matt's inner double quotes as single quotes ('about damn time').

## 2026-12-23, 30 second rebuild (ai-filmmaker)
- Zac's 16 pictures in New opening short are canon. Costume words now follow his sheets (Winter Wolf bald, KingZ grey fur collar, Oracle brass lens, ReelDon brown hood). His ReelDon sheets show a face; the shots keep it in shadow (WWD-2026-12-07-01, record only).
- Same beats, longer: 4,4,4 | 4 | 4 | 4,3,3 = 30. Added: walk into the room (PIC3 to P1) and approach to the table (PIC7a to PIC7). PIC6b is now an end frame.
- Watch: PIC2 shows the sign edge-on and cut at the top, so V1 may redraw the sign and its lettering (F3). Fallback is a slow push on PIC1.
- Credits (Zac's readings only): Veo 3.1 1080p 400 per 8 s; Kling 4.0 600 per 10 s, 1,800 per 30 s. Veo 4 s and Fast not on file.
- Music: Midnight Tale was flagged by the music agent 12-07 as Content ID pre-registered. Recheck before it plays on a live stream.
- Still text by graphic-design: scratch\frostcast30\still-prompts-30.md. Previous package copy: scratch\frostcast30\bak. Not checked: docx opened in Word, any generation.
- PIC9 dropped after checker pass (unused). PIC2 sign to be patched from PIC1 before video.
