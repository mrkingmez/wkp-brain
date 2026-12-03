# Percy Jackson and the Olympians Season 3, Episodes 3 and 4: Rights Note (wwd-rights, 2026-12-03)

**This is a risk flag, not legal advice.** Fair use is decided case by case. A Content ID claim, a Disney takedown or a strike can still happen on any item below, and nothing here promises otherwise. Any real legal question goes to an attorney, not to me.

Internal note for wwd-director. Basis: the FINAL edited-cut transcript (47:57) plus the run sheet as planned (40 stops). **Zac's actual Premiere timeline and the export are not available** (the mp4 is still rendering, I did not open or probe anything in the movie folder root). So the cut is rated AS PLANNED. Items that depend on his real placements are marked "depends on placements". I did not listen to anything.

## What the video holds (counted by me)

| Group | Count | Basis |
|---|---|---|
| Pictures in `USE\` | 64 PNG (plus `pictures-tags.md` = 65 files). Kinds from the tags file: 39 FRAME, 23 STILL, 1 poster, 1 book cover | awk on the tags rows, ls |
| Pictures PLACED by the run sheet | 26, all different files, all found in `USE\` (script check). Kinds: 13 STILL, 12 FRAME, 1 book cover. Poster not placed | script: 26 paths, 26 unique, 0 missing |
| Pictures in `USE\` but not on the sheet | 38 (27 FRAME, 10 STILL, 1 poster). 26 + 38 = 64 | script |
| Picture holds | 24 at 4 s, one 5 s (stop 27), one 6 s (stop 31). Longest 6 s, rule is 7 s or less. About 107 s of pictures | run sheet |
| Clips | 5 (E, G, D, C, B), **39.55 s** (8.01 x 4 + 7.51), all muted copies, all from ONE Disney video | run sheet stops 12, 15, 19, 35, 36, Clip-Placements |
| Sound files | 48 transition sounds (S02 to S30) plus 3 gag cues (C1 Bonk, C7 fall, C8 fireworks) | run sheet, sound folder README, `fun.py` build script |
| Music | Intro sting (owned 6 s mix), outro `Main Channel Theme` 0 to 18 s | run sheet stops 1 and 40, Music report |
| Cards | End card 12 s, Next Up Eps 5 and 6 6 s | Kit report |
| AI-made | Veo 3.1 intro video, 8.0 s trimmed to 6 s | below |

**Clip exposure (report, not a fail).** 39.55 s is about 1.4 percent of the 2877 s runtime and 2.0 percent of its source (Official Podcast 304, 1970 s). All five clips come from that one source. Rule 12 has no total cap (Zac 2026-11-19). The two weakest-tie clips from the first plan (A and F) are off the sheet, so F (behind the scenes) and the clip without corner marks are gone; every remaining clip carries the marks.

## Rating table (as planned)

| # | Item | Rating | Fact it rests on |
|---|---|---|---|
| 1 | 5 clips, 39.55 s | MEDIUM | each 7.51 to 8.01 s (rule 6 to 8 s, 12 max: PASS), one shot each, muted (Premiere Ready files are video only), never back to back (E, G, D far apart; C and B about 25 to 30 s of speech apart in the final transcript). Full continuous shots from Disney's own channel, so a Content ID match on the picture is possible. Depends on placements |
| 2 | Show logo (top left) and Disney+ mark (top right) burned into all 5 clips | MEDIUM | Clip-Placements section 2 (marks on every clip but F, which is dropped). Rule 13 is not met in the strict sense. I viewed two placed frames from the same source family, both show the logo and the Disney+ mark. Do NOT crop, blur or cover the marks: whether that adds exposure (17 U.S.C. 1202) is the open attorney question WWD-2026-11-27-01, not answered, not guessed |
| 3 | Clip ties to host lines | FLAG (low) | all 5 anchor phrases exist once in the final transcript: E "elite Huntress" 13:08, G "Pegasus that Dionysus" 15:52, D "only person he knows" 18:48 (transcript garbles the names), C "gasping for air" 42:05, B "gets up from his game" 42:52. D and B are the weakest ties (boy and girl identified by costume and look only). C and B sit in the Bianca death sequence: plan is hard cut, no sound, no picture over them. Depends on placements, in-points are word-position estimates |
| 4 | 12 frame grabs from official Disney video, held 4 s as pictures | MEDIUM | footage, not press stills. Sources: 6 from the trailer, D23 teaser and featurette, 1 from Demigod Diaries 303, 2 from Podcast 303, 3 from Podcast 304 (the same video the clips come from). The logo and Disney+ mark are in frame (viewed 2 of the 12: Mr. D trailer frame also shows the Hulu mark, Annabeth podcast frame). 27 more frame grabs sit unplaced in `USE\` |
| 5 | Atlas still, TV Insider article, credit Disney/David Bukach | MEDIUM | a third-party outlet republished a Disney photo, not the press kit. The clean 1014x570 file is used, not the watermarked one. TV Insider and Disney terms for it not retrieved. Swap candidate: a D23 teaser frame |
| 6 | 5 stand-ins from other seasons placed: 3 Season 1 (Hades, Poseidon, Hermes), 2 Season 2 (Clarisse, Tyson) | MEDIUM | each sits on a line naming that character, but none is an image of the work under review. Do not add text calling any of them Season 3 |
| 7 | 6 Season 3 press stills placed (Percy and Thalia, Grover, Annabeth, Luke, Artemis group, Percy and Nico) plus 1 IMDb or TMDb episode still (Talos legs) | LOW to MEDIUM | Disney press kit captions on file for the 6. The Luke still is Luke by caption but its episode is unconfirmed (tags file). IMDb and TMDb image terms not read |
| 8 | Book cover (The Titan's Curse, stop 17, 4 s) | LOW | publisher art, commentary |
| 9 | Poster | PASS (not placed) | in `USE\` but not on the sheet. If Zac adds it, hold 7 s or less |
| 10 | Veo 3.1 intro video (AI) | FLAG | `Firefly source - approved Veo 3.1 clip (no title).mp4` 8.000 s, encoder tag Google (ffprobe 2026-12-02). Title version dated 2026-11-26. The plan or account that made it is NOT KNOWN on disk. Needs YouTube's altered or synthetic content box. Depends on placements: the transcript has speech from 00:00:00:00 with no lead-in gap, so I cannot tell from it whether the intro is in his cut |
| 11 | Intro audio | PASS on the plan | sheet uses the silent title mp4 plus the owned 6 s wav. ffmpeg: the silent mp4 carries a track at -91 dB (digital silence). The `(MP4)` and `(music alt A)` intro versions carry audio of unknown origin (the first measures -23.5 dB mean, -2.4 dB peak); if either reaches the edit, rate it like an unnamed-origin music track |
| 12 | Intro sting wav (owned mix) | FLAG (low) | same 1,152,280-byte file in the intro kit and the EP 3 and 4 sound folder. Built from Adobe SFX (cleared by Zac 2026-11-17) plus Adobe Music-tree one-shots (OrchGong10-Dhit, OrchHits01-C, HornsE05) with no license file on disk. Content ID risk low (one-shots, no tune) |
| 13 | Outro `Main Channel Theme.mp3` (L:, file date 2022-03-24, 0 to 18 s) | FLAG | catalog calls it the channel theme. Origin (tool, plan, library) is NOT KNOWN on disk and Zac has not answered it (same question open since Eps 1 and 2, repeated in the upload package). Not blocking if Zac names a clean source. HIGH if free-tier or lapsed Suno, a library track needing credit, or a soundalike |
| 14 | "Tide of Heroes" and the ElevenLabs intro and outro cuts | PASS on the plan | neither the sheet nor the Music report uses them. The transcript has no music words, so it cannot confirm. If either reaches the export it becomes blocking |
| 15 | 48 transition sounds and gags C1, C7, C8 | PASS on Zac's call | the build script `fun.py` reads every transition source from the Adobe SFX tree (`P:\Sounds\Sound FX\Adobe`), none from the Music tree, no loose mp3, no Audioblocks. All 48 copies are in the sound folder. Gag sources are Adobe SFX paths in the Sound-Plan. I did not match each of the 48 file names to the P: index. Adobe terms not read by me. Rimshot03 (Music tree) is no longer on the sheet |
| 16 | Like and Subscribe (stop 39, 48:08) | FLAG | sheet says Zac's own clip. No path or origin on file. If it is the Eps 1 and 2 overlay, its Read Me needs credits and its sounds are CC BY 3.0 (credit block in the Eps 1 and 2 note). Anchor line is in the final transcript at 47:30 |
| 17 | End card and Next Up Eps 5 and 6 | PASS (low) | Kit report viewed frames: text and borders only, no Disney logo, rating, date or film image. Stinger audio built from Adobe SFX. Next Up title is a low-confidence guess (accuracy, not rights) |
| 18 | Host cams (StreamYard) | PASS | Zac's and Matt's own footage |
| 19 | Upload package (draft exists, md and docx) | PASS with note | film material line says "five short muted clips (about 40 seconds in total)", which matches 39.55 s. AI line names "Adobe Firefly (Veo 3.1)", unconfirmed. The fair use disclaimer is the last block of the description (Section 2) and Section 10 points to it; Sections 8 to 10 follow the description. It states no picture count |
| 20 | Final transcript against the plan | PASS | all 40 run-sheet search phrases are in the final transcript: 32 verbatim, 8 reworded by the transcriber and confirmed by key words (pan flute, Luke running, page count, Copeland, Talos one point, foot coming down, little piece to Annabeth); the intro stop has no spoken anchor. Times shifted, so the sheet's times are stale |
| 21 | Zac's actual timeline and export | NOT AVAILABLE | render in progress. Every count above is the plan |

**COUNTS: HIGH 0. MEDIUM 5 (1, 2, 4, 5, 6). LOW to MEDIUM 1 (7). LOW 1 (8). FLAG 5 (3, 10, 12, 13, 16). PASS 8 (9, 11, 14, 15, 17, 18, 19, 20). NOT AVAILABLE 1 (21). Total 21 items.** Item 13 becomes HIGH if the theme is free-tier or lapsed Suno or a soundalike. Items 11 and 14 become blocking if that audio reaches the export.

## Tone note (not a rights call)
Clips C and B and pictures at stops 31 and 37 sit in the Bianca death sequence. The sheet keeps that zone plain: hard cuts, one slow dissolve, no sound, no sticker. Nothing here changes that.

## Not claimed
Faces beyond the tags file; whether any placed picture has a baked-in copyright line (viewed 2 of 26 at full size this job, plus 4 earlier; none showed one); spoken-fact accuracy (no Eps 3 and 4 facts file read); whether the 8 s clips were trimmed shorter in his timeline.

## Lines for the description (above the fair use disclaimer, which I never reword)
- **Film material line (as in the package):** `Film stills, press photos, trailer and behind-the-scenes frames, a book cover and five short muted clips (about 40 seconds in total) from Percy Jackson and the Olympians (Disney+) are used for commentary and criticism. All rights belong to their owners.` Re-check against the export.
- **AI line:** `The intro video was made with <the tool Zac actually used>.` Delete it only if the code-made Trident Tide intro is used.
- **Credit block:** only if the Eps 1 and 2 Like and Subscribe overlay is used.
- **AI disclosure at upload:** YES for the Veo intro, tick YouTube's altered or synthetic content box. The form's own wording wins over my read.
- Do not imply an official Disney clip or endorsement. Thumbnail is Matt's, and a Disney still on it needs its own check.

## What only Zac can resolve
1. **Name the source of `Main Channel Theme.mp3`** (tool and plan, or library and receipt). If it cannot be named, swap to a music-agent pick.
2. **Tick YouTube's AI box and name the tool for the Veo intro** (plan and commercial-use terms, screenshot into the movie folder), or use the code-made Trident Tide intro. Use only the silent intro mp4 plus the owned wav.
3. **When the export is done, send the timeline or export** so I rewrite every plan count (clips and seconds, which 5 clips, picture count against 26, music and sounds actually used, the Like and Subscribe clip's origin). Until then do not crop or blur the Disney marks (attorney question WWD-2026-11-27-01).

Smaller: say whether the Adobe Music tree is covered by your 2026-11-17 call (3 intro parts), Atlas keep or swap, and where the Like and Subscribe clip came from.

## Attorney question
None new. WWD-2026-11-27-01 (cropping or hiding a service's corner marks on promo footage) applies only if someone crops the clips or frames.

## For wwd-director (not a rights item)
The run sheet header says 40 stops. `WWD\CLAUDE.md` sets a 36-stop hard cap per review run sheet (Zac 2026-12-02).

## CHECK LINE
Read: lessons file, MEMORY index, previous note, run sheet (40 stops), run sheet internal notes, Clip-Placements, Music, Sound-Plan (first 60 lines), Kit report, sound folder README, `fun.py` header, upload package (lines 1 to 100 plus grep of the rest), `pictures-tags.md`, final transcript (head, tail, 40 anchor greps, 5 clip lines and 4 gag lines timestamped). Counted: 64 PNG in `USE\`, tag kinds 39/23/1/1, 26 placed (13 STILL, 12 FRAME, 1 cover, 0 missing, 0 repeats), 38 unplaced, 5 clips 39.55 s. ffprobe: 3 Premiere Ready clip files video only (208.75, 1903.19, 1970.34 s), Veo source 8.000 s encoder Google, 4 intro mp4s 8.0 s (Trident Tide 6.0 s). ffmpeg volumedetect: silent intro mp4 -91 dB, `(MP4)` intro -23.5 mean and -2.4 peak. Viewed full size: 2 placed frames. NOT done: opened the movie folder mp4 or m4v, heard any audio, viewed any clip, matched all 48 transition files to the P: index, read Disney, TV Insider, IMDb, TMDb, Adobe or Google terms, found a plan or receipt for Firefly, Veo or the theme. No spend, no posting, no em dashes.
