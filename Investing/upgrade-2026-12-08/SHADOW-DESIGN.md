# Regime-switching shadow run: design v1 (2026-12-08, trading-director)

Status: DRAFT for devils-advocate. Written BEFORE any replay result of any kind was looked at.
Paper only. No orders, no broker, no live path. The two frozen watchers are not touched.

## Source of the idea
Zac sent 9 screenshots of an Instagram post (seb.ai, labeled "AI content", "comment REGIME" lead magnet): regime detector (trend up, trend down, chop, squeeze), 0.80 confidence gate, strategy router, volatility position sizer, risk engine with kill switch, on BTC perpetuals on Hyperliquid. We copy the shape. We copy none of its numbers. Its own numbers do not add up:
- $10,000 to $122,911.34 is called +122.91 percent. It would be +1,129 percent.
- A $3,731 position is called about 0.37 BTC at $102,846. 0.37 BTC is about $38,053. $3,731 is about 0.036 BTC.
- Recent trades 147 and 146 show different profit figures on slide 1 and slide 7.
- A recent trade of size 3.73 from 102,846.3 to 104,091.5 would be about +$4,644, not +$1,245.20.

## What stays locked (from wkt-locked-rules.md, not changed by this design)
Score under 70 is no trade. Risk tiers 0.5 / 1 / 2 percent. Max position 25 percent. Stop 2 x ATR(14) on 1-hour bars. Target 2.5R. Time stop 5 sessions (stocks), 3 days (crypto). Daily kill switch -5 percent. Monday only at 90 or higher. Max 4 open positions. Long only. No leverage, no shorts, no perpetual futures.

## Judgment on each design choice in the post
| Post | Our choice | Why |
|---|---|---|
| 4 regimes | Keep, plus a fifth answer UNCLEAR | Volatility does cluster, so "what kind of market is this" is a fair question. Any detector is late: it reads closed bars. |
| "Confidence 0.80" | Keep the gate, rename to AGREEMENT | It is the share of 5 fixed conditions that are true (0.80 = 4 of 5). It is NOT a probability of winning. Nothing here is calibrated. |
| Trend up: momentum | Keep: trend_pullback and breakout setups | Same setups the frozen watcher scores. |
| Trend down: reversal, size x1.25 | REJECT. No new longs in TREND_DOWN | Buying bounces in a falling market is the highest-risk long there is; sizing it up has no support we can show. We do not short. Cash is the position. |
| Chop: mean reversion | Keep: mean_reversion setup only, size x0.5 | |
| Squeeze: breakout, size x1.5 | Keep breakout only, size x0.75 | False breakouts are common; no size above the locked tiers without our own evidence. |
| 3 to 15 minute timeframes | REJECT | Day-trade limit, costs, and Zac cannot act during work. |
| TP 1.0 to 4.0R by regime | Not in v1 | Locked rule is 2.5R. |
| Size from volatility | Keep, reduce only | Multiplier min(1, median daily ATR% / current daily ATR%), floor 0.5. |
| 20 percent max drawdown, 3 losing sessions, kill switch | Keep as extra brakes | They can only stop trading. |
| Hyperliquid perps, auto mode | REJECT | Leverage, real money, not allowed here without Zac's ruling. |

## Detector (daily bars, completed days only, gauge SPY for stocks, BTC-USD for crypto)
Inputs: close, SMA20, SMA50, SMA200, ADX(14), Bollinger bandwidth(20,2) percentile over 120 days, ATR(14) percent and its 60-day median, breadth (share of the watch list above its own SMA50; crypto: not used, replaced as noted).

Each regime has 5 true/false conditions. Agreement = true count / 5.
- TREND_UP: close > SMA50; SMA50 > SMA200; SMA50 higher than 10 days ago; ADX >= 20; breadth >= 0.60 (crypto: close > SMA20).
- TREND_DOWN: close < SMA50; SMA50 < SMA200; SMA50 lower than 10 days ago; ADX >= 20; breadth <= 0.40 (crypto: close < SMA20).
- CHOP: ADX < 20; absolute change in SMA50 over 10 days under 1 percent (crypto 3 percent); close within 4 percent of SMA50 (crypto 10); breadth between 0.35 and 0.65 (crypto: close within 5 percent of SMA20); bandwidth percentile above 20.
- SQUEEZE: bandwidth percentile <= 20; ATR percent below its 60-day median; ADX < 25; mean high-low range of the last 5 days below that of the last 20; close within 3 percent of SMA20 (crypto 6).

Active regime = the highest agreement, if it is at least 0.80 and no other regime ties it. Otherwise UNCLEAR. SQUEEZE with bandwidth percentile above 20 cannot be active.
Missing data = UNCLEAR (UNKNOWN counts as FAIL).

## Router and size
| Active | Allowed setups | Size multiplier on the locked risk tier |
|---|---|---|
| TREND_UP | trend_pullback, breakout | 1.0 |
| CHOP | mean_reversion | 0.5 |
| SQUEEZE | breakout | 0.75 |
| TREND_DOWN | none | 0 |
| UNCLEAR | none | 0 |
Final risk percent = locked tier x regime multiplier x volatility multiplier. Never above the locked tier. The 25 percent position cap applies after, as today. When the cap binds the position, the multipliers are also applied to the capped size, so they always have an effect.

## Risk engine
Locked: -5 percent day. Existing: -6 percent week. Added: drawdown 20 percent from the book's peak equity halts new trades until a person deletes the halt marker; 3 losing days in a row (realized) pauses new trades for 2 trading days; a file named STOP in the shadow folder halts new trades. Open paper positions keep their own stops. The router never closes an open position.

## Replay variants (fixed in advance, 3 per market, no others)
- A BASELINE: the frozen rules.
- B ROUTER: A plus the detector, gate and router (no size changes).
- C FULL: B plus the size multipliers and the added brakes. C is the shadow run.
Costs: stocks 5 and 30 bps per side. Crypto 15 and 30 bps per side plus the 95 bps fee stress.
Benchmarks: cash (zero), buy-and-hold SPY / BTC.
Reported separately for design months and held-out months (Investing\replay\HOLDOUT.md).

## What would count as "no edge"
C (or any variant) has net average R at or below zero in the held-out months at the pass haircut (30 bps), on the Zac-can-act ledger. Beating A by losing less is NOT an edge.

## One change at a time
This is a package of changes, which the working standard allows only with a reason: it is a separate shadow experiment next to an untouched baseline, and variants A, B, C split the package into steps. After the shadow starts, its config is hashed and changes go one at a time.

## Ideas held back (found in the trade review, NOT in v1, one at a time later, each needs its own test)
1. Cancel a Zac-ledger entry that opens more than 1 ATR from the signal price (XLF filled 1.36 ATR higher).
2. Wider stop measured on daily ATR (needs Zac: it changes a locked rule).
3. Do not hold a 1-hour-ATR stop trade overnight, or size for the gap.

## Where it runs
Code: D:\WKP\software\wkt-regime-shadow\ (own config, hash, state, lock). Output: D:\WKP\Investing\shadow-regime\ (gitignored raw logs, tracked scorecard). Never reads or writes watch-week.
Schedule: ONE new Windows task, WKT-Regime-Shadow, weekdays and weekends once a day after the US close (6:30 PM ET), runs to completion and exits. It replays the day's closed 1-hour bars, so it needs no all-day process, cannot compete with the watchers during market hours, and a PC that was off catches up on the next run. Consequence, stated plainly: it is a paper ledger computed after the fact from closed bars, with no live quotes. Idempotent: the same bars never create a second trade.
Counting: only bars after the shadow's start time count. Earlier bars are warm-up.

## v2 amendments (devils-advocate GO WITH CHANGES, 2026-12-08). These WIN over anything above. All accepted.
Ruling file: devils-advocate-ruling-shadow.md
1. Show agreement as "4 of 5 checks", never as a decimal. Report how often each regime and UNCLEAR is active.
2. Ledgers: each market keeps a MAIN ledger and a ZAC-CAN-ACT ledger. Stocks Zac ledger copies the live zac_ledger rules (fill at next session 10:00 ET bar open, no gap cancel, max_pending_sessions 2). Crypto Zac ledger has NO resting stop: acting windows 12-13 and 18-21 ET only, as the live crypto Zac ledger. A catch-up run after an outage must NOT give itself a better exit than a person in those windows; state that the shadow assumes the PC outage does not exist for Zac's windows and therefore CANNOT reproduce the outage loss.
3. Report net dollars (percent of book) and max drawdown per variant, not only average R.
4. 20 percent drawdown halt in a replay: fires once, is logged with the date, that variant stays halted for the rest of that market's replay.
5. Volatility multiplier median window: 60 daily bars, past only.
6. Before the first held-out run, hash this file and the shadow code and append hashes plus the number of design-month runs to Investing\replay\HOLDOUT.md. The verdict is on variant C ONLY, Zac-can-act ledger.
7. PRIMARY test = 2026-01 to 2026-11. The interleaved 2022 to 2025 held-out months are secondary.
8. Crypto no-edge test is judged at the 95 bps fee route (95 fee + 5 haircut each side). 30 bps is also shown but is not the verdict. Stocks verdict at 30 bps.
9. Replay matches the live feed: stocks drop hourly bars whose START hour ET is outside 9 to 15, as the live watcher does. A gap through the stop fills at the bar open. Stop first when one bar holds stop and target.
10. Also report an ETF-only cut (SPY QQQ IWM DIA XLK XLF XLE XLV): the 20 names were chosen in 2026 (survivorship). Crypto is BTC, ETH, SOL only.
11. Print on the scorecard: "The held-out set can kill this idea. It very likely cannot confirm it."
12. The regime that routes entries on day D comes from daily bars completed BEFORE day D.
13. Crypto days are UTC days. A run uses only daily candles closed before it starts, and only closed hourly candles.
14. Calibration, never scored: variant A over 2026-12-01 to 2026-12-07 must be compared to the frozen watcher's real closed trades; differences explained before any C number is trusted.
15. Firewall: shadow labels, shadow trades and replay trades never feed the step-up rule, never count toward its 20 trades or the 50 decisions, never tick the go-live checklist. Line 1 of the shadow scorecard: "Paper shadow, computed after the close from fetched bars. Not evidence for real money. Not part of the go-live checklist."
16. The stop question goes to Zac now (DECISIONS.md), not parked.
17. Tell Zac in one line: this changes which setups are allowed; it does not change exits, and exits are where most trades died.
Scorecard header also says: this design does NOT repair the XLF overnight gap loss or the 45-hour outage BTC loss.

## v3 (2026-12-08 11:00 ET). Zac: "The picture were more for concepts not for real numbers. Only take what will benefit our trading department."
Recorded while Investing\replay\out was empty and HOLDOUT.md had no run entry: no replay result existed. v3 wins over v2 and v1.
- Drawdown halt: 10 percent (twice our locked daily kill switch), replacing 20.
- Losing-streak pause: DROPPED.
- Every other value stays as written above and is OUR choice, not validated. The "4 of 5 checks" gate and the detector thresholds are first guesses. Any change to them is a later one-at-a-time test on design months only.

### Concept by concept
| Concept in the pictures | Take or drop | One-line reason |
|---|---|---|
| Name the market's regime first | Take | The frozen watcher already tags it and ignores the tag; every losing week-one trade was tagged RANGE. |
| Only act when the regime read is clear | Take (4 of 5 checks) | "Not sure" should mean no trade. |
| Different setups for different markets | Take | A pullback-in-uptrend setup has no business in a market that is not trending up. |
| Size from volatility | Take, smaller only | Cuts risk in wild markets; never adds. |
| Risk engine with a kill switch | Take, our numbers | Locked -5 percent day, existing -6 percent week, 10 percent drawdown halt, STOP file. |
| Bigger size in downtrends and breakouts | Drop | Adds risk where we have no evidence. |
| Reversal trading in downtrends | Drop | No new longs in a falling market. |
| Shorts, perpetual futures, Hyperliquid, auto mode | Drop | Leverage and real orders; its terms also bar US users. |
| Minute-chart timeframes | Drop | Day-trade limit, costs, Zac is at work. |
| Different profit targets per regime | Drop for now | Locked rule is 2.5R. |
| Pause after 3 losing sessions | Drop | Our day and week brakes already cover it. |
| Performance panels and numbers | Drop | Illustration only. |
