# Watch week scorecard (paper only)

Generated 2026-12-24 14:20 UTC. Config hash counted: b559c847b5717f4a. Source files: decisions.jsonl (118600 lines, 118600 with this hash), paper-trades.csv (40 rows, 40 with this hash). 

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
- COUNTED decisions (score 70 or higher, once per setup): 42. TRADE 33, WATCH 9. These are the decisions that count toward the 50.
- Evaluation lines (TRADE, SKIP, WATCH), all logged, NOT the counted number: 118120. TRADE 41, WATCH 83, SKIP 117996.
- Fresh evaluations (a new closed bar was actually scored): 1949. TRADE 41, WATCH 83, SKIP 1825.
- Fresh evaluations by regime tag: RANGE 1949.

## MAIN ledger (fills at the next hourly bar open)
- Paper trades opened: 10. Closed: 10 (of those closed by the end rule at the last mark: 0). Still open, not in P and L: 0.
- Win rate (net above zero, at the run's own 5 bps haircut): 2 of 10 = 20.0 percent.
- Average R (net P and L over risk at entry): -0.256 over 10 trades.
- Gross P and L (before slippage and fees): 174.91
- Net P and L (after slippage and fees): -65.83 (-0.066 percent of the simulated book)
- Max drawdown on realized net P and L: 1936.01 (1.929 percent of peak equity). Open positions and unrealized swings are not in this figure.

Haircut view (slippage each side recomputed from raw prices; 15 and 30 are stress levels, not measured; share counts were sized at the run's own haircut):

| Slippage each side | Net P and L | Per trade | Percent of book | Positive |
|---|---|---|---|---|
| 5 bps | -65.84 | -6.58 | -0.066 | no |
| 15 bps | -547.31 | -54.73 | -0.547 | no |
| 30 bps | -1269.53 | -126.95 | -1.270 | no |

Small-account sizing view: the same signals sized as if the account were $60 (fractional shares allowed, same risk tiers, same 25 percent cap; fractional stop orders and the broker's minimum order are NOT VERIFIED):

| Slippage each side | Net P and L on $60 | Percent of $60 |
|---|---|---|
| 5 bps | -0.0451 | -0.075 |
| 15 bps | -0.3358 | -0.560 |
| 30 bps | -0.7719 | -1.286 |

Sizing view detail: size bound by position cap 7, risk 3. Positions under $1 of notional (likely below a broker minimum): 0 of 10.

Results split by regime tag at entry:

| Regime | Trades | Wins | Net P and L |
|---|---|---|---|
| RANGE | 10 | 2 | -65.83 |
- Day trades (opened and closed the same ET day): 3. Most in any rolling 5 trading days: 2 (limit 3). Most in one calendar month: 3 (limit 3). Entries refused by the PDT guard: 31. Rule text NOT confirmed, holidays not modeled.

Every closed trade (trace):

| Trade | Symbol | Opened by decision (jsonl line) | Closed by decision (jsonl line) | Exit | Gross | Net | R |
|---|---|---|---|---|---|---|---|
| T0002 | XLV | D000589 (589) | D002908 (2908) | stop | -284.77 | -309.6 | -1.042 |
| T0004 | AMZN | D002920 (2920) | D010218 (10218) | stop | -485.59 | -505.14 | -1.019 |
| T0001 | UNH | D000039 (39) | D017505 (17505) | target | 1203.92 | 1178.34 | 2.473 |
| T0005 | GOOGL | D006846 (6846) | D018069 (18069) | stop | -484.6 | -506.96 | -1.022 |
| T0007 | DIA | D017510 (17510) | D021491 (21491) | stop | -150.96 | -175.46 | -1.075 |
| T0003 | IWM | D001707 (1707) | D030138 (30138) | stop | -333.99 | -358.59 | -1.035 |
| T0010 | AAPL | D039195 (39195) | D044432 (44432) | stop | -277.44 | -302.01 | -1.042 |
| T0009 | UNH | D034759 (34759) | D046694 (46694) | stop | -489.55 | -513.89 | -1.024 |
| T0006 | XOM | D010236 (10236) | D046957 (46957) | time_stop | -54.31 | -79.1 | -0.248 |
| T0008 | META | D018083 (18083) | D053583 (53583) | target | 1532.2 | 1506.58 | 2.478 |

## ZAC-CAN-ACT ledger (fills only at the next trading session open; go-live is judged here)
- Paper trades opened: 10. Closed: 10 (of those closed by the end rule at the last mark: 0). Still open, not in P and L: 0.
- Win rate (net above zero, at the run's own 5 bps haircut): 2 of 10 = 20.0 percent.
- Average R (net P and L over risk at entry): -0.402 over 10 trades.
- Gross P and L (before slippage and fees): 272.70
- Net P and L (after slippage and fees): 24.88 (0.025 percent of the simulated book)
- Max drawdown on realized net P and L: 1671.41 (1.668 percent of peak equity). Open positions and unrealized swings are not in this figure.

Haircut view (slippage each side recomputed from raw prices; 15 and 30 are stress levels, not measured; share counts were sized at the run's own haircut):

| Slippage each side | Net P and L | Per trade | Percent of book | Positive |
|---|---|---|---|---|
| 5 bps | 24.87 | 2.49 | 0.025 | yes |
| 15 bps | -470.79 | -47.08 | -0.471 | no |
| 30 bps | -1214.29 | -121.43 | -1.214 | no |

Small-account sizing view: the same signals sized as if the account were $60 (fractional shares allowed, same risk tiers, same 25 percent cap; fractional stop orders and the broker's minimum order are NOT VERIFIED):

| Slippage each side | Net P and L on $60 | Percent of $60 |
|---|---|---|
| 5 bps | 0.0185 | 0.031 |
| 15 bps | -0.2810 | -0.468 |
| 30 bps | -0.7302 | -1.217 |

Sizing view detail: size bound by position cap 9, risk 1. Positions under $1 of notional (likely below a broker minimum): 0 of 10.

Results split by regime tag at entry:

| Regime | Trades | Wins | Net P and L |
|---|---|---|---|
| RANGE | 10 | 2 | 24.88 |
- Day trades (opened and closed the same ET day): 3. Most in any rolling 5 trading days: 3 (limit 3). Most in one calendar month: 3 (limit 3). Entries refused by the PDT guard: 10. Rule text NOT confirmed, holidays not modeled.

Every closed trade (trace):

| Trade | Symbol | Opened by decision (jsonl line) | Closed by decision (jsonl line) | Exit | Gross | Net | R |
|---|---|---|---|---|---|---|---|
| Z0003 | XLF | D001710 (1710) | D010219 (10219) | stop | -617.7 | -642.42 | -2.452 |
| Z0004 | XLV | D000589 (589) | D010760 (10760) | stop | -282.64 | -307.37 | -1.042 |
| Z0001 | UNH | D000039 (39) | D017506 (17506) | target | 1203.92 | 1178.34 | 2.473 |
| Z0006 | DIA | D017510 (17510) | D021492 (21492) | stop | -150.96 | -175.46 | -1.075 |
| Z0002 | IWM | D001707 (1707) | D026076 (26076) | stop | -333.9 | -358.67 | -1.036 |
| Z0009 | XLV | D038070 (38070) | D041951 (41951) | stop | -210.61 | -235.5 | -1.056 |
| Z0008 | UNH | D034759 (34759) | D046695 (46695) | stop | -482.32 | -506.36 | -1.024 |
| Z0005 | XOM | D010236 (10236) | D046959 (46959) | time_stop | -54.31 | -79.1 | -0.248 |
| Z0010 | AAPL | D046462 (46462) | D048000 (48000) | stop | -291.9 | -316.32 | -1.04 |
| Z0007 | META | D018083 (18083) | D060764 (60764) | target | 1493.12 | 1467.74 | 2.478 |

## Buy-and-hold baseline (SPY, same IEX bars, from the scan marks in decisions.jsonl)
- SPY mark 734.84 at 2026-12-01T14:30:12Z (line 21) to 734.48 at 2026-12-24T14:20:02Z (line 118600): -0.049 percent.
- main ledger net P and L as percent of the book: -0.066 percent (versus baseline -0.049).
- zac ledger net P and L as percent of the book: 0.025 percent (versus baseline -0.049).

## Plan checks (the numbers, not a verdict)
- Counted decisions: 42 (the plan asks for 50).
- Zac-ledger closed trades: 10. About 20 means the plumbing works, 50 or more is needed before any edge claim.
- Zac-ledger net P and L at 30 bps each side: -1214.29 (NOT positive). The plan passes only if this is positive.
- This scorecard is evidence for the trading-director and Zac. It never says go live.

## Skip reasons (SKIP lines)
- bar already evaluated, nothing new: 94500
- max open positions reached: 12800
- already holding or signal pending: 8091
- no setup on the latest closed bar: 1825
- FAIL: 780

Checks for QA: totals above equal the sums of the table rows; decision ids resolve to decisions.jsonl lines; if results look too good, check the haircut and the stop-first assumption before believing them.
