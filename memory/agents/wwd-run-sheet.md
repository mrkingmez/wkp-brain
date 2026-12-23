# Lessons: wwd-run-sheet

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\wwd-run-sheet.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Read D:\WKP\WWD\STANDARDS.md and the SOPs before a WWD job; STANDARDS still said 4 s clips after Zac changed the rule, and the job was rebuilt twice | evidence: logs\wwd-director.md 2026-11-19, feedback-clip-length.md | NEW
- 2026-11-19 | Never use the same picture twice in one video and never hold a picture over 7 s | evidence: WWD\CLAUDE.md lock 2026-10-19 | CONFIRMED
- 2026-11-19 | No on-screen actor name tags; write run-sheet notes in plain words | evidence: memory\feedback-no-actor-tags.md | NEW
- 2026-11-19 | One timeline-order run sheet, revise in place, never a second dated copy; name it Edit Run Sheet | evidence: wwd-run-sheet spec 2026-10-26, SOP-Output ruling 2 and 3 | NEW
- 2026-11-19 | Every run sheet gets a LIKE AND SUBSCRIBE stop; never build a new Spoiler Alert | evidence: memory\topics\wwd-skill-formats.md 2026-10-20 | NEW
- 2026-11-19 | About half the picture stops get a designed transition, Cross Dissolve on 3 at most | evidence: WWD\CLAUDE.md 2026-10-14 | NEW

## Lessons
- 2026-11-23 | When a facts file gives a timecode for a spoken claim, open the transcript and cut from the block that holds the claim, not the block that answers it (Hades was 22:20 not 22:24, the daughters claim began at 26:41 not 26:56) | evidence: Percy Jackson S3 sheet Still open 1 and 2 | NEW
- 2026-11-23 | Never put a solo cam or a designed move on a block the facts file recommends trimming; mark the stop CONDITIONAL and say it goes with the trim | evidence: Percy Jackson S3 sheet stop 30 | NEW
- 2026-11-23 | When a clip and a picture sit on the same line, the clip owns it and the picture becomes a named spare, then recount designed share before lint | evidence: Percy Jackson S3 sheet, annabeth-percy-winter-dance.png spared, designed share 13 of 28 | NEW
- 2026-11-23 | Build the sheet from a data file plus a generator that checks every phrase count, in-block time, Said copy and file path, then fix the data, not the output | evidence: D:\WKP\scratch\pj3-runsheet\build.py, 0 problems | NEW
- 2026-11-23 | The lint only measured pictures with numbered file names; patched to accept named files so the 7 s check is real | evidence: lint_run_sheet.py edit 2026-11-23 | EDITED
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-30 | Before building, re-read the picture manifest and agent-runs for a gap fill: the Doom USE folder grew 60 to 69 mid-job, so four script cards and three weak spare or off-book panels were swapped for verified covers and panels (cards 6 to 2) | evidence: Doom-Expose-Edit-Run-Sheet.md stops 13, 27, 41, 46, 48, 50, 72, manifest numbers 61 to 69 | NEW
- 2026-11-30 | For a faceless sheet built from an unrecorded script, parse the script into stops with a generator, key search words to the first words of each line, check each phrase is unique across the whole spoken stream, and mark every time as an estimate to re-key after the voice is recorded | evidence: scratch\doom-runsheet\build.py, 77 stops, 0 problems | NEW
- 2026-11-30 | When a clip trimmed to the 6.0 s floor still overruns its script slot, push the next picture start by the overrun and say so on both stops, never trim a clip under 6 s | evidence: Doom stops 22, 53, 68 | NEW
- 2026-11-30 | The lint counted "Out: end of video" as a designed transition; write Out: hard cut on the last stop, and lint now skips names starting with "end of" | evidence: lint_run_sheet.py edit 2026-11-30, 37 of 73 became 36 of 73 | EDITED

## 2026-11-30
- Zac-facing sheets carry only Zac actions: no agent-addressed items, no ffmpeg commands, no change reports. Put those in an Internal-Notes file at write time. Source claims name only pages actually opened.

## 2026-12-01
- 2026-12-01 | When Picture-Fit holds 59 placements for a 49 minute recording, build from a data dict plus a generator, spare the pictures a clip owns and the ones that crowd a neighbor, and say which were left out in the internal notes; 47 placed, 12 left out, 5 spares | evidence: PJ S3 Eps 3 and 4 sheet, scratch\pj34\rs\build.py, 0 problems | NEW
- 2026-12-01 | The lint counts a designed share only from "In:" and "Out:" words, so write clip, cam, intro and card stops as prose ("Hard cut in, hard cut out"), never "In: hard cut", or the share drops under 45 percent | evidence: lint_run_sheet.py regex, PJ E3-4 share 22 of 47 | CONFIRMED
- 2026-12-01 | Never put two stops on the same search words (intro and poster shared one line, cards shared one); merge the stops or pick a different unique phrase, then re-grep every phrase against the transcript | evidence: scratch\pj34\rs\proof.py, 67 of 67 once | NEW
- 2026-12-01 | Before telling Zac to trim a picture or file to a sting length, pull a frame at the cut second with ffmpeg and look (title fully on screen at 5.9 s of 8.0); ffmpeg on Windows needs P:/ paths, not /p/ | evidence: scratch\pj34\rs\f5.9.png | NEW
- 2026-12-01 | A pulled sound copy can already include its trim and level (Z1 outro, peak -2.4 dBFS); re-measure with ebur128 before writing a level, or the -3 dB gets applied twice | evidence: Z1 OUTRO Main Channel Theme 0-18s.wav | NEW
- 2026-12-01 | When a script cue number does not match the manifest row it names (Doom cue "Boris and Kristoff, 30" is a Latveria castle panel), place the picture on the line it truly fits, say so in Gaps, and never caption it as the cue's subject | evidence: Doom run sheet stop 6 and Gaps | NEW
- 2026-12-01 | A dHash duplicate check must crop to the content area (alpha bbox) first; hashing the padded 1920x1080 frame flagged dozens of false twins | evidence: scratch\doom-rs2\assemble.py, 0 pairs under 14 after the crop | NEW
- 2026-12-01 | Anchor each stop on a phrase that is unique in order: "Free healthcare" is said twice (Winter Wolf, then KingZ) and the first match put the joke stop on the wrong speaker until the anchor became "Free healthcare. From Doom" | evidence: plan.py, stop 79 | NEW
- 2026-12-01 | For a faceless sheet with a thin picture pool, follow the rights-note clip budget (10 clips, 3 per recap source, one 1984 story clip plus at most two panels) and list every nearest-image placement in Gaps instead of hiding it | evidence: Doom sheet Gaps, rights note 2026-12-01 | NEW
- 2026-12-01 | Python source written through bash heredocs turns backslash-r in a path into a carriage return; use the Write tool for generator files and check text files for stray CR | evidence: sound-pull.md header read WWDeports until fixed | NEW

### 2026-12-01 - Review density (Zac, angry, Percy Jackson E3-4)
Run sheet came out 23 pages, 67 stops, 47 pictures, 7 clips, 22 paired transition sounds. Rule: a review is two-shot based, pictures and clips only on big beats. Aim 25 to 30 pictures (cover every main character once, drop the rest from the sheet, leave files in USE), about 5 clips, designed transitions only where used and each with its own sound, gag SFX only where a host line calls for it, 6 to 8 pages, one line per stop. Fix was done in place by wwd-director (40 stops, 26 pictures, 5 clips, 12 designed transitions, lint PASS). Source: memory	opicseview-run-sheet-density.md.

- 2026-12-01 LESSON (Zac furious): Percy S3 E3-4 sheet put pictures at 00:01 and 00:04 over the intro. Never place anything over the intro video or in the opening; first picture only after the hosts open and hit a real point. Rule in REFERENCE\LOCKS.md.

- 2026-12-01 LESSON (Zac, again): the Percy S3 E3-4 rebuild used mostly HARD CUTS (12 designed of 26, kept just above the 45 percent lint floor). Zac likes FUN cuts and has said so since 2026-10-14. Fewer pictures does NOT mean fewer fun transitions. Default every picture stop to a designed transition from Modern Transitions with its paired sound, matched to the picture and the tone; hard cuts and Cross Dissolve are the exception (heavy or serious beats only). Aim for most picture stops designed, never the lint minimum. The 45 percent lint check is a FLOOR, not a target.
- 2026-12-02 | Zac wants FUN: when a rebuild is asked for transitions, give every picture an In and an Out from Modern Transitions each with its own trimmed sound named by stop number (48 files, Adobe Production Elements Transition set is the best pool), keep hard cuts to the death and hurt beats, and keep the lint regex in mind (no digit-first names like 3D Spin) | evidence: PJ S3 E3-4 sheet, scratch\pj34\rs\fun.py, lint PASS 24 of 26 | NEW

## 2026-12-02 Doom expose (draft 07, Doom narrates) sheet rebuilt
- Faceless expose at 24 min needs about 180 stops: generate the sheet and csv from a plan file (beat to items) with a script, never by hand. Generator lives in `scratch\doom-rs4\` (plan.py is the data).
- The lint 7 s picture check is the review rule. It FAILs every expose hold over 7 s (83 stops here). Zac's expose ruling is up to 10 s. Report those FAILs as not applicable, and list real over-10 s holds under Still open.
- 18 wwd-vfx transition pairs cannot cover 180 stops. Extended to 36 Modern moves, each repeats about 4 to 5 times, never twice in a row. Say so in the handback.
- Picture pool was the limit: 42 holds over 10 s, 12 over 12 s. Ask wwd-pictures for more verified pictures before the build, not after.
- Never put method notes (generator paths, rebuild steps) in the Zac sheet. They go in the Internal Notes file.

## 2026-12-08 Percy Jackson S3 Eps 5 and 6 (34 stops, 24 pictures, 4 clips, 3 cams, lint PASS)
- 2026-12-08 | Re-time every stop from the per-solo word files mapped through segments.csv; the Picture-Fit and Clip-Scout times are block-level estimates (Hoover Dam line was 06:20, not 06:08), and take the speaker from the matching solo, not the CUT transcript label | evidence: scratch\pj56suild.py, 34 of 34 stops resolved | NEW
- 2026-12-08 | Take PNG numbers from the current pictures-tags.md, not the Fit table (Fit numbers were stale: fries 36 vs 38) | evidence: Picture-Fit vs pictures-tags.md | NEW
- 2026-12-08 | A cam stop on a CUT timeline with solo tracks means razor and enable the V2 or V3 piece; pictures go above on V4, so rewrite Before you start for every timeline instead of copying the last sheet | evidence: CUT timeline xml, V2 KingZ and V3 Winter Wolf disabled | NEW
- 2026-12-08 | When no show Sounds folder exists, point at real trimmed files already on P: and tell wwd-director in the internal notes; never cite a folder that is not on disk | evidence: Sounds\EP 3 and 4 reused, 23 pairs | NEW
- 2026-12-08 | Never write Python source through a bash heredoc with backslashes or newlines inside strings (broke twice again); patch with the Edit tool | evidence: build.py SyntaxError fixes | REPEAT
- 2026-12-08 | A Next Up card built for the earlier video names the wrong show (frame check); view every kit card frame before choosing and flag the missing next-episode card to wwd-director | evidence: nu_s3.png says Episode 1, Eps 5 and 6 card names this video | NEW
- 2026-12-09 | Size a review sheet to cut length: a 31-minute cut gets about 20 stops, 14 to 16 pictures, 3 clips; the 36-stop and 25 to 32 picture numbers are ceilings, not targets | evidence: Zac 'too many stops and too many pictures' on Percy S3 E5-6 (34 stops, 24 pictures) | NEW
- 2026-12-10 | Item numbers must be identical on the sheet, in the file name and in pictures-tags.md (NNN - name.png, C01, S01); the Percy E5-6 sheet used tag-table numbers that were not in the files, so Zac could not find "picture 14". New rule is in the spec; never invent a sheet-only number | evidence: Zac complaint 12-10 | NEW
- 2026-12-10 | Zac locked: no shape transitions, sound on a transition only where it earns it, light leaks, whips, blurs welcome; see feedback-transitions-modern-only.md | NEW

## 2026-12-14 Percy Jackson S3 Eps 7 and 8 finale (24 stops, 15 pictures, 4 clips, 2 cams, lint PASS)
- 2026-12-14 | Check search words against Premiere's raw block text (case folded only, punctuation kept, inside one block), not a normalized joined string; a looser test can pass phrases Premiere's search box will not find | evidence: scratch\pj78rs\strict.py, 23 of 23 one block | NEW
- 2026-12-14 | When the order says 25 to 32 pictures but Zac's 12-09 ruling says those are ceilings (about 14 to 16 pictures for a 30 minute cut), build to the ruling and put the citation first in the handback | evidence: review-run-sheet-density.md, 15 pictures | CONFIRMED
- 2026-12-14 | Before handing over, list main characters against the placed pictures (Atlas and Grover were missing after the first draft, advisor review caught it) | evidence: stops 4 and 20 added, council wide 026 dropped for clip C1 | NEW
- 2026-12-14 | Re-read the Clip Scout report right before finishing (it was re-saved at 21:04 while the sheet was being built); compare the rows for the clips you placed | evidence: C1, C3, C6, C7 rows unchanged | CONFIRMED
- 2026-12-14 | Cite sound files by their exact on-disk names; the EP 5 and 6 sheet quoted short names but the pulled copies carry a "NN mm-ss " prefix, so verify every path with an exists check | evidence: ls of EP 5 and 6 Sounds, outro file 34 31-03 Z1 OUTRO | NEW

## 2026-12-22 Avengers Doomsday review (28 stops, 19 pictures, 5 clips, 3 sound cues, lint PASS)
- 2026-12-22 | Re-time every stop from the transcript block that holds the search phrase; the director's placement table was a block off on about eight rows (Loki, Doom, Shuri, Thor), so run a phrase-to-block check before writing | evidence: scratch\doomsday-rs\proof.py, 26 of 26 | CONFIRMED
- 2026-12-22 | The lint reads headings as mm:ss, so a stop past 59 minutes must be written 63:57 (1:03:57) or it fails the time-order check | evidence: lint_run_sheet.py regex | NEW
- 2026-12-22 | Intro and music blocks copied from a scratch file go in as non-numbered ### or ## sections so the lint skips them; diff them against the source line by line after the edit | evidence: proof.py verbatim check | NEW
- 2026-12-22 | Check the kit for a show-specific End card before naming one; the only green Doom card is the Doctor Doom Expose card and its headline says "The Doom file is closed", flag to wwd-director | evidence: End Card PNG viewed | NEW

- 2026-12-22 | Sound density: after "too much" do not swing to near silence; Zac wants some transition sounds plus fun sounds on spoken lines (Doomsday, 33 stops: 8 on designed transitions, 7 on spoken lines), each with a measured source in-point, never trim only the tail of a file with a silent head | evidence: Zac "first too much then too little find me that sweet spot", S01 first 2 s near silent | NEW
