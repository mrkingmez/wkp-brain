# Crypto paper watcher scorecard

Paper only. Simulated ledger on live public quotes. Not financial advice. No promise of returns.
No edge after costs is an acceptable result. A paper pass does not mean a real pass.
Robinhood items verified: 0 of 13 (stop support, resting limit, fee route, minimum size, pair list and the rest are NOT VERIFIED). This is a proxy result, not a Robinhood result.

**DEMO: fictional data, not a result.**

## Coverage

Scans 1344 from 2026-03-02T17:00:00Z to 2026-03-16T16:45:00Z. Watched about 100 percent of the period. OFFLINE gaps: 0.

## Ledger zac_60  (Zac can act, starting equity 60)

Entries 6, closed 5, average R -1.28, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 5 | -2.34 | 0 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 5 | -1.17 | 0 | no |  |
| 10 | 5 | -1.23 | 0 | no |  |
| 15 | 5 | -1.30 | 0 | no |  |
| 30 | 5 | -1.48 | 0 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 5 | -1.73 | 0 | no | STRESS, not measured |
| 100 | 5 | -2.34 | 0 | no | STRESS, not measured |

## Ledger zac  (Zac can act, starting equity 100000)

Entries 6, closed 5, average R -1.28, trades over 1.5R lost: 2.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 5 | -3906.06 | 0 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 5 | -1953.32 | 0 | no |  |
| 10 | 5 | -2056.09 | 0 | no |  |
| 15 | 5 | -2158.87 | 0 | no |  |
| 30 | 5 | -2467.20 | 0 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 5 | -2878.30 | 0 | no | STRESS, not measured |
| 100 | 5 | -3906.05 | 0 | no | STRESS, not measured |

## Ledger main  (NOT TRADEABLE BY ZAC: plumbing check, never shown above the Zac rows)

Entries 6, closed 5, average R -1.11, trades over 1.5R lost: 0.

| Cost level (bps each side) | Closed | Net USD | Wins | Survives | Label |
|---|---|---|---|---|---|
| F95 | 5 | -3917.85 | 0 | no | STRESS: 95 bps fee plus 5 bps haircut each side. Documented exchange-routed tier, not the pass line |
| 5 | 5 | -1954.21 | 0 | no |  |
| 10 | 5 | -2057.55 | 0 | no |  |
| 15 | 5 | -2160.90 | 0 | no |  |
| 30 | 5 | -2470.95 | 0 | no | PASS LINE: the Zac-can-act ledger must be positive here (DESIGN.md section 1 item 4) |
| 50 | 5 | -2884.35 | 0 | no | STRESS, not measured |
| 100 | 5 | -3917.84 | 0 | no | STRESS, not measured |

## Buy and hold BTC over the same days (the first comparison)

Buy at the first good ask plus 30 bps, sell at the last good bid minus 30 bps: -5.37 percent (2026-03-02T17:00:00Z to 2026-03-16T16:45:00Z).

## Counting

Counted decisions (score 70 or higher, once per setup run): 41. Plumbing check needs 20, an edge claim needs 50 counted trades.
Decision lines by action: BREAKER_CLOSED 1, BREAKER_OPEN 1, DROPPED 5, EXIT 15, FILL 18, NO_SETUP 883, SCAN 1344, SIGNAL 23, SIGNAL_QUEUED 23, SKIP 136, STALE_MARK 60, UNKNOWN 48
Top skip and unknown reasons: UNKNOWN (48); already holding or waiting on this pair (46); weekend or low-liquidity hours (33); score 65.0 under 70, no trade (5); score 69.8 under 70, no trade (5); GAP (5); score 64.0 under 70, no trade (5); score 60.0 under 70, no trade (5)
Cost to risk at F95 on evaluated setups: median 1.12 R (a value over 1 R means the documented fee alone exceeds the planned risk).

## Open now

zac_60: 1 open, 0 waiting, cash 43.89
zac: 1 open, 0 waiting, cash 73149.60
main: 1 open, 0 waiting, cash 73379.32
