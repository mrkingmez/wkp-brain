# trend_pullback in falling vs rising markets (pattern-historian, 2026-12-14)
Report only. No rule change, no orders, no keys, $0. Pre-registration written before the run: `pattern-pullback-PREREG.md` (same folder). Scripts: `pullback_signals.py`, `pullback_analyze.py`. Raw numbers: `results.json`.

## VERDICT: NOT SUPPORTED
The idea "trend_pullback does worse when SPY is falling" is not supported, and the data point the other way. Both groups have more than 30 trades in both halves. Held-out, falling markets lost less than rising markets (30 bps: -0.225R vs -0.601R per trade, difference +0.376R, bootstrap 95% interval +0.09 to +0.67). Design half, same sign, interval touches 0. This is not evidence that falling markets are good for the setup: at 30 bps the setup loses in every regime. It is evidence that a "skip pullbacks when SPY is falling" filter has no support here.

## What was run
- Source: cached Alpaca IEX hourly and daily bars already on disk (Investing\replay\data, pulled 2026-12-08, split adjusted, not dividend adjusted). No new pull. Hourly 2021-11-01 to 2026-11-30, daily 2020-10-01 to 2026-11-30. Hourly older than two years WAS available in this cache, so no daily approximation was used for the setup itself.
- Symbols: the watcher's 20 (SPY QQQ IWM DIA XLK XLF XLE XLV AAPL MSFT NVDA AMZN GOOGL META TSLA JPM XOM UNH COST AMD). The vendored scoring code was checked equal to D:\WKP\software\wkt-alpaca-watcher\config.yaml on rules, scoring, filters, fills, session bars, symbols and lookback (assert passed).
- Setup: the watcher's own scoring on completed regular-hours hourly bars, 173,355 evaluations, 7,621 raw signals where trend_pullback was the best setup at score 70 or more (Monday needs 90). Fill at the 10:00 ET open of the next session (Zac-can-act ledger), stop 2 x ATR14, target 2.5R, time stop at the 10:00 open of the 5th session, stop checked before target on a bar. One open trade per symbol. After that rule: 2,337 trades at 5 bps and 2,516 at 30 bps, of which 1,429 and 1,539 are in the design window and 881 and 949 in the held-out window (the rest fall outside both windows or in the unclassified warm-up; exits depend on cost, so counts differ).
- Regime on the previous completed SPY daily close: FALLING = below SMA50 or SMA200 AND 20-session return below 0. RISING = above both AND 20-session return above 0. MIXED = the rest. Fixed in the pre-registration before the run.
- Split fixed before looking: DESIGN signals 2022-01-03 to 2024-12-31 (descriptive), HELD-OUT signals 2025-01-01 to 2026-11-25. Nothing was fit on either.
- Variants tried: 3 regime definitions (primary plus two secondary cuts), 2 cost levels. One run each. No other variant.

## Results (net R per trade, costs applied on both sides; win rate with Wilson 95% interval; avg R with +/-1.96 se interval)
Held-out 2025-01 to 2026-11
| Cost | Regime | Trades | Win rate (95%) | Avg R (95%) | Net R | Max drawdown R | Stop/Target/Time |
|---|---|---|---|---|---|---|---|
| 5 bps | FALLING | 143 | 43.4% (35.5-51.5) | +0.163 (-0.131 to +0.458) | +23.4 | 25.5 | 54/27/19% |
| 5 bps | RISING | 641 | 31.8% (28.3-35.5) | -0.125 (-0.249 to -0.002) | -80.3 | 92.5 | 66/23/12% |
| 5 bps | MIXED | 97 | 39.2% (30.1-49.1) | +0.097 (-0.233 to +0.427) | +9.4 | 16.1 | 56/28/17% |
| 5 bps | ALL | 881 | 34.5% | -0.054 (-0.162 to +0.054) | -47.6 | 73.8 | |
| 30 bps | FALLING | 150 | 34.0% (26.9-41.9) | -0.225 (-0.499 to +0.048) | -33.8 | 36.2 | 62/22/16% |
| 30 bps | RISING | 701 | 23.8% (20.8-27.1) | -0.601 (-0.705 to -0.497) | -421.2 | 421.2 | 74/15/11% |
| 30 bps | MIXED | 98 | 30.6% (22.4-40.3) | -0.372 (-0.677 to -0.068) | -36.5 | 46.3 | 61/19/19% |
| 30 bps | ALL | 949 | 26.1% | -0.518 (-0.612 to -0.424) | -491.5 | 497.2 | |

Design 2022-01 to 2024-12
| Cost | Regime | Trades | Win rate (95%) | Avg R (95%) | Net R | Max drawdown R |
|---|---|---|---|---|---|---|
| 5 bps | FALLING | 298 | 36.6% (31.3-42.2) | +0.053 (-0.124 to +0.230) | +15.8 | 45.9 |
| 5 bps | RISING | 905 | 38.3% (35.2-41.6) | +0.062 (-0.044 to +0.168) | +55.8 | 65.0 |
| 5 bps | MIXED | 226 | 32.3% (26.5-38.6) | -0.121 (-0.316 to +0.074) | -27.4 | 56.4 |
| 5 bps | ALL | 1,429 | 37.0% | +0.031 (-0.052 to +0.113) | +44.2 | 67.5 |
| 30 bps | FALLING | 315 | 31.1% (26.3-36.4) | -0.260 (-0.427 to -0.093) | -81.9 | 97.7 |
| 30 bps | RISING | 983 | 28.6% (25.8-31.5) | -0.438 (-0.532 to -0.343) | -430.2 | 433.5 |
| 30 bps | MIXED | 241 | 27.8% (22.5-33.8) | -0.444 (-0.620 to -0.268) | -107.0 | 115.1 |
| 30 bps | ALL | 1,539 | 29.0% | -0.402 (-0.477 to -0.327) | -619.1 | 622.0 |
Difference falling minus rising, avg R, bootstrap 95%: design 5 bps -0.21 to +0.20, design 30 bps -0.01 to +0.37, held-out 5 bps -0.03 to +0.61, held-out 30 bps +0.09 to +0.67.
Secondary cuts, held-out: below SMA50 only and 20-day down: 75 trades (5 bps, -0.105R), 78 (30 bps, -0.453R). Below SMA200 only: 1 and 2 trades, too few to say. Below both: 67 trades (5 bps +0.429R; 30 bps +0.005R); design below both: 156 and 161 trades (+0.226R; -0.018R). So the "falling" result is carried by the deeper-trouble group (below both averages); the shallow 50-only group is no better than rising. Reported, not used for the verdict.

## Baselines
- Do nothing: 0R, 0 percent.
- SPY buy and hold, sum of daily close-to-close returns (not compounded; an approximation): design period +25.6 percent total, of which +0.2 on the 255 FALLING days, +18.6 on 378 RISING days, +6.8 on 120 MIXED days. Held-out period +22.9 total: +4.4 on 129 FALLING days, +5.1 on 288 RISING days, +13.3 on 60 MIXED days.
- R is not a percent of an account, so the setup is not directly comparable to SPY. At 30 bps the setup's net R is below zero in every regime in both halves except the 200-only cells of 1 or 2 trades, so it lost to doing nothing. At 5 bps the only positive held-out cells are FALLING (+23.4R) and MIXED (+9.4R), and RISING is negative (-80.3R).

## Confidence and the small count
- FALLING held-out: 143 and 150 trades. Enough to clear the 30 floor, not enough to pin an average: the 95% interval on avg R is about +/-0.3R wide each side (e.g. +0.163R with -0.131 to +0.458 at 5 bps).
- The intervals treat trades as independent. They are not: signals come in clusters on the same days across 20 correlated names, and one market selloff can supply dozens of trades. The real intervals are wider than printed. The "effective" number of independent events is much smaller than 143.
- Held-out contains few separate falling episodes (129 SPY days classed falling in 2025-2026). One episode could produce the whole result.
- Win rate 34 to 43 percent falling vs 24 to 32 percent rising: the same direction as avg R.

## Why rising looked worse (an observation, not tested)
Rising held-out trades stop out more (66 to 74 percent) and reach the target less (15 to 23 percent). A stop of 2 x hourly ATR is a small distance, so 30 bps per side is a large share of 1R. This cost-to-risk drag hits every regime, which is why 30 bps turns almost every cell negative. I did not test why falling is better; do not read it as a reason to favour falling markets.

## Honesty list
- Held-out is weaker than clean. The December 8 replay already looked at overall variant A over these dates, and the author knows market history through mid 2026. Nothing was tuned on either half, but the split is a consistency check, not a locked test. The 2025-2026 months are now SEEN for any rule that splits on SPY trend. The earlier regime-routing held-out months remain spent for that family.
- Survivorship: 20 names chosen in 2026 (NVDA, META, etc. that did well). Thin IEX volume. Dividends not adjusted.
- Lookahead: regime uses only daily bars before the signal date; signals use completed hourly bars. The live watcher can see a partial 9:00 bar at 9:31, which this study does not model (earlier calibration: 11 of 15 live entries matched in the replay).
- Signal-level study: no 4-position cap, no PDT guard, no day or week kill switch, no sizing. Trade counts are higher than an account could take. Not an account result.
- No gap cancel (Zac-can-act ledger style). Gapped stops fill at the open, as in the watcher.
- Not a promise and not a reason to change or go live. No second party recomputed it.
- Not available: SIP data, borrow or tax effects, an independent re-implementation, any data after 2026-11-30.
