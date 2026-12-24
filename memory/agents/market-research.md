# Lessons: market-research

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\market-research.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Run slop_check.py on every piece of public copy before hand-back; exit 1 means fix and rerun | evidence: root CLAUDE.md slop gate 2026-11-12 | NEW
- 2026-11-19 | Promo copy leads with the hook and never gives the verdict the video exists to give | evidence: root CLAUDE.md review gate 3 | NEW

## Lessons
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-12-02 | For Amazon data, plain WebFetch/curl get 503; the Windows Chrome tab (not logged in) works and in-page fetch() of /s and /dp pages gives BSR, pages, date, ratings; keep batches under 40s per call and slice output to about 12 rows | evidence: KDP puzzle market job | NEW
- 2026-12-04 | For a venue list, fetch the tourism list pages first and verify competitor operators on their own location maps before writing 'none seen'; flag renamed places (Fort Gordon, not Eisenhower) from the brief | evidence: power bank kiosk WHERE study, brief used the old post name | NEW
- 2026-12-11 | When Amazon is blocked in the Chrome extension ("Claude cannot access this site"), do not spoof; report it, price the Composio JUST_ONE_API Amazon tools (about 0.014 dollars a call) and ask for a go; Amazon autocomplete via WebFetch still works | evidence: KDP coloring book job | NEW
- 2026-12-15 | For indie comic questions, Amazon, Reddit and Composio are the gap: go to Kickstarter genre newsletters (The Comics Crowd) and ICv2 first, label them as Kickstarter not Amazon, and queue the Composio comps pull for Zac's yes in the first hour | evidence: comic market research job, about a dozen searches found no indie KDP comic sales numbers | NEW
- 2026-12-23 | When Chrome refuses Amazon, stop using Amazon by any route (no fetch, no autocomplete endpoint); use Google suggest plus retailer and publisher listings and mark Amazon rank and reviews NOT RETRIEVED | evidence: activity book demand check, tool block message | EDITED
- 2026-12-23 | For generator comparisons, read vendor price and terms pages in Chrome when WebFetch gets 403, use yt-dlp captions for YouTube without VidIQ credits, and read our own build code before recommending a cleanup step | evidence: coloring page tool job, Adobe offer page 403 then read in Chrome, coloring.py already thresholds | NEW
