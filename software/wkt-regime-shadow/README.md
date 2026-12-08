# wkt-regime-shadow

Paper only. $0. No orders, no broker, no live path. It reads price bars and writes files.
Design: `D:\WKP\Investing\upgrade-2026-12-08\SHADOW-DESIGN.md` (v3 wins over v2, v2 over v1). Holdout: `D:\WKP\Investing\replay\HOLDOUT.md`.

Nothing here is evidence for real money. It never feeds the step-up rule, never counts toward the 20 trades or 50 decisions, never ticks the go-live checklist.

## What it does
- **Replay** (`replay.py`): variants A (frozen rules), B (A plus regime detector and router), C (B plus size multipliers and extra brakes), stocks and crypto, MAIN and ZAC-CAN-ACT ledgers, over cached 2022 to 2026 bars.
- **Shadow** (`run.py --run`): variant C going forward, once a day, output in `D:\WKP\Investing\shadow-regime\`.

## Commands
Python: `C:\Users\kingz\AppData\Local\Programs\Python\Python312\python.exe` (needs PyYAML, which the frozen watchers already use).
Run from this folder, always with `-I -B`.

| Command | What |
|---|---|
| `python -I -B tests\test_shadow.py` | offline tests, about 4 minutes |
| `python -I -B run.py --demo` | offline, fictional data, writes `demo-out\` |
| `python -I -B replay.py design` | design months only (never reads 2026) |
| `python -I -B replay.py register` | writes the design and code hashes into HOLDOUT.md |
| `python -I -B replay.py heldout` | held-out, once. Refuses without registration. A rerun needs `--disclosed-rerun "what changed"` |
| `powershell -File run_shadow.ps1 --pull-calibration` then `python -I -B replay.py calibrate` | variant A against the real paper trades, never scored |
| `powershell -File run_shadow.ps1 --start` | writes `START.flag` once |
| `powershell -File run_shadow.ps1 --run` | one shadow run (what the task does) |
| `powershell -File register_task.ps1` | registers the Windows task WKT-Regime-Shadow, daily 6:30 PM |

## Stopping it
- **Stop new paper trades:** create an empty file named `STOP` in `D:\WKP\Investing\shadow-regime\`. Delete it to resume. Open paper positions keep their stops.
- **Drawdown halt:** a file `HALT-DRAWDOWN-<market>-<ledger>.txt` appears. Deleting it allows new paper trades from that run on.
- **Switch the task off:** Task Scheduler, WKT-Regime-Shadow, Disable.
- **Changing any config value or code after START** makes every run refuse. That is on purpose: history is not rewritten. A new period needs a new START by a person.

## Files and hashes
- `config.yaml` holds every NEW threshold. The locked base rules live in `vendor\stock\config.yaml` and `vendor\crypto\config.yaml`, byte copies of the frozen watchers. The config hash on every line covers all three.
- `vendor\` holds unmodified copies of the frozen modules. Source and copy sha256 are in `vendor\SOURCES-SHA256.txt`.
- Keys: the shadow reads `APCA_API_KEY_ID` and `APCA_API_SECRET_KEY` from the environment (`run_shadow.ps1` copies them from the User scope). Never written or printed.
- Network: `rs\feed.py` only. GET, two hosts (`data.alpaca.markets` bars, `api.exchange.coinbase.com` candles), no redirects.

## Readings of ambiguous rules (written before any design run, conservative where possible)
1. **Missing input = UNCLEAR** for the whole day, not just a failed check.
2. **Gate:** the leading regime needs 4 of 5 checks and no tie. A SQUEEZE that leads or ties while its bandwidth percentile is above 20 gives UNCLEAR (no fallback to second place).
3. **Bandwidth percentile** = share of the last 120 values (today included) at or below the latest. **Medians** include the latest completed day. **Range** is high minus low in price. "Within X percent" is inclusive, "under X percent" is strict.
4. **Detector window:** the last 400 calendar days of daily bars, so replay and shadow compute the same values.
5. **Router:** applied to the scorer's single best candidate. If that setup is not allowed, there is no trade, even if a weaker allowed setup existed.
6. **A waiting signal is routed again on the fill day** and cancelled if no longer allowed. Size multiplier = the smaller of signal day and fill day.
7. **Volatility multiplier:** the smaller of the gauge's and the traded symbol's (the design does not say which). Unknown input gives the floor 0.5.
8. **Size:** min(locked-tier size, position cap) times the multipliers, then the cash limit (crypto: and the open-risk cap). Never above the frozen size.
9. **Brakes are per paper book.** In stocks the frozen engine makes signals from the MAIN book and the Zac book mirrors them, so a halted or full MAIN book also starves the Zac book. Same as live.
10. **Drawdown halt** is measured from the book's peak marked equity at the base cost. 10 percent (design v3). Fires once; in a replay it stays on.
11. **Losing-streak pause:** dropped in design v3 (config 999 days). The code path remains and is tested.
12. **Sets are separate runs with separate books** (design; 2026; interleaved). New entries only inside the set. A halt in one set does not carry into another. A trade belongs to the month of its fill (stocks ET, crypto UTC). The design run reads nothing from 2026. Positions still open at a run's last bar are closed at the last close and counted (`end_of_replay`).
13. **Cost levels** re-price the same trades (the frozen scorecard's method). Sizes, stops, targets and brakes come from the base cost run (stocks 5 bps; crypto main 15, zac 30 plus 20 extra on weekends and 00:00 to 06:00 ET).
14. **Max drawdown** uses end-of-day marks.
15. **ETF-only** is a filter of the same trades, not a separate run.
16. **Buy and hold** is chained monthly returns of the months in the set, price only, no dividends.
17. **Shadow counting:** a signal counts only if its bar started at or after the start time. The paper book starts empty then.

18. **Crypto days:** the regime, the sets and the added C brakes use UTC days. The frozen -5 percent day and -6 percent week limits keep the live watcher's ET days, and in crypto they do not latch (a recovery unblocks), as live. Stocks latch.
19. **Cost re-pricing** uses the level's cost only; the extra 20 bps on weekend and night crypto entries is in the sizes and stops but not in the re-priced figures (the live scorecard does the same).
20. **Month of entry:** a trade filled in a design month can exit inside a held-out month (HOLDOUT.md allows it).
21. **STOP** is read when the shadow runs. Any file whose name starts with STOP counts. It blocks from the file's time, never earlier than the previous run. A STOP made and deleted between two runs is not seen.
22. **A bad fetch** (impossible values; a stock symbol missing a whole day others have; a crypto hole or lag over 6 hours) stores nothing for that market; the run says so and uses the cache. Smaller holes inside a day are accepted and kept. The 6 hours (`shadow.max_crypto_gap_hours`) is a data guard, not a strategy rule; the 2021-11 onward replay candles hold no hole at all. One stock symbol that stops returning bars blocks all stock updates until a person looks. Deleting `state.json` or editing `START.flag` by hand changes history: do not.

23. **Exits before fills (stocks):** exits from completed bars are booked and the kill, week and drawdown checks run before the frozen scan fills a waiting signal, because live has already seen those bars by then. Added after software-tester pass 2 (a brake could be missed); it is a bug fix, not a threshold change.

## Stock replay: how close to the frozen watcher
It runs the copied `Watcher` class unmodified. At each hourly bar it sees closed bars plus the new bar as open-only (no lookahead), then scans a second time so a fresh signal fills at that open, as the live one-minute loop does. 30 days of hourly bars per scan, regular-hours filter as live.

Differences: one pass per hour instead of per minute (intrahour order of stops across symbols is not modeled); no scan after the 15:00 bar until the next morning (as live); data is split-adjusted IEX history fetched later (live asks for raw prices, minute by minute); the first bar of a day is scanned at 9:31; early-close days and holidays are only what the bars show; the frozen daily regime tag is not computed (it only feeds the step-up, which is off).

## Calibration result (2026-12-01 to 12-07, variant A, never scored)
Table: `D:\WKP\Investing\replay\out\calibration.md`.
- **Stocks:** 15 live entries, 15 replay entries, 11 matched on symbol, ledger and hour, all 11 with the same entry price and exit. The other 4 on each side have one cause: the live watcher scans at 9:31 and already sees the first half hour of the 9:00 bar, so a stop or target there frees a slot that same morning. The replay sees that bar only as an open until 10:00 (anything else would be lookahead), so a different symbol takes the slot (live XOM and DIA, replay XLE and a later DIA). Affects all variants alike.
- **Crypto:** all 5 entries match (price within 0.05 percent). The 3 main exits match in price (within 0.2 percent); the live ones were booked late, after the 45-hour outage. The 2 Zac exits differ because of that outage, which the replay cannot reproduce.

## Crypto replay: a re-implementation, every simplification
The live engine needs live quotes, so the rules are rebuilt from hourly Coinbase candles:
1. The "quote" is the hourly bar's open. Zero spread: the spread filters and the stop-to-spread filter always pass.
2. No Kraken cross-check, no quote age, clock skew, circuit breaker or outage. A missing bar means no quote.
3. A bar is judged once it ended 60 minutes ago; the main ledger fills at the open of the second hour after the signal bar started. Live fills a few minutes later on a 15 minute loop.
4. Checks are hourly, not every 15 minutes.
5. Main ledger: stop and target from the bar range, stop first, gap through the stop fills at the open. The fill hour's own range counts.
6. Zac ledger: no resting stop. A touch is remembered and the exit is the open of the next bar inside 12:00 to 13:00 or 18:00 to 21:00 ET, whatever the price is then.
7. The $60 Zac ledger is not replayed.
8. Bar revisions and the weekend wide-spread skip are not modeled.
9. Signal window of 130 hours with no missing hour in the last 60, as live.
10. Universe is BTC, ETH, SOL only.

## Known limits
- The shadow is computed after the close from fetched bars. It assumes the PC outage does not exist for Zac's windows, so it CANNOT reproduce the outage loss.
- This design does NOT repair the XLF overnight gap loss or the 45-hour outage BTC loss. It changes which setups are allowed, not exits.
- The 20 stock names were chosen in 2026 (survivorship). See the ETF-only cut.
- The held-out set can kill this idea. It very likely cannot confirm it.
- Detector thresholds are first guesses, not validated.

## Open limits found by software-tester pass 3 (2026-12-08), not fixed
- A hole that every stock symbol shares in one fetch is accepted and kept for good, and changes paper trades without a warning. If a scorecard looks thin, compare the cached days with the market calendar.
- A crypto hole over 6 hours that the exchange never fills stops crypto updates until a person looks. A halted or delisted stock does the same for stocks.
- The held-out data gate does not catch missing symbols or short daily files. The 2026-12-08 files were checked by hand (all symbols, 0 bad bars). One shared stock hole: no hourly bars on 2025-03-10 (a design month).
- A stop in the last bar of a day is booked the next morning, so that loss counts toward the next day's brake in the replay.
