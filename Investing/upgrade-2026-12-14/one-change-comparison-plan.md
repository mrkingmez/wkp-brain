# One-change-at-a-time comparison plan (trading-director, 2026-12-14)

Rule: one change per step, compared to a saved baseline before the next. Paper only, no real orders.

Baseline saved 2026-12-14 11:4x ET: `Investing\trend-ledger\baseline-2026-12-14\` (state.json, trades.csv, SUMMARY.txt, ledger.py.orig). 4 closed trades, 0 winners, -$3.01, PONS open.

| Step | Change | Compared how | Result |
|---|---|---|---|
| 1 | Exit check every minute (new task WKT-Trend-Exits, `ledger.py --exits-only`) | Replay the 4 closed trades on Coinbase 1-minute candles: first minute whose low touched the stop vs the recorded 15-minute exit | Total -3.01 (old) vs -2.99 (new). Same sign on every trade. Differences are cents. |
| 2 | Stop fill = worse of stop price and current bid, plus slippage; a low that touched the stop between checks counts as a stop-out | Same replay, fill at min(stop, minute open) | Included in the same replay (steps 1 and 2 are coded as two edits but the replay only separates them by trade: ETC and ENA no change, AERO +0.02, FET same fill price but touched the stop at 05:18, 754 minutes before the recorded 17:52 exit) |
| 3 | Crypto guard (separate task, reads watcher state, does not touch the frozen watcher) | Offline tests (5 pass) and one live run reading the real state | Detection and flag live. Auto-restart built, OFF until Zac says yes. |
| 4 | Report only (pattern-historian) | n/a | see its file in this folder |

Next change rules: wait for 20 or more new closed trend-ledger trades (or 50 counted stock decisions) before judging any entry or exit rule. The sample of 4 cannot rank a rule.

Honest limits: the replay uses Coinbase minute candles as a stand-in for the bid; it covers only 4 trades; the new stop-between-checks rule can only change results on trades opened after 2026-12-14 11:50 ET in live running. A replay is not a live test.

## Step 4 result (pattern-historian, pre-registered, held-out 2025-01 to 2026-11)
VERDICT NOT SUPPORTED: skipping trend_pullback when SPY is falling has no support. Held-out 30 bps: falling 150 trades -0.225R, rising 701 trades -0.601R; at 30 bps the setup loses in every regime. Samples are clustered, so real intervals are wider than printed. Files: `pattern-pullback-falling-markets.md`, `results.json`, scripts, PREREG.
