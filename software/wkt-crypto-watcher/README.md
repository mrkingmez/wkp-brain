# WKT Crypto Paper Watcher (minimum build, Phase A)

Department: FAWN FOREST INVESTMENTS (boss: trading-director). Built 2026-11-30 by software-director from `DESIGN.md` and the devils-advocate ruling of 2026-11-26.
Paper only. Not financial advice. No promise of returns.

## What it is
A program that watches BTC-USD, ETH-USD and SOL-USD around the clock and records what a strict rule set WOULD have done. It writes pretend trades into its own files. It uses real public prices (Coinbase Exchange public candles and ticker, Kraken public ticker as a cross-check). It needs no key and no account.

## What it is NOT
- It places nothing anywhere. There is no order, account or trading call in the code, and a startup scan refuses to run if one appears.
- Every network call goes through one file (`wkt_crypto\http_gate.py`): GET only, host and path allowlist, 5 calls a second at most to Coinbase and 1 a second to Kraken.
- It is not connected to Robinhood, Alpaca or any broker.
- It is not a prediction of profit. A result of "no edge after costs" is a good, useful answer.

## The three ledgers
| Ledger | What it answers |
|---|---|
| `zac` | "Could Zac have done this by hand?" Tickets fill only at lunch (12 to 1 PM ET) and in the evening (6 to 9 PM ET). No resting stops: a touched stop or target is acted on at the next window, at that window's bid. 30 bps haircut each side. This is the judging ledger. |
| `zac_60` | Same rules with a 60 dollar book (position cap 15 dollars). Reported in dollars. |
| `main` | Fills any time of day. A plumbing check, labeled "not tradeable by Zac" on the scorecard. |

## How to run it (every step)
1. Open PowerShell.
2. Offline demo with fictional prices (no network, takes about 3 minutes):
   `powershell -File "D:\WKP\software\wkt-crypto-watcher\run_watcher.ps1" --demo`
   Results land in `D:\WKP\software\wkt-crypto-watcher\demo-out\` (scorecard.md, decisions.jsonl, paper-trades.csv).
3. Live read-only check (3 prices, 3 candle sets, no ledger written):
   `powershell -File "D:\WKP\software\wkt-crypto-watcher\run_watcher.ps1" --smoke`
   Writes `D:\WKP\Investing\watch-week\crypto\test\smoke-preflight.json`.
4. Counted run (only after trading-director creates `GO-COUNTED.flag` in `D:\WKP\Investing\watch-week\crypto\`):
   `powershell -File "D:\WKP\software\wkt-crypto-watcher\run_watcher.ps1" --counted --loop`
   One scan every 15 minutes. Candles are fetched once per new settled hour.
5. Rebuild the scorecard any time: `... run_watcher.ps1 --scorecard --counted`
6. Tests: `cd D:\WKP\software\wkt-crypto-watcher` then `python -I -m unittest discover -s tests -v`

## Where results go
`D:\WKP\Investing\watch-week\crypto\`: `decisions.jsonl` (every decision, skip and unknown, with config hash, code SHA-256 and commit on every line), `paper-trades.csv` (entries and exits with the cost ladder), `state.json`, `scorecard.md`.

## Rules in force (all in `config.yaml`, hashed)
Risk 0.5, 1 or 2 percent by score (70, 80, 90). Max position 25 percent (15 percent for SOL). Stop 2 x ATR(14) on 1-hour bars, target 2.5R, daily kill switch at minus 5 percent (ET midnight), weekly cap minus 6 percent (Monday 00:00 ET), at most 4 open or waiting, 3 day time stop, Monday needs score 90, weekends and 00:00 to 06:00 ET need score 90 plus an extra 20 bps. A bar is used only 60 minutes after it closes. UNKNOWN counts as FAIL: stale, crossed or frozen quote, source disagreement over 50 bps, missing hourly bar, clock skew over 5 seconds, source down.

## Costs and limits (honest)
- Costs to run: $0. No key, no paid service.
- Coinbase and Kraken terms of use are NOT read (Coinbase returned 403 earlier). The call rate is low (about 10 calls an hour) but terms are an open item.
- The cost haircut is an ASSUMPTION. The documented Robinhood fee tiers are far above the 30 bps pass line. 30 bps each side is the PASS LINE (trading-director ruling from DESIGN.md section 1 item 4). The scorecard prints the 95 bps fee scenario (F95) first, labeled STRESS, and `cost_r_f95` is logged on every setup.
- Robinhood items verified: 0 of 13 (stop support, resting limits, minimum order, pair list and the rest). Results are a proxy, not a Robinhood result.
- The PC must be on. Sleep or a reboot creates a logged OFFLINE gap, not a hidden one.
- Not built (cut from the design): regime detector, Kraken bar cross-check, product status flag, correlation module, stablecoin heuristic, Phase B Robinhood quotes, resting-limit variant B, risk step-up. See `CHANGES-2026-11-30.md`.

## Files
`DESIGN.md` (the design), `CHANGES-2026-11-30.md` (choices made without waiting on Zac and what was cut), `SYNC.md` (what was copied from the stock watcher), `CONFIG-CHANGES.md` (config hash history), `CODE-SHA256.txt` (code fingerprints).
