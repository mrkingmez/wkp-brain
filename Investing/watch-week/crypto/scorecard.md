# Crypto paper watcher scorecard

Paper only. Simulated ledger on live public quotes. Not financial advice. No promise of returns.
No edge after costs is an acceptable result. A paper pass does not mean a real pass.
Robinhood items verified: 0 of 13 (stop support, resting limit, fee route, minimum size, pair list and the rest are NOT VERIFIED). This is a proxy result, not a Robinhood result.

## Coverage

Scans 1460 from 2026-12-01T14:30:01Z to 2026-12-23T01:12:00Z. Watched about 71 percent of the period. OFFLINE gaps: 8. PARTIAL: under the coverage floor of 80 percent.

## Ledger zac_60  (Zac can act, starting equity 60)

Entries 7, closed 7, average R -1.54, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 7 | -3.52 | 1 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 7 | -1.95 | 2 | no |  |
| 10 | 7 | -2.04 | 1 | no |  |
| 15 | 7 | -2.12 | 1 | no |  |
| 30 | 7 | -2.36 | 1 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 7 | -2.69 | 1 | no | STRESS, not measured |
| 100 | 7 | -3.52 | 1 | no | STRESS, not measured |

## Ledger zac  (Zac can act, starting equity 100000)

Entries 7, closed 7, average R -1.54, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 7 | -5862.83 | 1 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 7 | -3255.19 | 2 | no |  |
| 10 | 7 | -3392.43 | 1 | no |  |
| 15 | 7 | -3529.68 | 1 | no |  |
| 30 | 7 | -3941.41 | 1 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 7 | -4490.38 | 1 | no | STRESS, not measured |
| 100 | 7 | -5862.82 | 1 | no | STRESS, not measured |

## Ledger main  (NOT TRADEABLE BY ZAC: plumbing check, never shown above the Zac rows)

Entries 16, closed 16, average R -0.65, trades over 1.5R lost: 0.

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

Buy at the first good ask plus 30 bps, sell at the last good bid minus 30 bps: -22.11 percent (2026-12-01T14:30:01Z to 2026-12-23T01:12:00Z).

## Counting

Counted decisions (score 70 or higher, once per setup run): 60. Plumbing check needs 20, an edge claim needs 50 counted trades.
Decision lines by action: DROPPED 23, EXIT 30, FILL 30, NO_SETUP 965, OFFLINE 8, REVISION 496, SCAN 1460, SIGNAL 26, SIGNAL_QUEUED 53, SKIP 136, STALE_MARK 18, UNKNOWN 87
Top skip and unknown reasons: UNKNOWN (85); weekend or low-liquidity hours (48); already holding or waiting on this pair (25); GAP (19); watch day (Mon) (10); score 65.0 under 70, no trade (5); score 60.0 under 70, no trade (5); score 38.0 under 70, no trade (4)
Cost to risk at F95 on evaluated setups: median 0.84 R (a value over 1 R means the documented fee alone exceeds the planned risk).

## Open now

zac_60: 0 open, 0 waiting, cash 57.64
zac: 0 open, 0 waiting, cash 96058.59
main: 0 open, 0 waiting, cash 95807.74
