# Lessons: chief-of-staff

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\chief-of-staff.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Household money reports are read by Zac's wife: forward-looking only, no blame or history | evidence: memory\feedback-household-money-reports.md | CONFIRMED
- 2026-11-19 | Check TASKS rows against logs each sweep; the A Knight's Tale row still said 'transcript arrives 11/19' after the run sheet shipped | evidence: system reset 2026-11-19 | NEW

## Lessons
- 2026-11-21 | Any status or episode fact an agent depends on needs one owned, dated file, not a one-time pull; check the folder listing on disk (newest EP folder) against any inventory before trusting it | evidence: AKT package card 3 said EP 118, EP 121 existed on L:\ | NEW
- 2026-11-22 | Leveling standard written: Craft Brief, drill, pre-flight, failure loop, LEVELS.md; wave 1 launch files in SOP\leveling | evidence: SOP\SOP-Agent-Leveling.md | NEW
- 2026-11-22 | Before signing a level, open the grade file and read the signed line; check LEVELS.md for control characters after any write (a backslash-letter in a path becomes BEL/BS/FF) | evidence: LEVELS.md wave 1 signing | NEW
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-26 | When a leveling order says "order the agents", check my own tool list first: chief-of-staff has no Agent tool, so write the order list and launch files for Jarvis and say plainly that nothing was run | evidence: this job, logs\agent-runs.md 2026-11-26 | NEW
- 2026-11-29 | When writing files with Python, use raw strings or chr(92) for Windows paths: \a \b \r \v in normal strings silently become control characters (hit 14 specs and media-map this job); grep for [\x00-\x08\x0b\x0c\x0e-\x1f] after every write, and check the insert index is after the anchor you searched | evidence: tool wiring job 2026-11-29, fixed before handback | NEW
- 2026-11-29 | When adding an agent, update spec, lessons file, parent spec, AGENT-NETWORK, org-chart-data.json, then run spec_frontmatter_check | evidence: stellar-showrunner job | NEW
- 2026-11-29 | When adding many agents at once, generate specs from one script in scratch\wire so lanes, rules and memory sections stay identical, then run spec_frontmatter_check | evidence: scratch\wire\stellar_benches.py, 72 specs fail 0 | NEW
- 2026-12-07 | Rewrite shared tables by splitting on newline only (str.splitlines also breaks on stray control bytes and splits rows), re-read the file right before writing because other agents edit it, and check public YouTube pages before asking Zac for a link | evidence: split rows in TASKS.md and PROJECT-BOARD.md, TASKS.md changed mid-job, 12 video IDs retrieved | NEW
- 2026-12-10: record the same turn out loud; TASKS rows can contain stray CR line breaks (trophy row split at ANIMATION path), check row end before appending.
- 2026-12-15 | Check the real date against hooks before dating a plan (the order said Mon, logs said Tue night) and build docx tables with python-docx, md_to_docx.py cannot do tables; copy verbatim prompts from the source txt by code and compare line for line | evidence: Daily Brief 2026-12-15 | NEW
- 2026-12-16 | Zac: "start marking your to do list complete when you do stuff." Close the row the same turn work finishes or Zac states it done, with the proof line; do not let Done rows sit as "Waiting on Zac" | evidence: EP 124 send row open a week after Zac said it was sent | NEW
- 2026-12-22 | For multi-project sheet builds, list real folder state on disk first (exports, art, transcripts) and date from that, not from an old plan's dates; one generator script keeps ten sheets identical | evidence: award plan said first cuts 12/18, disk showed 0 exports | NEW
