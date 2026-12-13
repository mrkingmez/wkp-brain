# Lessons: trading-director

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\trading-director.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Investing\watch-week\ does not exist yet; create it when the watch week starts | evidence: system reset path check 2026-11-19 | NEW

## Lessons
- 2026-11-26 | Bash may not see user env vars set after the session started; load them from User scope into Process scope in a .ps1 wrapper and never print them | evidence: KeyError on first probe, run_probe.ps1 worked | NEW
- 2026-11-26 | Free Alpaca paper account gets IEX only; SIP returns 403, so always pass feed=iex and state it | evidence: request IDs in WATCH-WEEK-PLAN.md | NEW
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-27 | When a ruling says build waits on conditions, order the ruling BEFORE the build, not in parallel; offline build is harmless but costs rework | evidence: insider scanner built before devils-advocate ruling, 11 amendments needed | NEW
- 2026-11-30 | schtasks via Bash gets mangled by Git Bash path conversion (/query); register tasks with Register-ScheduledTask in a .ps1 and set MultipleInstances IgnoreNew | evidence: WKT-Watcher registration | NEW
- 2026-12-04 | Before writing a status report, check whether the thing was already started (the crypto watcher has counted since 12-01 while TASKS still said design only) and label any result that spans an outage | evidence: Investing\watch-week\crypto\scorecard.md, 29 percent coverage, two OFFLINE gaps | NEW
- 2026-12-07 | Before quoting a date for a pass, check whether the end date sits inside the hashed config and project the count pace against the gate; also check the size growth of any git-tracked log the watcher writes | evidence: end_rule.last_day restarts counts if moved; decisions.jsonl 31.5 MB after five days, about 7.2 MB a day | NEW
- 2026-12-08 | Fix the design and the held-out months in writing, get the devils-advocate ruling, then build; and read any design pulled from a social post as concepts only, never its settings | evidence: Zac 2026-12-08 "more for concepts not for real numbers"; two post values were in the config until changed before any result | NEW
- 2026-12-08 | Judge a new rule set on months it never saw: the regime router looked slightly better on design months and was clearly worse on held-out stock months | evidence: Investing\upgrade-2026-12-08\REPLAY-RESULTS.md | NEW
- 2026-12-08 | Save long data pulls symbol by symbol with retries; an all-in-memory pull lost its work on one connection reset | evidence: replay\pull_data.py first run | NEW
- 2026-12-08 | A paper loss far past -1R is an execution condition (overnight gap, PC off), so check the fill bar and the watcher's OFFLINE lines before blaming the signal | evidence: XLF Z0003, crypto T000004 | NEW
- 2026-12-08 | When a report shows one favorable cell (one cost level, one ledger, one period), put the unfavorable neighbors in the same bullet, and list every open decision, not just the new one | evidence: logs\qa\2026-12-08-trading-upgrade.md N0 to N2 | NEW

- 2026-12-08 | For a many-coin watch, one bulk public call (Coinbase /products/stats) plus quotes only for flagged and held coins keeps load light; the public Robinhood currency_pairs list gives the coin set with no keys and no account connector | evidence: trend ledger first run 16:38 | NEW
- 2026-12-13 | Check git ignore status before reporting a size warning (decisions.jsonl was already untracked 12-07) and count crypto OFFLINE gaps against task start time to infer PC-off | evidence: git check-ignore, gaps all end 14:30Z | NEW
