# Lessons: music

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\music.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | WWD review intro sting is 6 s or less; the 12 s A Knight's Tale intro was way too long | evidence: memory\feedback-intro-length.md (Zac 2026-11-19) | CONFIRMED
- 2026-11-19 | Read data\assets\music-catalog.md first; the channel theme sits at L:\Winter Wolfs Den review show\Audio\Main Channel Theme.mp3 and the A Knight's Tale run sheet reported intro/outro music 'not found' | evidence: logs\agent-runs.md 2026-11-19 wwd-run-sheet row | NEW
- 2026-11-19 | Measure loudness of every pick; library and generated tracks run hot (rock-the-crowd -7.4 LUFS, +1.1 dBTP) | evidence: _spec\music-reference.md 2026-11-19 | NEW
- 2026-11-19 | Always deliver an owned fallback cut with any ElevenLabs or Suno prompt so the job never waits on a spend | evidence: DECISIONS WWD-2026-11-19-02 | NEW
- 2026-11-19 | Music is intro and outro only, never a bed under the talk | evidence: WWD\CLAUDE.md lock 2026-10-17 | CONFIRMED

## Lessons
- 2026-11-20 | Open the individual track page, not the album page, for the license and AI label: FMA Alex Morgan Vol. 3 album showed no AI label but each track page says 'AI generated? Yes'. Prior 2026-11-11 pick was wrong on that | evidence: Post-Production\projects\ian-trailer\2026-11-20-music.md | NEW
- 2026-11-22 | A licence claim needs the individual track page plus the terms page (not the summary), the AI label, the Content ID line and a saved receipt, and "not stated" is written "unknown", never "safe" | evidence: memory\agents\briefs\music-craft-brief.md, music-gap-audit.md, preflight\music-pick-card.md, failures\music.md | NEW
- 2026-11-22 | Suno rights on a Download made on Pro or Premier are perpetual after cancellation (Suno ToS); the old "lapsed plan blocks Suno" line holds only for new tracks | evidence: data\assets\music-license-receipts\2026-11-22-leveling\suno-terms-of-service.txt | EDITED (reference file; spec line for the director to edit)
- 2026-11-22 | Adobe SFX royalty-free page does not cover the music loops under P:\Sounds\Music\adobe\; label loops "owned, license unproven" | evidence: failures\music.md 2026-11-19 entry | NEW
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-30 | Build music prompts as stem-able blocks (A to K) with one BPM and key, plus a 60 s main and 20 s sting, because the edit order changes after the brief | evidence: Ian Trailer Music Prompts.txt | NEW
- 2026-11-30 | ElevenLabs Music: composition-plan chunks must be 3 s or longer (3 to 120 s), so a hard stop needs a 3 s silence chunk; terms Exhibit A labels Creator and Pro 'Individual Use Only' with online commercial use allowed except film, TV, radio | evidence: Ian-Trailer-Music-Internal-Notes-2026-11-30.md | NEW
- 2026-11-30 | For a WWD sting, search the kit (P:\WWD Kit, scratch\akt-music) and measure the owned cuts before writing a prompt; the family (E, stomp plus chord plus horn) is already built, and no standalone fanfare or countdown audio exists | evidence: WWD\reports\WWD-Music-Prompts-Part1-Internal.md | NEW
- 2026-11-30 | When a handoff says take prompt texts from an internal file, check the file holds the texts before the job; Part 1 kept only the shapes, so write each paste-ready prompt into the internal file the same turn | evidence: WWD-Music-Prompts-Part1-Internal.md had no A1 to B2 text, Part 2 had to rewrite them | NEW
- 2026-11-30 | ElevenLabs Music lyrics: no separate lyrics field, they go as plain text with [Section] tags in the prompt or in each composition-plan chunk text; square-bracket tags in the prompt box UNTESTED | evidence: elevenlabs.io composition-plans.md and best-practices, retrieved 2026-11-30 | NEW
- 2026-11-30 | For a faceless expose where Zac wants a bed, deliver sting and outro first and flag the bed as a ruling against the 2026-10-17 lock; list owned candidates by file name only | evidence: WWD\reports\Doom-Expose-Music-Prompt.md | NEW
- 2026-11-30 | When a license terms retrieval settles a question, grep every repo doc for the old wording the same day and fix in place | evidence: Individual Use wording stale in 7 WWD docs after Ian notes retrieval | NEW
- 2026-12-01 | For a series with an existing intro kit, check the kit's own sound mix and measure it before cutting new music; the owned 6 s Intro Sound Mix needed no trim, only the outro needed a cut (theme starts at full level, +0.8 dBFS peak, take -3 dB) | evidence: WWD\reports\Percy-Jackson-S3-E3-4-Music.md | NEW
- 2026-12-01 | POINTER: read D:\WKP\data\elevenlabs-guide\STANDARD.md and LESSONS.md before any ElevenLabs voice prompt, settings sheet or TTS script | evidence: Zac anger 2026-12-01 | NEW
- 2026-12-01 | Name the model first and list only the controls it shows: v3 has NO Speed, Similarity or Speaker Boost, v4 has only Stability and Similarity, never write Style 0, Boost on or Speed 0.9 on v3 | evidence: data\elevenlabs-guide\LESSONS.md failure 1 | NEW
- 2026-12-01 | Never write 'Native English' for a character who learned English as an adult, describe the accent and careful rhythm directly, language and dialect first | evidence: LESSONS.md failure 2 | NEW
- 2026-12-01 | Voice Design safety block: no franchise, place, character or actor names and no power words (tyrant, menace), describe sound only, one change per retry, fall back to Voice Library | evidence: LESSONS.md failure 3, trigger UNTESTED | NEW
- 2026-12-01 | Write v3 performance into the first draft: tags at each emotion or body change, ellipses, dashes, line breaks, one CAPS word, never leave tags for Zac to hand-add | evidence: LESSONS.md failure 4 | NEW
