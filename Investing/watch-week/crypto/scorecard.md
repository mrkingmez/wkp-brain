# Crypto paper watcher scorecard

Paper only. Simulated ledger on live public quotes. Not financial advice. No promise of returns.
No edge after costs is an acceptable result. A paper pass does not mean a real pass.
Robinhood items verified: 0 of 13 (stop support, resting limit, fee route, minimum size, pair list and the rest are NOT VERIFIED). This is a proxy result, not a Robinhood result.

## Coverage

Scans 389 from 2026-12-01T14:30:01Z to 2026-12-08T21:11:19Z. Watched about 56 percent of the period. OFFLINE gaps: 3. PARTIAL: under the coverage floor of 80 percent.

## Ledger zac_60  (Zac can act, starting equity 60)

Entries 2, closed 2, average R -5.06, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 2 | -2.67 | 0 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 2 | -2.24 | 0 | no |  |
| 10 | 2 | -2.26 | 0 | no |  |
| 15 | 2 | -2.28 | 0 | no |  |
| 30 | 2 | -2.35 | 0 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 2 | -2.44 | 0 | no | STRESS, not measured |
| 100 | 2 | -2.67 | 0 | no | STRESS, not measured |

## Ledger zac  (Zac can act, starting equity 100000)

Entries 2, closed 2, average R -5.06, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 2 | -4452.06 | 0 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 2 | -3729.60 | 0 | no |  |
| 10 | 2 | -3767.63 | 0 | no |  |
| 15 | 2 | -3805.65 | 0 | no |  |
| 30 | 2 | -3919.72 | 0 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 2 | -4071.81 | 0 | no | STRESS, not measured |
| 100 | 2 | -4452.05 | 0 | no | STRESS, not measured |

## Ledger main  (NOT TRADEABLE BY ZAC: plumbing check, never shown above the Zac rows)

Entries 6, closed 5, average R -1.09, trades over 1.5R lost: 0.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 5 | -4360.38 | 0 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 5 | -2299.12 | 0 | no |  |
| 10 | 5 | -2407.60 | 0 | no |  |
| 15 | 5 | -2516.09 | 0 | no |  |
| 30 | 5 | -2841.55 | 0 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 5 | -3275.50 | 0 | no | STRESS, not measured |
| 100 | 5 | -4360.37 | 0 | no | STRESS, not measured |

## Buy and hold BTC over the same days (the first comparison)

Buy at the first good ask plus 30 bps, sell at the last good bid minus 30 bps: -21.89 percent (2026-12-01T14:30:01Z to 2026-12-08T21:11:19Z).

## Counting

Counted decisions (score 70 or higher, once per setup run): 18. Plumbing check needs 20, an edge claim needs 50 counted trades.
Decision lines by action: DROPPED 6, EXIT 9, FILL 10, NO_SETUP 262, OFFLINE 3, REVISION 331, SCAN 389, SIGNAL 8, SIGNAL_QUEUED 18, SKIP 39
Top skip and unknown reasons: weekend or low-liquidity hours (11); watch day (Mon) (10); GAP (6); already holding or waiting on this pair (6); score 33.0 under 70, no trade (3); score 38.0 under 70, no trade (2); score 68.0 under 70, no trade (1); score 67.2 under 70, no trade (1)
Cost to risk at F95 on evaluated setups: median 0.66 R (a value over 1 R means the documented fee alone exceeds the planned risk).

## Open now

zac_60: 0 open, 1 waiting, cash 57.65
zac: 0 open, 1 waiting, cash 96080.28
main: 1 open, 0 waiting, cash 73112.93
