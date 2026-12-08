# Trading Readiness 2026-12-07: internal notes (not for Zac's reading pile)

Read about 11 PM ET 2026-12-07. No order placed or previewed, no key read or printed, Robinhood tools not called, no scheduled task, config, code or counted data changed, no git commit.

## Sources
- Stocks: `Investing\watch-week\scorecard.md` (generated 2026-12-07 21:00 UTC, config b559c847b5717f4a), `daily-notes.md`, `paper-trades.csv`, `decisions.jsonl` (31,939 lines). Day coverage and network failures recounted from the jsonl by script.
- Crypto: `watch-week\crypto\scorecard.md`, `decisions.jsonl` (OFFLINE lines), `paper-trades.csv`.
- Tasks and processes: Get-ScheduledTask and Win32_Process. WKT-Watcher Ready, last 12-07 09:20 result 0, next 12-08 09:20. WKT-Crypto-Watcher Running, python PID 444 started 12-06 09:30. Both LogonType Interactive, restart count 0.
- Code hashes: both CODE-SHA256.txt lists checked with sha256sum, no mismatch reported.
- Insider: no LIVE-OK.flag in `software\wkt-insider-scanner`; the many LIVE-OK.flag files under `scratch\` are test leftovers, not a live switch. `watch-week\insider` is empty. No RETRACTED handling in the code (F1, TRADING-2026-11-26-37 open). SEC_USER_AGENT not set at User scope (presence check only). Decisions -32, -33 open.

## Checklist grading
Graded from the item text: 4 and 6 have evidence on file (tester pass 4 PASS WITH NOTES; three devils-advocate rulings). The 12-04 report said 0 of 7. Item 5: 112-test suite covers it, demo-out shows no kill switch trip, so not met as written. No qa-claims log for the stock scorecard in `logs\qa`.

## Pace estimate (straight line, not a forecast)
Counted decisions by day: 4, 2, 1, 4, 1 (12-01 derived: 12 minus the other four). 13 trading days left, 12-24 is a half day. At 2.0 a day: about 37 to 38. At 2.7 a day: about 46 to 47. Zac-ledger trades: 7 opened in about 4.5 days, so the 20 trade gate is reachable by 12-24 with end-rule closes. 50 decisions is the likely miss. Later dates assume the same pace; 2027 holidays not retrieved.
`end_rule.last_day` is inside the hashed config, so extending restarts counts. This conflicts with the plan's "extends day by day" line. Queued TRADING-2026-12-07-01.

## Crypto stops: diagnosis lead (not proven)
- Task has one daily 09:30 trigger, no restart on failure. Today's result 0x800710E0: start refused because an instance was already running (expected today).
- Same setting means a hung process would block the next morning's start. That would fit the missed 12-02 start. Not proven: Task Scheduler history log is disabled.
- Stock and crypto both stopped about 12:03 ET on 12-01. No reboot then. Cause not found.
- Lead, not proven: Kernel-Power event 566 (system session transition) fired 12-01 12:03:19 ET (crypto last line 12:00:33, stock stopped about 12:03) and 12-05 12:48:33 (crypto last line 12:50:21). None seen near the 12-03 21:32 stop. Both tasks run Interactive, so check whether a session or power state change ends them (run whether signed in or not, plus a watchdog).
- Reboots: 12-02 20:41 and 12-04 04:00 ET. Neither lines up with the start of a gap.
- Fix plan (software-director): add a heartbeat and error log in the launcher or a separate watchdog task that does not touch hashed code or config; Zac or admin enables Task Scheduler history. TRADING-2026-12-04-01 stays open.
- Crypto counting flag was created before the stock scorecard passed qa-claims, which the crypto ruling asked for.

- Crypto has the same 12-24 end date (config), so it faces the same restart question if short.

## decisions.jsonl will break git pushes before the run ends
- Tracked in git. Pushed blob at commit 33ae9e3: 31,486,311 bytes (working file 31,518,250, CRLF).
- Bytes per full trading day: 7.28, 7.24, 7.21, 6.97 million. About 7.2 million per day in git.
- GitHub warns at 50 MiB: crossed about Thu 2026-12-10.
- GitHub rejects files over 100 MiB: crossed about Mon 12-21 (if 100 million bytes) or Tue 12-22 (100 MiB). Projected size at 12-24: about 120 million bytes.
- If one oversized version gets committed, the push is refused until that commit is rewritten. So act by Fri 12-18.
- Recommended (Jarvis, git only, needs a commit, so not done here): add `Investing/watch-week/decisions.jsonl` to .gitignore, run `git rm --cached Investing/watch-week/decisions.jsonl` (file stays on disk), and commit a weekly gzip snapshot instead. Today's file gzips to 1.0 MB. The watcher, config and counted data are untouched. Ignoring alone does nothing while the file stays tracked.
- Side effects: other clones lose their copy on pull; history already holds the earlier versions (no rewrite needed). Do not split or trim the live file.

## Not done
No qa-director pass on this report. Scorecard numbers not independently recomputed. No live market or broker lookup. Robinhood stop-order fact is from the 11-26 research brief, not rechecked.
