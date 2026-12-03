# Tester report: wkt-crypto-watcher (PAPER), 2026-11-30

Tester: software-tester, for software-director. Report only, nothing fixed. Target `D:\WKP\software\wkt-crypto-watcher\` (code SHA-256 c44eaac7... matched CODE-SHA256.txt: engine.py hash 8F9D8A9F... equals the listed value). Tested in a snapshot copy `D:\WKP\scratch\crypto-tester\snap\` (demo-out excluded). The stock watcher folder and the watcher folder were not edited. No push, no spend, no GO-COUNTED.flag, no task registered. Python 3.12, `-I`.

## Verdict: PASS WITH NOTES
No BLOCKER found. Two MAJOR findings (F1, F2) should be fixed before trading-director creates GO-COUNTED.flag. The money, key and write-path claims held up under attack.

## Own test run (snapshot, one run)
Command: `python -I -W ignore -m unittest discover -s tests -v`
Result: `Ran 68 tests in 42.928s`, `OK`. Matches the shipped TEST-RESULTS-2026-11-30.txt (68 tests, OK).
Other real runs: `run.py --demo` 1344 scans in 233 s, 3 ledgers, 5 closed trades each, scorecard built (no crash). `run.py` with no mode prints "choose --demo, --smoke, --counted or --scorecard". `run.py --smoke` once, live, read-only (see S8).
NOT run: `--counted` in any form (my attempt to show the lock message was refused by the tool permission layer, and you said not to). The counted gate is only evidenced by test_B_counted_gate_needs_release_file (passed) and by reading guards.py:84-92.

## Findings

### F1 MAJOR: an out-of-range number in a feed reply is not UNKNOWN, it aborts the whole scan
Evidence (probe, real output):
- `data.parse_candles([[1e20,...]])` -> OverflowError timestamp out of range; `[[1e12,...]]` -> OSError Errno 22; `/time` epoch 1e12 -> OSError, 1e20 -> OverflowError. Only the NaN/string/None cases are turned into FeedError (data.py:55 `fromtimestamp(_f(r[0]))`, data.py:152 same).
- engine.scan catches only FeedError (engine.py:139-142, 174-179). Through a LiveFeed with a fake gate serving one bad candle row, `Watcher.scan` raised OverflowError and wrote no state.json.
- Same setup with an open main-ledger position (stop 99.9) and bid 90: scan CRASH OverflowError, position still open, stop never checked, because bars are fetched before `_manage` (engine.py:173-195).
- run.py:141-146 swallows the exception, but stops the program after 10 in a row (about 2.5 hours at a 15 minute scan).
Why it matters: DESIGN rule "UNKNOWN counts as FAIL" and test H cover missing bars, not malformed numbers. One bad row from the venue blocks exit checks for the whole outage and can end the run.
Fix direction (not done): catch (OverflowError, OSError, ValueError) in parse_candles and skew_seconds and raise FeedError; also wrap the per-pair bars fetch so `_manage` always runs.

### F2 MAJOR: nothing stops two copies running at once
Evidence: no lock, pid or mutex code anywhere in `wkt_crypto\` (grep for lock|mutex|pid|msvcrt|fcntl found only the unrelated words). Two `Watcher` objects on one folder, one scan each at the same time: 8 decision lines, 4 unique ids (4 duplicate ids D000001..). Both load the same state.json and both would queue and fill the same signal, so the paper book double counts, and the two processes share one state.json.tmp.
Why it matters: run_watcher.ps1 can be started twice by double click, or by a scheduled task plus a manual start. Counted data would be corrupted silently.
Fix direction: exclusive lock file created at start of `--counted`, refuse to start if held.

### F3 MINOR: gate regex ends with `$`, which also matches before a trailing newline
`Gate.get(CB, "/time\n")` and `"/products/BTC-USD/ticker\n"` and Kraken `"/0/public/Ticker\n"` are ALLOWED (probe output; the URL string carries the newline). urllib 3.12 strips it (`Request("https://api.exchange.coinbase.com/time\n").full_url` -> `'.../time'`), so the real request is the allowed path. Harmless today, wrong in principle; use `fullmatch`. Everything else on the attack list was blocked before any transport call: `//time`, `/time/`, `../` traversal, `%2e`, `%2d`, lower-case pair, `?x=1` or `#frag` inside the path, `/orders`, `/accounts`, upper-case host, `host@evil.com`, `evil.com#host`, `host:443`, trailing dot, Kraken `/0/private/Balance`, any extra query name, method POST or lower-case `get`. Query injection through the pair value is escaped by urlencode (`XBTUSD&x=1` -> `XBTUSD%26x%3D1`; CRLF becomes `%0D%0A`). Kraken `pair` and Coinbase candle params accept any value text (only names are listed), still read-only public endpoints. Redirects: `_NoRedirect.redirect_request` returns None (probe), so a 3xx becomes an HTTP error, not a follow.

### F4 MINOR: the startup source scan is a tripwire for accidents, not a barrier
What it catches (probe): line-start `import socket|ssl|http.client|subprocess|asyncio|...` outside http_gate.py, any URL literal host not on the allowlist, banned words (order, cancel, holdings, accounts, POST, PUT, DELETE, PATCH) written whole.
NOT caught (all returned NOT CAUGHT): `import os, socket`; `import os;import socket`; `from os import system`; `__import__('soc'+'ket')`; `importlib.import_module`; `eval`, `exec`, `ctypes`, `os.system`, `_socket`, `urllib3`, `import http`, `pickle`; a banned word split (`'ord'+'er'`); a URL host built by concatenation; a multi-line `from x import (`. It also reads only `wkt_crypto\*.py` (top level) and `run.py`: a file in a subfolder or a new root file (for example `sitecustomize.py`) is not scanned. `code_sha256` is stamped on every log line but never compared to a frozen value at startup, so a changed file runs anyway. Fine for a trusted code base, do not describe it as sandboxing.

### F5 MINOR: key handling is clean, the secret check is thin
Clean (evidence): grep of `*.py`, `*.ps1`, `*.yaml`, `*.txt` for environ|getenv|token|secret|api_key|password|Authorization|importlib|__import__|eval(|exec(|ctypes|os.system found: one env read, `os.environ.get("WKT_COMMIT")` (engine.py:28), no key variable, no auth header (gate sends only `Accept` and `User-Agent: wkt-paper-watcher/1.0`, http_gate.py:40). Test K plants fake keys and passed. Config validator rejects a 32+ character string of `[A-Za-z0-9+/=_-]`, in values, lists and dict keys, and `mode: live` (probe). It ACCEPTS: 31 characters, a 20 character AKIA or Alpaca-style key, a JWT with dots, text with a colon or space, a big integer, and unknown key names such as `api_key` or `password` (probe). Also `WKT_COMMIT` is written to every log line unvalidated, so any text in that variable lands in decisions.jsonl and paper-trades.csv. No key is needed, so risk is low.

### F6 MINOR: kill and weekly checks fail open on NaN or text
`risk.loss_limit_hit` returns True for None or <= 0 (fail closed, probe: day_start None -> "daily kill switch", week_start None -> "weekly loss cap"), but `day_start = NaN` or an equity built from a NaN mark returns None (NOT blocked), and `day_start = "x"` raises TypeError. Reachable only from a damaged state.json or a NaN mark (marks come from check_quote, which rejects non-finite, so live risk is low). Fix: treat non-finite as UNKNOWN.

### F7 MINOR: `check_quote` with cross_mid 0 divides by zero; negative cross_mid is accepted
Probe: ZeroDivisionError for 0, `(True, None)` for -5. The live Kraken path rejects non-positive a/b first (data.py:182), so it cannot be reached from the real feed.

### F8 MINOR: a torn last row in paper-trades.csv is treated as already written, and the next append joins it
Probe: a torn `T000002,EXIT,2026-03-02T1` row (no newline) makes `_trade_keys()` contain ('T000002','EXIT'), so crash recovery skips replaying the real row (output: file ends with the torn fragment). `_flush` adds a leading newline for decisions.jsonl (tested, works) but not for the CSV (logio.py:95-104), so the next row is glued onto the fragment. Decision-log torn line handling works (replayed 1 line, fragment left, new line on its own line). The tear window is tiny (one fsynced append), so MINOR.

### F9 MINOR: hand-damaged state.json
Clean refusals (StateError, nothing changed): garbage text, binary bytes, empty file, a list. Tracebacks: `"ledgers": []` and `null` -> AttributeError at start; `"ledgers":{"main":{}}` or `"next_decision":"x"` -> starts, then KeyError on every scan, stops after 10. All fail closed, none write anything. Atomic save (tmp, fsync, os.replace) and journal replay worked: reload recovered 0, replay of already-written records replayed 0.

### F10 MINOR: KILL and WEEKLY_CAP are logged only when an entry attempt reaches `_blocked`
`_blocked` is called only from `_queue` and `_fill_pending` (engine.py:305, 335). Probe with a pending ticket: one KILL line per ledger, and three more calls added none (logged once, good). By code reading (not run): a day when the kill trips and no signal arrives has no KILL line, so the scorecard and logs cannot show kill days. Suggest calling the check once per scan.

### F11 NOTE: stale marks
Marks update only on a healthy quote (engine.py:157-160). During an outage or frozen quote the kill switch, weekly cap and equity use the last good bid, and the end rule closes at that mark (probe: end rule after 2026-03-02 closed the zac position at the stored mark, cash 99773.36, then `ended`, second scan returns `{'ended': True}`). The mark age is not logged on the END_RULE exit.

### F12 NOTE: what Zac sees on the scorecard
- Two pass lines: the F95 row is labeled "PASS LINE per the devils-advocate ruling", the 30 bps row "the judging level named in the build brief" (scorecard.py:96-97), config `pass_haircut_bps` is 30 and the entry filter uses 30. CHANGES file section 2 explains it, the page does not.
- No verdict line, no equity or percent return per ledger (the "Open now" line shows cash, not equity). Zac cannot tell pass from fail without reading the F95 row and the counted number.
- F95 and the 100 bps row are the same math (95 + 5 each side), so the two rows are identical (demo output: -2.34 and -2.34).

### F13 NOTE: counting rule can double count after a data hiccup
`st["runs"].pop(pair)` runs on any hard-filter FAIL or UNKNOWN indicator (engine.py:240, 247), so the same setup can count again after one bad bar. Intended break is "no setup"; a data UNKNOWN is not a break. Counts feed the 20 and 50 trade gates.

### F14 NOTE: setup on a clean machine
requirements.txt lists only `PyYAML`. `zoneinfo("America/New_York")` needs the `tzdata` package on Windows (this PC has tzdata 2026.3, so nothing failed here). run_watcher.ps1 hard-codes the Python path and run.py hard-codes `WATCH_DIR` (LOCAL-PATHS rule: no hard-coded paths). README step 6 uses plain `python`.

### F15 NOTE: Zac-ledger behavior that may surprise
Variant A works as designed (probe): out of window a touched stop only sets `touched` (09:00 ET: no exit); at the next window it sells at that window's bid. If price recovered to 103 the position is still sold at 103 and labeled STOP_WINDOW. Bid 90 with touched=target -> STOP_WINDOW, r_net -4.85. Window edges correct: 17:00Z Mar 2 (12:00 EST) in, 16:59Z out; 16:00Z Mar 9 (12:00 EDT) in, 17:00Z out. Empty `windows_et: []` passes validate (reasoned from config.py:139-141, not run) which would stop the zac ledgers from ever filling or exiting. With `fee_bps_each_side` above 0, `by_cash` ignores the entry fee, so cash could dip below zero by the fee (reasoned, config is 0).

## Check results (the eight areas)
| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | No keys | PASS (F5 notes) | grep result above, headers generic, test K pass |
| 2 | No write path | PASS (F3, F4 notes) | 29 gate cases, only intended reads allowed, redirects off |
| 3 | Kill switch and caps | PASS (F6, F10) | pending ticket queued before kill dropped on main and zac (positions 0, pending 0); control case filled (1 and 1); KILL once; day_start None blocked; weekly cap blocked; breaker and ended block; open position not force closed (1 before, 1 after kill plus `_manage`) |
| 3b | ET roll and DST | PASS | probe: 2026-03-08 05:00Z -> day 2026-03-08; 2026-03-09 04:00Z -> week 2026-03-09 (Mon); 2026-11-02 05:00Z -> week 2026-11-02; day does not roll at 04:59Z |
| 4 | Stop logic | PASS | main: bid 98.01 no exit, bid == stop exits at 98.0, gap bid 97 exits at 97.0 (worse than stop), target 105 exits at 105, bid 106 exits at target 105, time stop 72h exits and 71.9h does not; bar backstop: both in one bar -> stop first, gap open 96 -> raw 96, bar before entry skipped, h below target plus haircut no exit; zac: haircut-adjusted trigger (98.2 -> stop, 98.4 -> none, 105.4 -> target, 105.2 -> none); double `_manage`: one EXIT row, cash 1009.385 equals final equity, no negative cash; $60 book sizes to 0.00025 BTC (cap binds) |
| 5 | UNKNOWN is FAIL | FAIL on malformed numbers (F1), PASS on the rest | NaN, inf, strings, None, bool, wrong row length, dict row, empty list, error body, wrong order, duplicate times (last wins silently), missing bid/ask/time, crossed, 1e308 -> FeedError or UNKNOWN. Impossible bars (h<l, c<=0, v<0) are caught later by scoring.bars_valid |
| 6 | State and logs | PASS WITH NOTES (F2, F8, F9) | see findings |
| 7 | Counting and cost ladder | PASS (F13 note) | net_at(100,110,1,5,95,0)=7.9000475 equals hand calc; net_at(100,100,1,30,0,0)=-0.6; main actual net 3.694 equals ladder row 15; weekend extra haircut is in the actual fill but not in the recomputed ladder (by design) |
| 8 | Zac walkthrough | PASS WITH NOTES | S8 below |

## S8 walkthrough as Zac
1. Open PowerShell, run the README demo line. It prints `demo: {...}` and `outputs in ...\demo-out` after 233 s (README says about 3 minutes, correct). Without a mode the program says "choose --demo, --smoke, --counted or --scorecard".
2. Smoke (live, once): all three pairs healthy. BTC bid 59467.64 ask 59467.65, ETH 1661.44/1661.52, SOL 72.52/72.53; quote ages 0.61, 1.57, 1.41 s; Kraken mid within 5 bps; 131 candles each, `includes_unfinished_bar: true`, `settled_window_ok: true`; clock skew -1.84 s (limit 5). Wrote only `D:\WKP\Investing\watch-week\crypto\test\smoke-preflight.json` (overwritten by my run). GO-COUNTED.flag does not exist. Note my smoke ran from the snapshot, same config hash c79888402483654f.
3. Open demo-out\scorecard.md: readable, but see F12 (two pass lines, no verdict, no equity). README does not explain how to read it or what "Survives" means.
4. A failed `--counted` start raises a Python traceback (GuardError), not a plain sentence (from code, guards.py:90-92; not run).
5. The README does not say what to do if the PC sleeps beyond the OFFLINE gap or how to stop the loop (close the window).

## Not verified
Real run of `--counted`; a multi-day live run; Coinbase and Kraken terms (README lists as open); behavior under disk full (reasoned only: state write is atomic, decision append is journaled); real phone or second machine.

## Recheck 2026-11-30 evening
Tester: software-tester. Report only, no code edited, no GO-COUNTED.flag, no `--counted`, nothing pushed. Snapshot `D:\WKP\scratch\crypto-recheck\snap\` (python -I), probes in `...\crypto-recheck\probes\`.

### Verdict: PASS WITH NOTES (no blocker, no open MAJOR)

| Check | Result | Evidence |
|---|---|---|
| F1 out-of-range feed number | FIXED, holds | `data._epoch` wraps fromtimestamp, catches OverflowError, OSError, ValueError, raises FeedError. Probe: candle time and /time epoch of 1e12, 1e20, -1e20, 1e308, -1e12 all give FeedError "timestamp out of range"; NaN, "x", None give FeedError. End to end `Watcher.scan` through a LiveFeed with a 1e20 candle row: scan returned normally, state.json written (before the fix it crashed with OverflowError). Test at tests line 1071 covers it too. |
| F2 two copies on one folder | FIXED, holds | `guards.acquire_lock` (msvcrt LK_NBLCK on watcher.lock), called in run.py:125 after the counted gate. Probe with a real second process: holder prints HELD, second in-process call and a second python process both refused with GuardError "another watcher already holds this folder, not starting"; after the holder was killed the lock was acquired again (no stale lock); a different folder is independent. Not run through `run.py --counted` (forbidden). |
| Label-only scorecard change | CONFIRMED | Diff of scorecard.py against my earlier snapshot, only lines 96-97: F95 label is now "STRESS: 95 bps fee plus 5 bps haircut each side ... not the pass line", the 30 bps row "PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4)". Keys, logic and numbers untouched. Matches CHANGES section 2 row 1. |
| Config hash | c79888402483654f, unchanged | computed in snapshot and in the live folder |
| code_sha256 | e62e3c8de51b035f6e4aa08153138936696728f271dff72aff51042f1365ecea | computed in snapshot and live folder; matches CODE-SHA256.txt header; all 16 per-file sha256 values in CODE-SHA256.txt matched my own sha256sum of the snapshot |
| Full suite | 70 tests, OK | `python -I tests/test_crypto.py`, Ran 70 tests in 25.7 s, matches TEST-RESULTS-2026-11-30.txt |

### Notes (not blockers)
- N1: The lock is only taken on the `--counted` path. Demo, smoke and scorecard modes do not take it (they write elsewhere or read only; not tested for clashes). Fine.
- N2: Older findings F3 to F15 were not retested and no change to those files is visible except data.py, guards.py, run.py, scorecard.py (the only diffs against my first snapshot besides docs, config.yaml and test file). F10, F12 (page still has no verdict line, F95 and 100 bps rows identical math) and F13 still stand as reported.
- N3: The lock is held by the open file handle; if someone deletes watcher.lock while it runs a second copy could start (not tested).
