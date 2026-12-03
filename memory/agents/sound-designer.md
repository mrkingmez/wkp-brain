# Lessons: sound-designer

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\sound-designer.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Spend no credits: Veo and Firefly credits are at zero, work from what is on disk | evidence: memory\project-ian-trailer-settled.md | NEW
- 2026-11-19 | Nobody can hear audio: say 'not heard' for every sound claim | evidence: agent-runs.md rows 2026-11-17 and 2026-11-18 | NEW

## Lessons
- 2026-11-20 | Check a Made take prompt for words that break the fence (the garage room tone prompt says "distant dog") before putting it in a cue sheet, and give every ratchet cue a stop point before each dissolve | evidence: Post-Production\projects\ian-trailer\2026-11-20-sfx-cue-sheet.md | NEW
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW

- 2026-11-30 | Search Adobe library by Foley/Household/Sports prefixes with a filename-only regex (python over p-drive-index.csv), not path grep, and copy-probe every file with ffprobe plus volumedetect in one script; Pixabay downloads return 403 to scripts, so give Zac the page URL instead of retrying | evidence: Ian-Trailer-SFX-Kit-Internal-Notes-2026-11-30.md | NEW
- 2026-12-01 | POINTER: read D:\WKP\data\elevenlabs-guide\STANDARD.md and LESSONS.md before any ElevenLabs voice prompt, settings sheet or TTS script | evidence: Zac anger 2026-12-01 | NEW
- 2026-12-01 | Name the model first and list only the controls it shows: v3 has NO Speed, Similarity or Speaker Boost, v4 has only Stability and Similarity, never write Style 0, Boost on or Speed 0.9 on v3 | evidence: data\elevenlabs-guide\LESSONS.md failure 1 | NEW
- 2026-12-01 | Never write 'Native English' for a character who learned English as an adult, describe the accent and careful rhythm directly, language and dialect first | evidence: LESSONS.md failure 2 | NEW
- 2026-12-01 | Voice Design safety block: no franchise, place, character or actor names and no power words (tyrant, menace), describe sound only, one change per retry, fall back to Voice Library | evidence: LESSONS.md failure 3, trigger UNTESTED | NEW
- 2026-12-01 | Write v3 performance into the first draft: tags at each emotion or body change, ellipses, dashes, line breaks, one CAPS word, never leave tags for Zac to hand-add | evidence: LESSONS.md failure 4 | NEW
