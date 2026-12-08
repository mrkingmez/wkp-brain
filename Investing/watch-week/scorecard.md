# Watch week scorecard (paper only)

Generated 2026-12-08 21:00 UTC. Config hash counted: b559c847b5717f4a. Source files: decisions.jsonl (39165 lines, 39165 with this hash), paper-trades.csv (27 rows, 27 with this hash). 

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
- COUNTED decisions (score 70 or higher, once per setup): 14. TRADE 11, WATCH 3. These are the decisions that count toward the 50.
- Evaluation lines (TRADE, SKIP, WATCH), all logged, NOT the counted number: 39000. TRADE 11, WATCH 28, SKIP 38961.
- Fresh evaluations (a new closed bar was actually scored): 506. TRADE 11, WATCH 28, SKIP 467.
- Fresh evaluations by regime tag: RANGE 506.

## MAIN ledger (fills at the next hourly bar open)
- Paper trades opened: 9. Closed: 6 (of those closed by the end rule at the last mark: 0). Still open, not in P and L: 3.
- Win rate (net above zero, at the run's own 5 bps haircut): 1 of 6 = 16.7 percent.
- Average R (net P and L over risk at entry): -0.453 over 6 trades.
- Gross P and L (before slippage and fees): -535.99
- Net P and L (after slippage and fees): -677.41 (-0.677 percent of the simulated book)
- Max drawdown on realized net P and L: 1041.01 (1.037 percent of peak equity). Open positions and unrealized swings are not in this figure.

Haircut view (slippage each side recomputed from raw prices; 15 and 30 are stress levels, not measured; share counts were sized at the run's own haircut):

| Slippage each side | Net P and L | Per trade | Percent of book | Positive |
|---|---|---|---|---|
| 5 bps | -677.42 | -112.90 | -0.677 | no |
| 15 bps | -960.26 | -160.04 | -0.960 | no |
| 30 bps | -1384.52 | -230.75 | -1.385 | no |

Small-account sizing view: the same signals sized as if the account were $60 (fractional shares allowed, same risk tiers, same 25 percent cap; fractional stop orders and the broker's minimum order are NOT VERIFIED):

| Slippage each side | Net P and L on $60 | Percent of $60 |
|---|---|---|
| 5 bps | -0.4155 | -0.693 |
| 15 bps | -0.5864 | -0.977 |
| 30 bps | -0.8428 | -1.405 |

Sizing view detail: size bound by position cap 4, risk 2. Positions under $1 of notional (likely below a broker minimum): 0 of 6.

Results split by regime tag at entry:

| Regime | Trades | Wins | Net P and L |
|---|---|---|---|
| RANGE | 6 | 1 | -677.41 |
- Day trades (opened and closed the same ET day): 2. Most in any rolling 5 trading days: 2 (limit 3). Most in one calendar month: 2 (limit 3). Entries refused by the PDT guard: 2. Rule text NOT confirmed, holidays not modeled.

Every closed trade (trace):

| Trade | Symbol | Opened by decision (jsonl line) | Closed by decision (jsonl line) | Exit | Gross | Net | R |
|---|---|---|---|---|---|---|---|
| T0002 | XLV | D000589 (589) | D002908 (2908) | stop | -284.77 | -309.6 | -1.042 |
| T0004 | AMZN | D002920 (2920) | D010218 (10218) | stop | -485.59 | -505.14 | -1.019 |
| T0001 | UNH | D000039 (39) | D017505 (17505) | target | 1203.92 | 1178.34 | 2.473 |
| T0005 | GOOGL | D006846 (6846) | D018069 (18069) | stop | -484.6 | -506.96 | -1.022 |
| T0007 | DIA | D017510 (17510) | D021491 (21491) | stop | -150.96 | -175.46 | -1.075 |
| T0003 | IWM | D001707 (1707) | D030138 (30138) | stop | -333.99 | -358.59 | -1.035 |

## ZAC-CAN-ACT ledger (fills only at the next trading session open; go-live is judged here)
- Paper trades opened: 7. Closed: 5 (of those closed by the end rule at the last mark: 0). Still open, not in P and L: 2.
- Win rate (net above zero, at the run's own 5 bps haircut): 1 of 5 = 20.0 percent.
- Average R (net P and L over risk at entry): -0.626 over 5 trades.
- Gross P and L (before slippage and fees): -181.28
- Net P and L (after slippage and fees): -305.58 (-0.306 percent of the simulated book)
- Max drawdown on realized net P and L: 949.79 (0.948 percent of peak equity). Open positions and unrealized swings are not in this figure.

Haircut view (slippage each side recomputed from raw prices; 15 and 30 are stress levels, not measured; share counts were sized at the run's own haircut):

| Slippage each side | Net P and L | Per trade | Percent of book | Positive |
|---|---|---|---|---|
| 5 bps | -305.59 | -61.12 | -0.306 | no |
| 15 bps | -554.21 | -110.84 | -0.554 | no |
| 30 bps | -927.14 | -185.43 | -0.927 | no |

Small-account sizing view: the same signals sized as if the account were $60 (fractional shares allowed, same risk tiers, same 25 percent cap; fractional stop orders and the broker's minimum order are NOT VERIFIED):

| Slippage each side | Net P and L on $60 | Percent of $60 |
|---|---|---|
| 5 bps | -0.1857 | -0.310 |
| 15 bps | -0.3355 | -0.559 |
| 30 bps | -0.5602 | -0.934 |

Sizing view detail: size bound by position cap 5. Positions under $1 of notional (likely below a broker minimum): 0 of 5.

Results split by regime tag at entry:

| Regime | Trades | Wins | Net P and L |
|---|---|---|---|
| RANGE | 5 | 1 | -305.58 |
- Day trades (opened and closed the same ET day): 1. Most in any rolling 5 trading days: 1 (limit 3). Most in one calendar month: 1 (limit 3). Entries refused by the PDT guard: 0. Rule text NOT confirmed, holidays not modeled.

Every closed trade (trace):

| Trade | Symbol | Opened by decision (jsonl line) | Closed by decision (jsonl line) | Exit | Gross | Net | R |
|---|---|---|---|---|---|---|---|
| Z0003 | XLF | D001710 (1710) | D010219 (10219) | stop | -617.7 | -642.42 | -2.452 |
| Z0004 | XLV | D000589 (589) | D010760 (10760) | stop | -282.64 | -307.37 | -1.042 |
| Z0001 | UNH | D000039 (39) | D017506 (17506) | target | 1203.92 | 1178.34 | 2.473 |
| Z0006 | DIA | D017510 (17510) | D021492 (21492) | stop | -150.96 | -175.46 | -1.075 |
| Z0002 | IWM | D001707 (1707) | D026076 (26076) | stop | -333.9 | -358.67 | -1.036 |

## Buy-and-hold baseline (SPY, same IEX bars, from the scan marks in decisions.jsonl)
- SPY mark 734.84 at 2026-12-01T14:30:12Z (line 21) to 724.87 at 2026-12-08T20:59:43Z (line 39164): -1.357 percent.
- main ledger net P and L as percent of the book: -0.677 percent (versus baseline -1.357).
- zac ledger net P and L as percent of the book: -0.306 percent (versus baseline -1.357).

## Plan checks (the numbers, not a verdict)
- Counted decisions: 14 (the plan asks for 50).
- Zac-ledger closed trades: 5. About 20 means the plumbing works, 50 or more is needed before any edge claim.
- Zac-ledger net P and L at 30 bps each side: -927.14 (NOT positive). The plan passes only if this is positive.
- This scorecard is evidence for the trading-director and Zac. It never says go live.

## Skip reasons (SKIP lines)
- bar already evaluated, nothing new: 22990
- max open positions reached: 9056
- already holding or signal pending: 6188
- no setup on the latest closed bar: 467
- FAIL: 260

Checks for QA: totals above equal the sums of the table rows; decision ids resolve to decisions.jsonl lines; if results look too good, check the haircut and the stop-first assumption before believing them.
