# Paper trade review, 2026-12-08 (trading-director)

Sources: copies of both paper-trades.csv files and decisions logs taken about 10:35 to 11:00 ET on 12-08; Alpaca IEX 1-minute, hourly and daily bars (split question does not arise this week); Coinbase public hourly candles. Paper only. The sample is tiny: nothing here proves a rule is good or bad.

## 1. XLF Z0003, -2.452R: an overnight gap through the stop. Not a sizing bug, not a fill bug.
| Step | Value |
|---|---|
| Signal | D001710, 2026-12-01, trend_pullback, score 71 |
| Zac-ledger fill | 2026-12-02 10:00 ET bar open 57.54 (57.56877 after 5 bps), 1.362 ATR above the signal price |
| Stop | 56.966525 (2 x signal ATR 0.30112, below the fill) |
| Size | 435 shares, bound by the 25 percent cap (risk rule alone allowed 831) |
| Planned risk | 435 x (57.56877 - 56.966525) = 261.98 |
| Close 12-02 | 57.21 |
| Open 12-03 | 56.12 (daily open and 9:30 ET minute open; no IEX trade for XLF between 9:00 and 9:30) |
| Exit | rule min(stop, bar open) = 56.12, 56.09194 after 5 bps |
| Net | 435 x (56.09194 - 57.56877) = -642.42, and -642.42 / 261.98 = -2.452R |

Split of the 642.42: 249.46 is the fall from the raw entry to the stop, 368.23 is the gap below the stop, 24.73 is the two 5 bps haircuts. The cap made the trade smaller than the risk tier asked for. Loss as a share of the book: 0.64 percent.

Lesson: the stop is 2 x ONE-HOUR ATR (1.05 percent here) on a trade held up to 5 sessions. An overnight move larger than that is ordinary. R is not a ceiling on loss.

Side finding: the 9:00 ET hourly bar can hold pre-open prints and the exit check uses its open and low, while entries were moved to the 10:00 bar for that reason. Checked all exits that fell on a 9:00 bar (AMZN, XLF, XLV, UNH): none was triggered by a pre-open print. The inconsistency is real but cost nothing so far. Not changed (frozen).

## 2. Stocks: every closed trade (7 signals, 11 ledger rows)
"Best before exit" = highest favorable move, in R, from the raw entry, regular-hours minute bars.
| Trade (ledger) | Symbol, setup, score | Result R | Stop width | Best before exit | Sessions | How it ended | After the exit, to 12-07 close |
|---|---|---|---|---|---|---|---|
| T0001, Z0001 (main, zac) | UNH breakout 79 | +2.47 | 1.91% | +2.66 | 4 | target | still above entry |
| T0002 (main) | XLV pullback 81 | -1.04 | 1.19% | +0.09 | 1 | stop same day (a day trade) | recovered to +0.79R |
| Z0004 (zac) | XLV pullback 81 | -1.04 | 1.19% | +0.32 | 2 | stop | recovered to +0.51R |
| T0004 (main) | AMZN breakout 79 | -1.02 | 2.50% | +0.07 | 2 | stop at the open (open was above the stop) | kept falling |
| Z0003 (zac) | XLF pullback 71 | -2.45 | 1.05% | +0.03 | 2 | gap through stop | kept falling |
| T0005 (main) | GOOGL pullback 70 | -1.02 | 2.19% | +0.13 | 3 | stop | stayed below |
| T0007, Z0006 | DIA pullback 81 | -1.08 | 0.66% | +0.11 | 1 | stop same day | fell further |
| T0003 (main) | IWM pullback 78 | -1.04 | 1.40% | +0.79 | 5 | stop | stayed below |
| Z0002 (zac) | IWM pullback 78 | -1.04 | 1.39% | +0.29 | 4 | stop | stayed below |
Still open when read: META (both ledgers), XOM (both).

What the table shows (observations on a one-week sample):
- One winner (UNH, counted once per ledger). Six other signals lost. All losers except IWM on the main ledger never got more than +0.32R in favor: the entries failed almost at once.
- Every trade was tagged RANGE by the watcher's daily regime tag, and the watcher does not act on the tag. SPY went from 734.84 to 720.85 (-1.9 percent) over the scorecard period.
- 5 of the 7 signals were hourly "pullback in an uptrend" while the daily picture was not an uptrend. This is the thing the regime router is meant to stop. Whether it helps is for the replay, not this table.
- Score did not separate winners from losers (DIA 81 lost, UNH 79 won). Too few to judge.
- XLV was stopped and then recovered both times: possible stop inside noise.
- Stock scorecard of 12-07: main ledger -677.41 net (-0.68 percent of book), Zac ledger -305.58 (-0.31 percent), against SPY buy and hold -1.90 percent. Losing less than SPY while mostly in cash is not an edge.

## 3. Crypto: every closed trade (5 signals, 9 ledger rows)
| Trade (ledger) | Pair | Result R | Stop width | Stop first crossed (UTC) | Exit (UTC) | Why |
|---|---|---|---|---|---|---|
| T000001 (main) | BTC | -1.08 | 1.76% | 12-01 22:00 | 12-03 14:30 | bar backstop, filled at the stop level after the outage (this ledger assumes a resting stop existed) |
| T000002 (main) | ETH | -1.07 | 2.11% | 12-01 22:00 | 12-03 14:30 | same |
| T000003 (main) | SOL | -1.08 | 1.92% | 12-01 22:00 | 12-03 14:30 | same |
| T000004, T000006 (zac, zac_60) | BTC | -6.46 | 1.77% | 12-01 22:00 | 12-03 17:00 | PC watcher offline, then first acting window |
| T000005, T000007 (zac, zac_60) | SOL | -3.67 | 1.93% | 12-02 03:00 | 12-03 17:00 | same |
| T000008 (main) | ETH | -1.09 | 2.30% | 12-08 14:00 | 12-08 14:55 | stop |
| T000009 (main) | BTC | -1.12 | 2.37% | 12-08, before the 16:10 exit | 12-08 16:10 | stop (closed after the review was first written) |
No winners. Best move in favor before the stop: 0.00 to 0.36R.

The two big losses:
- The watcher logged itself OFFLINE from 2026-12-01 17:00:33Z to 2026-12-03 14:30:02Z (about 45 hours). Two later gaps: 12-04 02:32Z to 14:30Z (the PC booted at 4:00 AM ET on 12-04) and 12-05 17:50Z to 12-06 14:30Z.
- The Zac ledger has no resting stop by design (Zac sells by hand at lunch or evening).
- Counterfactual, computed from candles, NOT a ledger result: selling BTC at the 12-01 6 PM ET window would have been about -1.1R instead of -6.46R. SOL at the 12-02 noon ET window about -0.85R instead of -3.67R.
- The scheduled tasks start once a day (9:20 and 9:30 AM) with no repeat, so a stopped or rebooted watcher stays down until the next morning. Sleep on AC power is set to never. The reason for the first and third gaps is NOT KNOWN (open as TRADING-2026-12-04-01).
- Market: Coinbase BTC daily closes 12-01 59,627, 12-05 43,023 (low 40,811 that day). Every crypto entry was long into or after that fall.

Also on 12-08: no stock paper trade closed; one stock position opened (UNH, main ledger). Two stock scans failed on a network error at 1:17 and 1:41 PM ET, after the history pulls (ended 11:27) and replay runs (12:32 to 12:35); none of our files changed between 1:00 and 2:00 PM and no failure in the log is a 429 rate limit. Same kind and size as earlier days (URLError: 40 lines on 12-02 and 12-07, 120 on 12-04). In line with prior days; root cause not established.

## 4. What the review does NOT show
No edge, and no proof of no edge. 7 stock signals and 5 crypto signals in one bad week.
