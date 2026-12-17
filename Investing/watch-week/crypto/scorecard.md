# Crypto paper watcher scorecard

Paper only. Simulated ledger on live public quotes. Not financial advice. No promise of returns.
No edge after costs is an acceptable result. A paper pass does not mean a real pass.
Robinhood items verified: 0 of 13 (stop support, resting limit, fee route, minimum size, pair list and the rest are NOT VERIFIED). This is a proxy result, not a Robinhood result.

## Coverage

Scans 990 from 2026-12-01T14:30:01Z to 2026-12-17T04:07:17Z. Watched about 66 percent of the period. OFFLINE gaps: 7. PARTIAL: under the coverage floor of 80 percent.

## Ledger zac_60  (Zac can act, starting equity 60)

Entries 5, closed 5, average R -1.80, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 5 | -2.60 | 1 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 5 | -1.54 | 2 | no |  |
| 10 | 5 | -1.59 | 1 | no |  |
| 15 | 5 | -1.65 | 1 | no |  |
| 30 | 5 | -1.81 | 1 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 5 | -2.04 | 1 | no | STRESS, not measured |
| 100 | 5 | -2.60 | 1 | no | STRESS, not measured |

## Ledger zac  (Zac can act, starting equity 100000)

Entries 5, closed 5, average R -1.80, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 5 | -4329.94 | 1 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 5 | -2558.51 | 2 | no |  |
| 10 | 5 | -2651.74 | 1 | no |  |
| 15 | 5 | -2744.98 | 1 | no |  |
| 30 | 5 | -3024.67 | 1 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 5 | -3397.61 | 1 | no | STRESS, not measured |
| 100 | 5 | -4329.93 | 1 | no | STRESS, not measured |

## Ledger main  (NOT TRADEABLE BY ZAC: plumbing check, never shown above the Zac rows)

Entries 9, closed 9, average R -0.69, trades over 1.5R lost: 0.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 9 | -5563.68 | 1 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 9 | -2042.56 | 1 | no |  |
| 10 | 9 | -2227.88 | 1 | no |  |
| 15 | 9 | -2413.20 | 1 | no |  |
| 30 | 9 | -2969.17 | 1 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 9 | -3710.45 | 1 | no | STRESS, not measured |
| 100 | 9 | -5563.67 | 1 | no | STRESS, not measured |

## Buy and hold BTC over the same days (the first comparison)

Buy at the first good ask plus 30 bps, sell at the last good bid minus 30 bps: -25.72 percent (2026-12-01T14:30:01Z to 2026-12-17T04:07:17Z).

## Counting

Counted decisions (score 70 or higher, once per setup run): 41. Plumbing check needs 20, an edge claim needs 50 counted trades.
Decision lines by action: DROPPED 8, EXIT 19, FILL 19, NO_SETUP 670, OFFLINE 7, REVISION 496, SCAN 990, SIGNAL 15, SIGNAL_QUEUED 27, SKIP 99, STALE_MARK 9, UNKNOWN 3
Top skip and unknown reasons: weekend or low-liquidity hours (35); already holding or waiting on this pair (18); watch day (Mon) (10); GAP (8); score 38.0 under 70, no trade (4); score 68.0 under 70, no trade (3); score 33.0 under 70, no trade (3); score 68.2 under 70, no trade (3)
Cost to risk at F95 on evaluated setups: median 0.81 R (a value over 1 R means the documented fee alone exceeds the planned risk).

## Open now

zac_60: 0 open, 0 waiting, cash 58.19
zac: 0 open, 0 waiting, cash 96975.33
main: 0 open, 0 waiting, cash 97586.80
