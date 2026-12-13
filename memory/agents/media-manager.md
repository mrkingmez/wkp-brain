# Lessons: media-manager

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\media-manager.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Keep data\assets\music-catalog.md current; rerun build_music_catalog.py when music lands | evidence: system reset 2026-11-19 | NEW
- 2026-11-19 | L:\...\Muisc is empty; WWD audio lives in L:\Winter Wolfs Den review show\Audio | evidence: catalog build 2026-11-19 | NEW

## Lessons
- 2026-11-20 | Finished WWD exports live in each movie folder under L:\Winter Wolfs Den review show\Raw Footage\<title>\ (names ending ed, FINAL export, or the review title), not in ...\Final (newest file there is 2024); E:\01 Warrior King Productions Archive opens read only with ffprobe | evidence: editor study file search 2026-11-19 | NEW
- 2026-11-20 | Check the project's Audio\Sound FX\Made folder before saying made SFX are missing; the long versions and room tone landed after the cue sheet was written, and P:\Sounds\Sound FX\ElevenLabs does not exist | evidence: Ian Draft 3.3 asset list, Made folder listing 2026-11-20 | NEW
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-30 | For a script-to-asset sheet, parse the PIC and CLIP cues with a script and test every name against the folder, then derive the A/B/C matrix and unused-file list from the same parse instead of reading by eye | evidence: Doom expose asset list, 0 missing, 66 distinct pictures, 11 distinct clips | NEW
- 2026-11-30 | When a sheet is revised after another bench changes the folder, rerun the same parse script, then diff the new run sheet against the script cues so swaps are named | evidence: Doom asset list, run sheet drops 3 and adds 7 pictures vs Script A | CONFIRMED
- 2026-12-10 | Same-drive holding folders free nothing: say moved GB and freed GB separately, and check git ls-files before moving anything under D:\WKP (opusclip plan CSVs are tracked) | evidence: cleanup 2026-12-10, free space C +0.6, D -18.9, L +11.5, P +0.2 | NEW
- 2026-12-10 | Hash or size-compare a suspected duplicate before moving or recycling it; the two 'misfiled' exports were one true duplicate and one different file | evidence: EP 7 SHA-256 match, AKT sizes 5.58 vs 4.70 GB | NEW
