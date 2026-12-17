# Percy Jackson S3 Eps 7 and 8 - Sound Pull (internal, assistant-editor, 2026-12-14)

Copies only, sources untouched. Folder: `P:\WWD Kit\Percy Jackson S3 (The Titan's Curse)\Sounds\EP 7 and 8\` (sibling of `EP 3 and 4`, the Titan's Curse parent the sheet's "Sounds =" shortcut points to; the EP 5 and 6 sounds sit in a separate `P:\WWD Kit\Percy Jackson S3 EP 5 and 6\Sounds\`). Source: Edit Run Sheet `Percy-Jackson-S3-E7-8-Edit-Run-Sheet.md` (24 stops). Map CSV: `D:\WKP\WWD\reports\Percy-Jackson-S3-E7-8-Sound-Pull-Map.csv` (also `map.csv` in the folder). Name = stop number, CUT time, S-number, word.

| Stop | Old path (in sheet) | New path | Level / place |
|---|---|---|---|
| 1 | `P:\WWD Kit\Percy Jackson Intro\Intro Sound Mix (6 s, owned sounds).wav` | `...\EP 7 and 8\01 00-00 INTRO Sound Mix (6 s).wav` | A7 at 00:00, -18 dB, 6.0 s |
| 5 | `...\Sounds\S22 in shimmer.wav` (EP 3 and 4 folder) | `...\EP 7 and 8\05 06-10 S22 in shimmer.wav` | A5, -22 dB, 1.5 s |
| 6 | `...\Sounds\S02 in clash.wav` | `...\EP 7 and 8\06 06-40 S02 in clash.wav` | A5, -16 dB, 1.2 s |
| 22 | `...\Sounds\S10 in horror.wav` | `...\EP 7 and 8\22 28-40 S10 in horror.wav` | A5, -20 dB, 1.5 s |
| 24 | `P:\WWD Kit\Percy Jackson S3 EP 5 and 6\Sounds\34 31-03 Z1 OUTRO Main Channel Theme 0-18s.wav` | `...\EP 7 and 8\24 30-44 Z1 OUTRO Main Channel Theme 0-18s.wav` | A7 from End Card first frame, 0 dB, 1 s fade at card end, 18.0 s |

("..." = `P:\WWD Kit\Percy Jackson S3 (The Titan's Curse)\Sounds`.) Stops 2, 3, 4, 7 to 21 and 23 carry no sound on the sheet, nothing pulled. No gag SFX on this sheet. Only the S "in" files are named; no "out" files are used.

## Checks (retrieved)
- All 5 copies: sha256 equals source; ffprobe pcm_s16le, 48 kHz, stereo, durations 6.0, 1.5, 1.2, 1.5, 18.0 s.
- Outro ebur128: **-16.1 LUFS integrated, true peak -2.4 dBFS** (LRA 5.6 LU). Same as the sheet's note, so 0 dB is right. Standard target is -14 LUFS, peak -1: music bed only, mix not measured.
- Not heard. Not a mix check.

## Licenses
Intro mix: owned sounds. S22, S02, S10: Adobe SFX tree, free per Zac (2026-11-17). Outro Main Channel Theme: origin NOT KNOWN (info only, Zac's edit choice).

## To repoint (wwd-run-sheet or wwd-director)
Stops 1, 5, 6, 22 and 24 sound paths in the run sheet and Internal Notes, per the table. The sheet was not edited by me.
