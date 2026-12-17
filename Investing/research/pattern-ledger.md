# Pattern ledger

Owner: pattern-historian. Created 2026-12-08. Read before testing anything. A failed idea is not re-tested on the same data and called new.

| # | Question | Data | Dates | Held-out dates | Variants | Result | Verdict | Date |
|---|---|---|---|---|---|---|---|---|
| P1 | How often do the 20 watch-list names open below the prior close by more than 0.5, 1, 1.5, 2, 3 percent, per open and per 5-session hold? | replay\data\stocks-1day.json.gz (IEX daily, split adjusted, not dividend adjusted) | 2022-01 to 2025-12; 2026-01 to 11 as check | Not a held-out test. HOLDOUT.md months and 2026 are now SEEN for gap-based rules | 5 thresholds, set before the run | All 20, one open: 22.9 / 11.7 / 6.4 / 3.7 / 1.5 percent. 5-session hold: 67.6 / 41.1 / 24.7 / 15.1 / 6.5. More frequent in single stocks and when SPY is at/below its 200-day. Files: replay\patterns\2026-12-08-gap-study-* | Description only, no rule | 2026-12-08 |
| P2 | Does the stocks trend_pullback setup (frozen rules) do worse when SPY is falling (below SMA50 or SMA200 and 20-session return down) than rising? | replay\data hourly and daily IEX, 20 watcher symbols, vendored watcher scoring | Signals 2022-01-03 to 2026-11-25 | Held-out: 2025-01 to 2026-11 signals (weak, see report). Spent for SPY-trend splits | 3 regime definitions, 2 cost levels, 1 run | Held-out falling 143/150 trades, avg R +0.163 / -0.225 (5 / 30 bps); rising 641/701, -0.125 / -0.601. Falling not worse. Files: upgrade-2026-12-14\pattern-pullback-falling-markets.md | NOT SUPPORTED | 2026-12-14 |
