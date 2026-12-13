# Percy Jackson S3 Eps 5 and 6: Edit Run Sheet, internal notes (2026-12-08, wwd-run-sheet)

For wwd-director and the next agent. Not for Zac. Sheet: `WWD\reports\Percy-Jackson-S3-E5-6-Edit-Run-Sheet.md`.

## Method
- Generator and data: `D:\WKP\scratch\pj56\rs\build.py` (plan list at the top, checks, then the .md). Fix the data, not the output.
- Every stop time is the cut time of the search words, taken from the per-solo word files (`kz_words.json`, `ww_words.json`, raw two-shot clock) mapped to CUT time with `segments.csv` (offset 1745.3 s before 1069.6, 1779.5 s after). The Picture-Fit and Clip-Scout times were block-level estimates and were NOT used (example: the Hoover Dam line is 06:20, the Fit said 06:08). The speaker on each stop is the solo whose words matched, not the CUT transcript label.
- Where the solo word file spells a word differently from the CUT transcript (Poseidon's strong blow, solves the humor) the time came from a nearby phrase and the search words shown are the CUT transcript's. Search phrases checked unique in the CUT transcript in code (34 of 34).
- Picture PNG numbers come from the current `USE\pictures-tags.md` (Picture-Fit numbers are stale, e.g. fries is 38 in tags, 36 in the Fit).
- Checks that ran in code: every picture exists in USE, no picture twice, order, no picture or clip touching a cam, at least 8 s between any two cutaways, clips 10 s apart, clip frame counts from ffprobe equal the Clip-Scout counts (180, 157, 166, 148), clip files have no audio stream, every sound file exists, first picture after 30 s.
- Page count: Word is not on this machine, so pages are ESTIMATED from paragraph lengths (about 7.9, the 12-01 E3-4 sheet scores 7.4 on the same model). Not measured.

## Choices
- 34 stops (cap 36): 24 pictures, 4 clips (27.2 s), 3 cams, intro, Like and Subscribe, cards.
- Left out of the 31 Fit placements: poster (00:18 is still the hosts' hello), Hades portrait (clip C1 owns that line), Atlas with the object (clip C4 owns 09:27), Annabeth holding the sky (clip C6 owns 10:03; Annabeth is still covered at 16:16 and 17:21 through her dad), Luke sword 09:20 (crowds the clip), Nereus grins and Percy swings (three Nereus pictures is enough), canoes-gate Percy at 05:57 (11 s from canoes), Hades at the bier (grief stretch thinned), Last Olympian cover (3 s after the Labyrinth cover, rapid-fire rule).
- Added from USE: Grover thrown at the dam (Daredevil joke), Thalia over fallen Luke, Grover with the map. All three exist in USE (re-listed 2026-12-08, 59 files).
- Clip C5 (dark Atlas) and the three spares stay unused; C4 and C6 keep Atlas covered.
- Grief stretch (01:51 to 04:10): slow dissolve and dip, soft ghost move on Hades carrying Bianca, no comedy sounds.
- First picture is the fries joke at 00:40. LOCKS says the first picture comes after the hosts open and hit a real point; the hello ends about 00:34. Director call: drop stop 2 if 00:40 still feels too early (nothing else changes).

## Sounds
- No EP 5 and 6 Sounds folder exists. The sheet points at the trimmed, faded transition files already in `P:\WWD Kit\Percy Jackson S3 (The Titan's Curse)\Sounds\EP 3 and 4\` (S02 to S30, owned Adobe SFX, levels copied from the EP 3 and 4 sheet). 23 pairs used, each once. For assistant-editor: copy these 46 files plus `Z1 OUTRO Main Channel Theme 0-18s.wav` into `...\Sounds\EP 5 and 6\` and repoint the sheet if Zac wants a separate folder. Viewers hear the same moves they heard in EP 3 and 4 (mapped to different pictures); say so if a fresh set is wanted (wwd-sound).
- Intro mix is 6 s at -18 dB under Matt's 14 s read (the E3-4 sheet had 0 dB because nobody was talking). Not heard, nothing played.
- Z1 outro was measured at peak -2.4 dBFS in the 12-01 job, level written 0 dB, not re-measured.

## Cards
- `Next Up - Percy Jackson S3 Eps 5 and 6` names this video (wrong). `Next Up - Percy Jackson Season 3` says Season 3 Episode 1 (wrong, frame viewed). `Next Up - Next Review` says NEW REVIEW, COMING TO THE DEN (frame viewed) and is used until wwd-vfx builds Eps 7 and 8. Order for wwd-director: `make_arcade_kit.py --only continue --title "PERCY JACKSON" --sub "SEASON 3 EPISODES 7 AND 8"` (WWD\CLAUDE.md series card rule). `End Card - Percy Jackson S3` frame viewed, generic, reuse.

## Host requests on the recording (not built)
- 05:45 Matt: "you can splice in a picture here" for the flat-top Spartoi. No verified picture (Picture-Fit gap). Offered to Zac as an open item.
- 23:34 to 23:42 the hosts say the spoiler warning gets cut in at the beginning. No spoiler asset built (standing rule: never build a new Spoiler Alert). Offered to Zac as an open item.
- 28:00 Zac reads a viewer correction on Nico's age; the Nico picture sits on it.

## Not verified
- Nothing heard, nothing played, Premiere not opened. Cam in and out are word boundaries from the solo word files (the outs have 0.25 s of room); not checked against video frames of the cams.
- Clip placement starts are word times of the line, not a played sync.
- The three cams: attribution checked against the per-solo word files (Winter Wolf 14:39 and 24:08, KingZ 26:52); a host's short "yeah" can sit inside a cam window (Zac at about 15:03, Matt at 24:20).
- Whether 23 designed moves in 24 pictures reads as too many is Zac's taste; the lock says most picture stops designed.
- No qa-director pass, no wwd-director proof yet.
