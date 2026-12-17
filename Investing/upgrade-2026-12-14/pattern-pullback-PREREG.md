# PREREG: trend_pullback in falling vs rising markets
Written 2026-12-14 before any code was run on the data (pattern-historian). Ledger row to be added: P2.

Question: does the watcher's stocks trend_pullback setup (frozen rules: score >= 70, Monday needs >= 90, stop 2 x ATR14 on 1-hour bars, target 2.5R, time stop at the 10:00 open of the 5th session after entry) behave differently when SPY is falling?

Data: cached IEX hourly and daily bars in Investing\replay\data (pulled 2026-12-08), 20 watcher symbols, hourly 2021-11-01 to 2026-11-30, daily from 2020-10-01. No new pull.
Signal bar: last completed regular-hours hourly bar. Fill: open of the 10:00 ET bar of the next session (Zac-can-act ledger, no gap cancel). One open or pending trade per symbol. No 4-position cap and no brakes (signal level study, so regime effects are not mixed with portfolio rules). Mood = SPY hourly market_mood with the watcher's own code.
Regime, set on the previous completed SPY daily close before the signal date (past only):
 - PRIMARY FALLING = (close < SMA50 OR close < SMA200) AND 20-session return < 0
 - PRIMARY RISING  = close > SMA50 AND close > SMA200 AND 20-session return > 0
 - MIXED = everything else
 - Secondary cuts, reported but not used for the verdict: below SMA50 only + ret20<0; below SMA200 only + ret20<0. (3 definitions in total, all listed here before the run.)
Costs: 5 and 30 bps per side (haircut on entry and exit fill). Nothing else varied.
Split, fixed now: DESIGN = signals dated 2022-01-03 to 2024-12-31 (descriptive only). HELD-OUT = signals dated 2025-01-01 to 2026-11-25 (the verdict part). Nothing is fit or chosen on either part, so the split is a consistency check, not a tuning guard.
Disclosure: HOLDOUT.md months for the regime-routing family are spent, and the earlier replay already showed overall variant A results for 2025-2026 months. This study is a new question (a split by SPY trend, not the 4-regime router), but the author has seen overall pullback-containing results for these dates. Held-out here is weaker than clean.
Verdict rule, fixed now: SUPPORTED = held-out FALLING n >= 30 and RISING n >= 30, falling mean net R (30 bps) below rising mean, bootstrap 95% interval of the difference (resampling by trade) entirely below 0, and design shows the same sign. NOT SUPPORTED = both n >= 30 and that interval includes 0 or is above 0. TOO FEW = held-out falling n < 30 (or rising n < 30).
Trades from the same day and same symbols cluster; the interval treats trades as independent and is therefore too narrow. Stated, not corrected.
Baselines: do nothing = 0R; SPY buy and hold over the same days (sum of daily close-to-close returns on days classified in the regime) and over the whole split.
Max drawdown: trades sorted by entry time, cumulative sum of R (no compounding), peak-to-trough.
