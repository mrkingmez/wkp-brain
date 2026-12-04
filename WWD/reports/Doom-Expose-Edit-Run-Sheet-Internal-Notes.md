# Doom Expose Edit Run Sheet: internal notes (agent-facing, not for Zac)

Built 2026-12-02 by wwd-run-sheet for wwd-director. Sheet: `D:\WKP\WWD\reports\Doom-Expose-Edit-Run-Sheet.md`. Timing list: `L:\Winter Wolfs Den review show\EXPOSE\Doom\export\Doom-Expose-Timing-List.csv`.

## How it was built
- Generator and data: `D:\WKP\scratch\doom-rs4\` (`plan.py` is the data file, beat to items; `layout.py` timing; `build.py` and `finalize.py` write the md and csv; `notes.py` writes this file). Edit plan.py, run `python finalize.py`, rerun the lint, convert the docx.
- Timing: ACCENT voice file, 2,825 words, 60 paragraphs, 5 parts, 117 wpm, no pauses or part breaks counted, sting 6 s in front, end card 12 s behind. Voice end 1454.72 s, estimated total 1466.72 s (24:27). Beat starts are the word index of each beat's first words in the draft 07 spoken stream, mapped to the accent file by sequence alignment (3 words differ, no drift).
- Search words use the draft 07 spelling (not the accent spelling) so Premiere's transcript will match; each phrase is unique in the whole spoken stream and no two stops share one.
- Beat table source: `D:\WKP\WWD\reports\Doom-Expose-Asset-Check-Pictures.md` (152 beats). Beat 122 folded into 121, 42b merged into 42.

## Proofs run
- Every path in the csv exists on disk (picture, clip, card, owned plates, sting, outro): checked by script, 0 missing.
- No file twice across the picture track: 0 duplicates.
- Picture track gapless from 0.000 to 1466.720 s, duration equals end minus start on every row. The outro row (type music) sits on top of the end card, audio only.
- All 151 beat rows (152 minus the folded 122 line) fall inside a stop: 0 uncovered. Table visuals left out on purpose: Doom-06 and Doom-25 (flagged), Doom-07 (would sit back to back with 08), Doom-12 and Doom-27 (Part 3 cap of 6 per source); their lines have a picture.
- Clips: 23, 156.65 s, each 6.0 to 8.0 s, none back to back, none of 06, 09, 17, 23, 25, 26, 32, 47. Per source video: SDCC recap 2, Special Look 2, Official Trailer 1, 60 Years 2, Part 1 5, Part 2 4, Part 3 6, Pull List 1 (cap 6).
- Cross Dissolve 3 (Werner panel, Tribunal bargain clip, Doom and Reed clip). Hard cut 2. No move twice in a row (script check). Every designed stop has its own paired sound from the Doom Sounds folder and every sound file exists.
- No em dashes, and no picture is called a still in the stop lines.

## Lint and which flags do not apply to a faceless expose
- Only one kind of FAIL appears: 'picture on screen N s, limit is 7 s'. The 7 s cap is the review rule (WWD\CLAUDE.md 2026-10-19). Zac's ruling for this faceless expose is up to 10 s (aim 5 to 8), so those FAILs do not apply. The stops that DO break the 10 s ruling are listed below and the worst under Still open in the sheet.
- Cross Dissolve limit (3) passes. Designed share passes (168 of 181 stops that carry an In and an Out). No repeated neighbor transition.

## Pictures held longer than 10 s (all)
- Stop 93: 28.2 s, `doom-secretwars2015-9-cover.png`, beat 80
- Stop 163: 26.7 s, `doom-panel-ff48-galactus.png`, beat 138
- Stop 133: 21.5 s, `doom-panel-ff-vol3-54-doom-delivers-valeria.png`, beat 116
- Stop 32: 19.5 s, `doom-strange-triumph-torment-cover.png`, beat 30
- Stop 96: 17.9 s, `doom-panel-sw2015-4-strange.png`, beat 83
- Stop 105: 16.4 s, `doom-panel-infamous1-armor-flight.png`, beat 92
- Stop 136: 15.4 s, `doom-ff-vol3-67-unthinkable-cover.png`, beat 119
- Stop 164: 14.9 s, `doom-panel-squirrel-girl-marvel-super-heroes-v2-8.png`, beat 139
- Stop 22: 12.8 s, `doom-panel-ffannual2-college-experiment.png`, beat 19
- Stop 117: 12.7 s, `doom-panel-owud2-doom-valeria.png`, beat 104
- Stop 98: 12.3 s, `doom-secretwars2-1-cover-beyonder.png`, beat 84
- Stop 109: 12.3 s, `doom-one-world-under-doom-1-cover.png`, beat 96
- Stop 14: 12.0 s, `doom-panel-ff5-prisoners-splash.png`, beat 11
- Stop 145: 11.8 s, `doom-ff6-cover.png`, beat 126
- Stop 143: 11.8 s, `doom-panel-spiderman-asm5.png`, beat 125
- Stop 144: 11.8 s, `doom-spiderman-1994-animation.png`, beat 125
- Stop 132: 11.8 s, `spare-ff198-cover.png`, beat 115
- Stop 150: 11.8 s, `doom-ironman-150-cover.png`, beat 129
- Stop 18: 11.7 s, `doom-panel-father-werner-books-of-doom-1.png`, beat 14
- Stop 157: 11.5 s, `doom-captain-america-12-2026-cover.png`, beat 135
- Stop 158: 11.5 s, `spare-art-fortnite-vs-cap.png`, beat 135
- Stop 28: 11.5 s, `doom-panel-sw2015-3-scarred-face.png`, beat 26
- Stop 153: 11.5 s, `doom-panel-doomwar1-vibranium.png`, beat 132
- Stop 126: 11.4 s, `doom-panel-books6-latveria-march.png`, beat 111
- Stop 65: 11.3 s, `doom-panel-bloodhunt5-strange-doom.png`, beat 58
- Stop 66: 11.3 s, `doom-doctor-doom-2019-1-cover.png`, beat 58
- Stop 35: 11.2 s, `spare-panel-doombot-books6.png`, beat 33
- Stop 34: 11.2 s, `doom-books-of-doom-1-cover.png`, beat 33
- Stop 161: 11.0 s, `doom-panel-ff60-supreme-being.png`, beat 137
- Stop 162: 11.0 s, `doom-ffrotss-street.png`, beat 137
- Stop 57: 10.8 s, `doom-ff23-cover.png`, beat 51
- Stop 97: 10.8 s, `doom-secretwars2015-5-cover.png`, beat 84
- Stop 111: 10.8 s, `doom-avengers1-cover.png`, beat 98
- Stop 181: 10.8 s, `doom-doomsday-poster-stained-glass.png`, beat 149
- Stop 23: 10.3 s, `doom-ff86-cover.png`, beat 20
- Stop 100: 10.3 s, `doom-emperor-doom-cover.png`, beat 87
- Stop 176: 10.3 s, `doom-marvel-future-fight-throne-doombots.png`, beat 147
- Stop 83: 10.3 s, `doom-infinity-gauntlet-1-cover.png`, beat 72
- Stop 84: 10.3 s, `doom-panel-ig4-cosmic-beings.png`, beat 72
- Stop 26: 10.2 s, `doom-panel-books4-monks-armor.png`, beat 24
- Stop 90: 10.2 s, `doom-panel-sw1984-12-beyonder-reclaims.png`, beat 78
- Stop 31: 10.1 s, `doom-avengers-assemble-animation.png`, beat 29

## Not verified
- Identified by the Fandom file name only: Secret Wars (2015) #4 Strange panel, Secret Wars (2015) #8 Thanos panel, One World Under Doom #9 shards panel, One World Under Doom #2 Doom and Valeria panel, Avengers #332 Doombot panel.
- Unheard: every sound file, the sting and the outro (loudness numbers are earlier measured values). I cannot hear audio or open Premiere. Motion amounts, transition frames and sound levels are starting values.
- The 19 pictures placed from `_spare` are in `Doom-Expose-Picture-Manifest.md` with sources but not in pictures-tags.md. wwd-pictures may want tag rows.
- USE pictures not placed (6): doom-ff2015-doom-closeup, doom-ff2015-doom-face, doom-ffrotss-metal-face, doom-secretwars1984-10-cover, doom-panel-secretwars2015-2-thor-corps, doom-thor-jim83-cover. No honest line for them.
- Transition kit: 36 Modern Transitions moves. wwd-vfx paired 18 in `Reports\Doom-Transition-Pairs.md` (read). I added 19 more moves paired to the unused sounds in the Doom Sounds folder (Mosaic, Star Wipe, Burn Alpha, Blur Dissolve, Push, Roll, Light Sweep, Solarize, Radial Blur, Glow, Light Leak, Louver, Travel, Flip, Fold, Block, Phosphor, Wave, Chroma Leak). Names come from premiere-transitions.md (Adobe Help Center list, 2026-10-14); folder names on Zac's build may differ. The Pop Motion rimshot pair is not used as a transition, the rimshot is a spoken-joke sound effect once.
- Percy Jackson plug uses `P:\WWD Kit\Cards\Next Up - Percy Jackson Season 3 (MP4).mp4` (6 s, owned, wwd-vfx 2026-11-19) and the title plate `P:\WWD Kit\Percy Jackson Intro\Intro - Percy Jackson S3 Firefly Title (final frame).png` (Firefly-made). The plug is conditional on that review being live (see the draft 07 RECOMPUTE note).
- Optional low music bed from the music file: NOT placed (music is intro and outro only, Zac rules).

## 2026-12-03 rebuild on the 10-minute Script C (wwd-director)
- Picture track and run sheet rebuilt on the 1,368-word cut. 93 stops: 6 s sting, 11 clips (74.0 s), 76 pictures, 5 cards. Voice end 9:52 at 140 wpm, end card to 9:58.3. Old v1 and its lists are backed up in `scratch\doom\backup\`.
- Timings do not count the script's (beat) pauses. The real voice will run longer than 9:52. If it passes 10:00, trim the end card then the longest pictures.
- `lint_run_sheet.py` FAILS this sheet (36-stop cap and 7 s picture limit are review rules). Faceless expose rules apply (10 s limit), the old sheet was accepted on that basis. Longest picture is 10 s (stops 66, 71).
- 25 beats fit loosely. Their 2 to 3 alternates are in the `alternates` column of `Doom-Expose-Timing-List.csv`. Weakest: the Vader beat (card plus 2005 promo art), the Squirrel Girl first-appearance cover (not found, panel used), Secret Wars 9 panel on "Reed standing in front of me".
- No Spider-Man beat survives in Script C, so the three Spider-Man pictures are unused. No new clips pulled, Chrome and IMDb not used.
- Percy Jackson clause in the Den section is true only once that review is live. Next Up card is the season 3 card.
- Frames checked at about 20 spots, motion checked on all 76 pictures (frame diff), 0 fails. Sound and voice not placed (not in scope).
- New pictures from Marvel Fandom (4), sources in the asset list and rights note.

## 2026-12-03 evening: Zac's picture-track review (wwd-director)
- Next Up card (old stop 89) removed. The spoken line "Their latest, Percy Jackson, season three, episodes three and four" is still in Script C, so the picture stays on the voice: the WWD logo stop now ends 9:22 (9.9 s) and the Percy season three title plate runs 9:22 to 9:32 (9.7 s). Total unchanged, 598.3 s (9:58.3), 92 stops, 4 cards. If Zac also wants the Percy line cut from the script, the track shortens by about 5.6 s (script-room job, then re-time).
- Transition glitch found by frame-diff and frame pulls (stop 80 to end): (1) ffmpeg `distance` approximation made black blobs eat the picture (Vader card in, end card in, 4 more earlier); (2) `hblur` ended on a smeared frame then popped sharp (stop 83); (3) `fadewhite` for Flash Impacts hit full white in 2 frames (stop 85); (4) the Next Up card said SEASON 3 EPISODE 1 while the voice says episodes three and four (gone with the card). Fixed in the preview map only (`asm3\common.py` in `scratch\doom-v3\`): distance, hblur and Flash no longer used; adjacent repeats (stops 51 to 55) removed. Kit names, frame counts and sounds in the run sheet are unchanged except the Zoom Blur use count.
- Not changed, report only: the same 10-move cycle (Directional Blur, Chaos, Flash, Panel Wipe, Page Peel, Clock Wipe, Zoom Blur, Stretch, Split, Mirror) runs at stops 3 to 12, 43 to 52 and 83 to 92; 10 fadewhite-family light flashes remain from Flare, Glow, Light Leak by design.
- Backup of the pre-change render, timing lists and run sheet: `D:\WKP\scratch\doom\backup\2026-12-03-before-nextup-cut\`. Working files: `D:\WKP\scratch\doom-v3\`.

## 2026-12-03 night: Percy plug cut (Zac ruling, wwd-director)
- Script C: cut "Their latest, Percy Jackson, season three, episodes three and four." and "Tell no one." (1,368 to 1,355 spoken words, 9:41 at 140 wpm). The Percy title plate stop (old 88) is gone, so the WWD logo stop (87) now carries the rest of the Den paragraph, 9:12 to 9:26 (14.0 s, over the 10 s faceless limit, slow pull out, flagged on the sheet). Old stops 89 to 92 became 88 to 91, shifted 5.571 s earlier. Run sheet stops 91, picture track 17,781 frames, 592.700 s (9:52.7), voice end 586.7 s, end card 6 s. Backup of everything before the cut: `scratch\doom\backup\2026-12-03-percy-cut\`.
- Percy files `Next Up - Percy Jackson Season 3 (MP4).mp4` and the S3 title plate are no longer used by this video. Asset list and rights note still list them (not edited, Zac said change nothing else): trim those lines on the next asset-list pass.
- Roar: "I am Doom!" is now "I am Doom." with the direction "low, slow, certain, a threat not a shout". FOR VOICE-DIRECTOR: ElevenLabs paste text on disk (`EXPOSE\Doom\Reports\Doom Script C - ElevenLabs Paste Text*.txt`) is from an older draft and still holds the Percy line and any roar tag; regenerate it from the current script and write the roar as a low, slow, menacing delivery (no shout tag, no caps, v3 tags like [low] [slowly] [menacing] style, voice-director's call). Not built here, voice not generated.
- Stale internal notes in the script comment block (section 10 map line "Tell no one", NEEDS FACT CHECK Percy item, SURVIVED list) are history from draft 08. script-room flagged them as housekeeping, not spoken.
- Seam checks: frame pulls at 551.9/552.4 (Den card to logo), 565.9/566.4 (logo to poster, Stretch), 574.9/575.4, 580.3/580.8 (Split), 586.5/587.0 (clip), 592.5 (end card). Diff scan 548 to 592.7: only the designed transition frames spike (566.0 to 566.2, 580.5 to 580.6), min luma 1.4 is the Den card's own dark start, no black blobs, no white flash.

## Date line swap, 2026-12-04 (wwd-director, Zac ruled)
- Cold open "Less than three weeks from now" changed to "Less than two weeks from now", only those words. Files: Script C md and docx (D: and L: copies), Edit Run Sheet md (stop "Said" line) and docx (D: and L: copies), voice-build source.txt, then build.py rerun (Paste Text, Paste Text ACCENT, Audition Lines regenerated in L:\...\EXPOSE\Doom\Reports\). Script B retired, untouched. Picture track untouched.
- Fact check: Doomsday opens Friday 2026-12-18. On 2026-12-04 it is exactly 14 days, so "less than two weeks" is NOT literally true on the 4th. It is true from 2026-12-05 (13 days) through 2026-12-17. Record day must be 12-05 or later; Zac accepted the 4th as close enough. From 12-11 it must become "next week" (12-18 itself: "today").
- Checks: build.py word diff PASS (1360 of 1360), parts 3221/2140/2027/1359 plain and 3185/2095/2000/1335 accent, all under 5,000. slop_check exit 0 on Script C.
- Not changed (still say "three weeks", not in the order): Script A docx, Upload Package Idea docx, Doom ElevenLabs Voice Settings docx, Doom Everything To Do docx, Doom-ElevenLabs-Voice-Internal-Notes.md. Edit on request.
