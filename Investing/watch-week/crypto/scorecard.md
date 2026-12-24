# Crypto paper watcher scorecard

Paper only. Simulated ledger on live public quotes. Not financial advice. No promise of returns.
No edge after costs is an acceptable result. A paper pass does not mean a real pass.
Robinhood items verified: 0 of 13 (stop support, resting limit, fee route, minimum size, pair list and the rest are NOT VERIFIED). This is a proxy result, not a Robinhood result.

## Coverage

Scans 1623 from 2026-12-01T14:30:01Z to 2026-12-24T18:05:17Z. Watched about 73 percent of the period. OFFLINE gaps: 8. PARTIAL: under the coverage floor of 80 percent.

## Ledger zac_60  (Zac can act, starting equity 60)

Entries 10, closed 8, average R -1.05, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 8 | -3.01 | 2 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 8 | -1.18 | 3 | no |  |
| 10 | 8 | -1.28 | 2 | no |  |
| 15 | 8 | -1.38 | 2 | no |  |
| 30 | 8 | -1.67 | 2 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 8 | -2.05 | 2 | no | STRESS, not measured |
| 100 | 8 | -3.01 | 2 | no | STRESS, not measured |

## Ledger zac  (Zac can act, starting equity 100000)

Entries 10, closed 8, average R -1.05, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 8 | -5020.63 | 2 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 8 | -1974.65 | 3 | no |  |
| 10 | 8 | -2134.97 | 2 | no |  |
| 15 | 8 | -2295.28 | 2 | no |  |
| 30 | 8 | -2776.22 | 2 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 8 | -3417.48 | 2 | no | STRESS, not measured |
| 100 | 8 | -5020.62 | 2 | no | STRESS, not measured |

## Ledger main  (NOT TRADEABLE BY ZAC: plumbing check, never shown above the Zac rows)

Entries 19, closed 16, average R -0.65, trades over 1.5R lost: 0.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 16 | -9504.13 | 2 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 16 | -3567.34 | 2 | no |  |
| 10 | 16 | -3879.80 | 2 | no |  |
| 15 | 16 | -4192.26 | 2 | no |  |
| 30 | 16 | -5129.65 | 2 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 16 | -6379.50 | 2 | no | STRESS, not measured |
| 100 | 16 | -9504.11 | 2 | no | STRESS, not measured |

## Buy and hold BTC over the same days (the first comparison)

Buy at the first good ask plus 30 bps, sell at the last good bid minus 30 bps: -18.79 percent (2026-12-01T14:30:01Z to 2026-12-24T18:05:17Z).

## Counting

Counted decisions (score 70 or higher, once per setup run): 85. Plumbing check needs 20, an edge claim needs 50 counted trades.
Decision lines by action: DROPPED 27, EXIT 32, FILL 39, NO_SETUP 1044, OFFLINE 8, REVISION 496, SCAN 1623, SIGNAL 56, SIGNAL_QUEUED 66, SKIP 227, STALE_MARK 18, UNKNOWN 87
Top skip and unknown reasons: already holding or waiting on this pair (102); UNKNOWN (85); weekend or low-liquidity hours (57); GAP (23); watch day (Mon) (10); score 68.0 under 70, no trade (5); score 65.0 under 70, no trade (5); score 60.0 under 70, no trade (5)
Cost to risk at F95 on evaluated setups: median 0.87 R (a value over 1 R means the documented fee alone exceeds the planned risk).

## Open now

zac_60: 2 open, 0 waiting, cash 35.29
zac: 2 open, 0 waiting, cash 58818.73
main: 3 open, 0 waiting, cash 40494.23
