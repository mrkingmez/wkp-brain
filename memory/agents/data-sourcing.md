# Lessons: data-sourcing

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\data-sourcing.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Follow the honesty rule: never report a number, status or file you did not retrieve | evidence: root CLAUDE.md | NEW

## Lessons
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-26 | Test a no-key GET before trusting docs that show key headers (Alpaca crypto bars and quotes worked keyless though docs examples show keys) | evidence: crypto data job, curl HTTP 200 | NEW
- 2026-11-26 | WebFetch cannot read PDFs; save the PDF and run pdftotext (/ucrt64/bin) for table layouts | evidence: SEC insider readme job | NEW
- 2026-12-08 | When a site refuses the terms page (403, 429), mark the terms NOT RETRIEVED and go to official sources; do not fetch archive copies of the refused page (permission check denied it), and read a site's terms before pulling its other pages (Liquid bans all automated access) | evidence: site-terms-2026-12-08.md | NEW
