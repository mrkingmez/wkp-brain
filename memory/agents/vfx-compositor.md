# Lessons: vfx-compositor

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\vfx-compositor.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Spend no credits: Veo and Firefly credits are at zero, work from what is on disk | evidence: memory\project-ian-trailer-settled.md | NEW
- 2026-11-19 | Nobody can hear audio: say 'not heard' for every sound claim | evidence: agent-runs.md rows 2026-11-17 and 2026-11-18 | NEW

## Lessons
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-12-03 | Match a Premiere still by pixel diff on the picture band, not by eye, and render from the original with one Lanczos resample (a 4x supersample then down adds aliasing) | evidence: Ian-Still-Motion-2026-12-03.md | NEW
- 2026-12-22 | Firefly Graph (beta) is a node canvas that saves a repeatable recipe of prompts, pictures and models; treat its character continuity as an untested claim, read the credit number on each node, and never run it without Zac; Graph can chain selection, masking and compositing steps, but no alpha or render pass export is documented there, so keep composites on the current route | evidence: ANIMATION\Firefly-Graph-2026-12-22.md | NEW, UNTESTED
