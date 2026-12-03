# Lessons: blender-asset-scout

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\blender-asset-scout.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Follow the honesty rule: never report a number, status or file you did not retrieve | evidence: root CLAUDE.md | NEW

## Lessons
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-29 | When WebFetch returns 403 on a library page, fetch it with plain curl and strip the HTML (no spoofing) before calling a license unreadable, and exclude stray islands and loose parts from body dimensions or the real size is wrong | evidence: ANIMATION/training/round-2026-11-29/artifacts/B-1 and B-2 result.md (OpenGameArt read by curl; barrel body 1.2 x 1.2 x 0.9 m vs displayed 8.6 x 4.6 x 2.45 m); missed: no orphan datablocks can exist in a saved .blend, and the audit script lives in the skill folder not ANIMATION/scripts | NEW
