# Watch week scorecard (paper only)

Generated 2026-12-03 21:00 UTC. Config hash counted: b559c847b5717f4a. Source files: decisions.jsonl (17443 lines, 17443 with this hash), paper-trades.csv (15 rows, 15 with this hash). 

Not financial advice. No real order was ever placed. Trades are our own simulated fills.

## Frozen config
- Counting only lines and trades carrying hash b559c847b5717f4a. Lines under any other hash (not counted): 0.
- 2026-12-01T14:20:02Z: hash b559c847b5717f4a (previous None). first start

## Labeled assumptions (placeholders, not measured)
- Fill at the next 1-hour bar open after the signal bar closes (main ledger) or at the next session open (Zac-can-act ledger), plus slippage 5 bps each side.
- Fee line 0 bps each side, sell regulatory fee 0.0 bps. Placeholders until set from a real source.
- Data feed iex (IEX only, thinner than the full tape). Simulated book start 100000.00 (a placeholder size, judge results in percent).
- Exits are checked against hourly high and low. If stop and target are both inside one bar, the stop is assumed to hit first. A gap through the stop fills at the worse of the stop and the bar open.
- End rule: last day 2026-12-24. Open trades are closed at the last mark seen by the final scan (close to, not equal to, the official close).

## Counts (each traceable to lines in decisions.jsonl)
- COUNTED decisions (score 70 or higher, once per setup): 7. TRADE 7, WATCH 0. These are the decisions that count toward the 50.
- Evaluation lines (TRADE, SKIP, WATCH), all logged, NOT the counted number: 17360. TRADE 7, WATCH 9, SKIP 17344.
- Fresh evaluations (a new closed bar was actually scored): 177. TRADE 7, WATCH 9, SKIP 161.
- Fresh evaluations by regime tag: RANGE 177.

## MAIN ledger (fills at the next hourly bar open)
- Paper trades opened: 6. Closed: 2 (of those closed by the end rule at the last mark: 0). Still open, not in P and L: 4.
- Win rate (net above zero, at the run's own 5 bps haircut): 0 of 2 = 0.0 percent.
- Average R (net P and L over risk at entry): -1.030 over 2 trades.
- Gross P and L (before slippage and fees): -770.36
- Net P and L (after slippage and fees): -814.74 (-0.815 percent of the simulated book)
- Max drawdown on realized net P and L: 814.74 (0.815 percent of peak equity). Open positions and unrealized swings are not in this figure.

Haircut view (slippage each side recomputed from raw prices; 15 and 30 are stress levels, not measured; share counts were sized at the run's own haircut):

| Slippage each side | Net P and L | Per trade | Percent of book | Positive |
|---|---|---|---|---|
| 5 bps | -814.74 | -407.37 | -0.815 | no |
| 15 bps | -903.49 | -451.75 | -0.903 | no |
| 30 bps | -1036.61 | -518.31 | -1.037 | no |

Small-account sizing view: the same signals sized as if the account were $60 (fractional shares allowed, same risk tiers, same 25 percent cap; fractional stop orders and the broker's minimum order are NOT VERIFIED):

| Slippage each side | Net P and L on $60 | Percent of $60 |
|---|---|---|
| 5 bps | -0.4917 | -0.820 |
| 15 bps | -0.5452 | -0.909 |
| 30 bps | -0.6254 | -1.042 |

Sizing view detail: size bound by position cap 1, risk 1. Positions under $1 of notional (likely below a broker minimum): 0 of 2.

Results split by regime tag at entry:

| Regime | Trades | Wins | Net P and L |
|---|---|---|---|
| RANGE | 2 | 0 | -814.74 |
- Day trades (opened and closed the same ET day): 1. Most in any rolling 5 trading days: 1 (limit 3). Most in one calendar month: 1 (limit 3). Entries refused by the PDT guard: 1. Rule text NOT confirmed, holidays not modeled.

Every closed trade (trace):

| Trade | Symbol | Opened by decision (jsonl line) | Closed by decision (jsonl line) | Exit | Gross | Net | R |
|---|---|---|---|---|---|---|---|
| T0002 | XLV | D000589 (589) | D002908 (2908) | stop | -284.77 | -309.6 | -1.042 |
| T0004 | AMZN | D002920 (2920) | D010218 (10218) | stop | -485.59 | -505.14 | -1.019 |

## ZAC-CAN-ACT ledger (fills only at the next trading session open; go-live is judged here)
- Paper trades opened: 5. Closed: 2 (of those closed by the end rule at the last mark: 0). Still open, not in P and L: 3.
- Win rate (net above zero, at the run's own 5 bps haircut): 0 of 2 = 0.0 percent.
- Average R (net P and L over risk at entry): -1.747 over 2 trades.
- Gross P and L (before slippage and fees): -900.34
- Net P and L (after slippage and fees): -949.79 (-0.950 percent of the simulated book)
- Max drawdown on realized net P and L: 949.79 (0.950 percent of peak equity). Open positions and unrealized swings are not in this figure.

Haircut view (slippage each side recomputed from raw prices; 15 and 30 are stress levels, not measured; share counts were sized at the run's own haircut):

| Slippage each side | Net P and L | Per trade | Percent of book | Positive |
|---|---|---|---|---|
| 5 bps | -949.79 | -474.89 | -0.950 | no |
| 15 bps | -1048.69 | -524.35 | -1.049 | no |
| 30 bps | -1197.04 | -598.52 | -1.197 | no |

Small-account sizing view: the same signals sized as if the account were $60 (fractional shares allowed, same risk tiers, same 25 percent cap; fractional stop orders and the broker's minimum order are NOT VERIFIED):

| Slippage each side | Net P and L on $60 | Percent of $60 |
|---|---|---|
| 5 bps | -0.5701 | -0.950 |
| 15 bps | -0.6295 | -1.049 |
| 30 bps | -0.7187 | -1.198 |

Sizing view detail: size bound by position cap 2. Positions under $1 of notional (likely below a broker minimum): 0 of 2.

Results split by regime tag at entry:

| Regime | Trades | Wins | Net P and L |
|---|---|---|---|
| RANGE | 2 | 0 | -949.79 |
- Day trades (opened and closed the same ET day): 0. Most in any rolling 5 trading days: 0 (limit 3). Most in one calendar month: 0 (limit 3). Entries refused by the PDT guard: 0. Rule text NOT confirmed, holidays not modeled.

Every closed trade (trace):

| Trade | Symbol | Opened by decision (jsonl line) | Closed by decision (jsonl line) | Exit | Gross | Net | R |
|---|---|---|---|---|---|---|---|
| Z0003 | XLF | D001710 (1710) | D010219 (10219) | stop | -617.7 | -642.42 | -2.452 |
| Z0004 | XLV | D000589 (589) | D010760 (10760) | stop | -282.64 | -307.37 | -1.042 |

## Buy-and-hold baseline (SPY, same IEX bars, from the scan marks in decisions.jsonl)
- SPY mark 734.84 at 2026-12-01T14:30:12Z (line 21) to 739.04 at 2026-12-03T20:59:24Z (line 17442): 0.572 percent.
- main ledger net P and L as percent of the book: -0.815 percent (versus baseline 0.572).
- zac ledger net P and L as percent of the book: -0.950 percent (versus baseline 0.572).

## Plan checks (the numbers, not a verdict)
- Counted decisions: 7 (the plan asks for 50).
- Zac-ledger closed trades: 2. About 20 means the plumbing works, 50 or more is needed before any edge claim.
- Zac-ledger net P and L at 30 bps each side: -1197.04 (NOT positive). The plan passes only if this is positive.
- This scorecard is evidence for the trading-director and Zac. It never says go live.

## Skip reasons (SKIP lines)
- max open positions reached: 7120
- bar already evaluated, nothing new: 6997
- already holding or signal pending: 3006
- no setup on the latest closed bar: 161
- FAIL: 60

Checks for QA: totals above equal the sums of the table rows; decision ids resolve to decisions.jsonl lines; if results look too good, check the haircut and the stop-first assumption before believing them.
