# Replay results, 2026-12-08 (trading-director summary of Investing\replay\out\)

Full tables: Investing\replay\out\design-report.md, heldout-report.md, calibration.md. Registration and disclosures: Investing\replay\HOLDOUT.md. Code and conservative readings: software\wkt-regime-shadow\README.md.
Paper replay from fetched bars. Not evidence for real money. Not part of the go-live checklist.

## Verdict (variant C, Zac-can-act ledger, stocks at 30 bps, crypto at the 95 bps fee route)
EDGE NOT SHOWN, stocks and crypto.

A = current frozen rules. B = A plus regime routing. C = B plus smaller sizes and the 10 percent drawdown halt.
Cells: average R per trade / net percent of book / trades. Zac-can-act ledger.

### Stocks
| Set | Cost | A current | B routing | C full | SPY buy and hold |
|---|---|---|---|---|---|
| Design (2022-2025 months) | 5 bps | -0.05 / -7.3 / 388 | +0.08 / +5.6 / 221 | +0.08 / +7.8 / 221 | +7.9 |
| Design | 30 bps | -0.48 / -51.2 / 388 | -0.42 / -21.5 / 221 | -0.42 / -17.7 / 221 | +7.9 |
| Held out 2026 Jan-Nov (primary) | 5 bps | +0.13 / +9.0 / 163 | -0.24 / -5.9 / 79 | -0.31 / -5.6 / 48 | +7.4 |
| Held out 2026 | 30 bps | -0.27 / -10.8 / 163 | -0.65 / -15.2 / 79 | -0.72 / -10.8 / 48 | +7.4 |
| Held out interleaved | 5 bps | +0.06 / +2.4 / 186 | -0.24 / -9.1 / 106 | -0.24 / -9.1 / 106 | +33.1 |
| Held out interleaved | 30 bps | -0.36 / -20.0 / 186 | -0.71 / -21.6 / 106 | -0.71 / -20.0 / 106 | +33.1 |

### Crypto
| Set | Cost | A current | B routing | C full | BTC buy and hold |
|---|---|---|---|---|---|
| Design | 30 bps | -0.21 / -36.2 / 490 | -0.22 / -16.1 / 200 | -0.16 / -2.4 / 54 | +117.7 |
| Design | 95 bps fee | -0.88 / -144.6 / 490 | -0.89 / -71.3 / 200 | -0.88 / -16.6 / 54 | +117.7 |
| Held out 2026 | 30 bps | -0.79 / -30.5 / 121 | -0.71 / -6.4 / 25 | -0.71 / -6.1 / 25 | -32.0 |
| Held out 2026 | 95 bps fee | -1.61 / -59.7 / 121 | -1.55 / -13.3 / 25 | -1.55 / -12.5 / 25 | -32.0 |
| Held out interleaved | 30 bps | -0.20 / -18.5 / 236 | +0.12 / +8.8 / 109 | +0.12 / +8.8 / 109 | -13.0 |
| Held out interleaved | 95 bps fee | -0.85 / -73.5 / 236 | -0.57 / -24.2 / 109 | -0.57 / -20.8 / 109 | -13.0 |
Net percent beyond -100 is re-priced base sizing (no re-sizing, no halts), not a possible account result. 2026 crypto B and C have 25 trades: too few to say.

## Reading
- Routing helped a little on the design months and did the opposite on held-out stock months. That is what a rule with no real edge looks like.
- C trades less partly because the 10 percent halt latches for the rest of a set (stocks C Zac: 2026-06-23 and 2025-11-14). B has no halt and is also worse than A on held-out stocks, so the halt is not the explanation.
- The current rules' only positive stock cells are at the 5 bps cost assumption on the Zac ledger. At 30 bps every stock cell is negative. The main ledger is negative at both in 2026.
- One positive crypto cell (interleaved B and C, 30 bps) turns negative at the fee route and was not there on design months. One cell among many.
- Gapped stops average about -1.3R to -2.8R depending on market and cost level: the XLF kind of loss is a normal part of these rules.
- The -5 percent day and -6 percent week brakes fired 0 times in the lines software-director checked: proven on made-up cases only.

## Limits
- IEX bars, split adjusted, dividends not adjusted. 20 names chosen in 2026 (survivorship). ETF-only cut is in the full report and is not better.
- Crypto replay is a re-implementation from hourly candles; the live engine uses quotes.
- Calibration 12-01 to 12-07: stocks 11 of 15 live entries matched, all 11 exits identical; the 4 misses come from the live watcher seeing part of the 9:00 bar at 9:31. Crypto 5 of 5 entries, 3 same exit; 2 differ because of the real outage.
- 3 design-month runs; one bug fix after the first design results (share counts only). Held out run once.
- No second party recomputed the replay numbers.

## Held-out months are now spent
For this rule family (regime routing) and, by the gap study, for gap or stop-width ideas looked at descriptively. A new idea needs data after 2026-11 (forward paper) to be tested clean.

## Known open defects (software-tester pass 3, not fixed)
A data hole shared by all stock symbols is cached silently and would change shadow trades; the held-out gate misses absent symbols; a permanent crypto hole or halted stock stalls updates; a stop in a day's last bar counts toward the next day's brake.
