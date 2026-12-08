# Trading Agents: Progress and Crypto Readiness (2026-12-04)

Paper only. Nothing here is advice or a promise. Numbers are copied from the scorecards and logs as they stand today. No order, key or account was touched.

## Read this first
Crypto is not a design any more. A crypto paper watcher (BTC, ETH, SOL) has been counting since 2026-12-01, so the TASKS.md line "design only" is out of date. Right now it was watched only about 29 percent of the time, which is under its own 80 percent floor.

## 1. The agents
| Agent | What it did | Lessons logged (short quotes) | Still gets wrong |
|---|---|---|---|
| trading-director | Watch week plan, ordered both watchers, scanner and dashboard, ran gates | "order the ruling BEFORE the build, not in parallel" (11-27); "schtasks via Bash gets mangled" (11-30) | Repeated the build-before-gate pattern: crypto counting flag was made before the stock scorecard passed a claims check, which the crypto ruling asked for. Pass line is 30 bps while Robinhood's standard fee is 0.95 percent. Nothing logged since 11-30; its own log file has one line. |
| trading-researcher | Bot claims check, crypto sources, insider terms, Rule One read, strategies ledger | "say NOT IN THE DOCUMENTS instead of filling it from memory" (11-26) | Coinbase and Kraken terms of use still unread. Robinhood pair list and limits not verified. |
| software-director | Built stock watcher (112 tests), crypto watcher (70), insider scanner (190), dashboard (25) | "run the read-only smoke BEFORE finalising a feed-dependent build" (11-26) | Crypto watcher went live with the loop dying silently (see 2). |
| software-engineer | No trading lessons found in its file | not found | not found |
| software-tester | Four passes on stock, one on crypto | "feed it 1e12 and 1e20 as well as NaN and strings" (11-30) | Found F1 and F2 on crypto, both fixed. |
| data-sourcing | Crypto and SEC source reads | "Test a no-key GET before trusting docs" (11-26) | Coinbase, Alpaca terms came back 403 or not found. |
| devils-advocate | Rulings on stock, crypto, insider plans (all GO WITH CHANGES) | "pass line is at or above the highest documented broker cost" (11-26) | Its crypto pass-line change was relabeled, not applied. |
| qa-director | Passes on stock watcher (4) and dashboard; crypto pass | "check whether 'frozen' covers the code as well as the config" (11-26) | No claims pass on the stock scorecard found. |

## 2. Watch week status (counted run 2026-12-04 scorecard, last day 2026-12-24)
**Stocks (Alpaca paper, IEX feed):** counting started 2026-12-01. Counted decisions 11 of 50. Zac-can-act ledger: 4 closed, net -444.60 at the 30 bps pass line (not positive). Main ledger: 5 closed, 1 win, net -318.82. SPY baseline over the same days: -0.829 percent. Go-live checklist: 0 of 7 done. Stock data had 120 failure lines on 12-04. No claims-check pass on this scorecard was found.

**Crypto (public Coinbase prices, 3 ledgers):** 91 scans, 3 counted decisions (20 needed for plumbing, 50 for any edge claim). The $60 ledger: 2 trades, both losses, net -2.35 at the 30 bps pass line. BTC buy and hold over the same days: -21.13 percent. Two outages: 12-01 17:00Z to 12-03 14:30Z and 12-04 02:32Z to 14:30Z. The two Zac-ledger stops filled at the first window after the long outage (-6.46R and -3.67R), so treat that result as outage damage, not a strategy verdict.

**Broken:** the crypto loop stops with no error line and only the 09:30 task restart brings it back. Cause not found in the files. The task has no 12-02 scans at all.

## 3. Crypto readiness
**Verdict: running on paper, not ready for any claim. Next week is about fixing coverage, not starting.**

Built and tested: watcher code, 70 tests OK, tester and QA PASS WITH NOTES, devils-advocate GO WITH CHANGES, kill switch and 25 percent cap in code. Free data, $0. Not built: regime tag, Kraken cross-check, correlation limits, Robinhood price feed. Robinhood facts verified: 0 of 13. The run prices off Coinbase, so it is a proxy for Robinhood.

| Step | Who | Time | Cost |
|---|---|---|---|
| 1. Find why the loop dies; add restart-on-failure to the task (keeps counts, no code change) | software-director | 1 session | $0 |
| 2. Read Coinbase and Kraken terms by another route | trading-researcher | 1 hour | $0 |
| 3. Claims check on the stock scorecard | qa-director | 1 session | $0 |
| 4. Devils-advocate ruling on the 30 bps versus 95 bps pass line | devils-advocate | 30 min | $0 |
| 5. Preview a small BTC buy in the Robinhood app (stops, limits, minimum, fee), no order | Zac | 5 min, 3 days | $0 |

Starts next week with zero spend: steps 1 to 4. Cannot start without Zac: step 5, any Robinhood read key (he creates it himself), any real-money test, any paid data. Locked: paper first, agents never place orders, going live is Zac's call.

**Open crypto IDs, Zac only:** -26-08, -11, -13, -14, -15, -22, -23, -25, -26 (-14 and -26 are the app checks). **Open but a default is already in the code:** -06, -07, -09, -10, -12, -17, -18, -19, -24. Also -16 (terms, step 2) and -20 (memecoin test). -21 is closed. The file marks -22 open while a 11-30 note says "Q17 closed"; the numbering does not match, so confirm.

## 4. Still wrong, fix next
1. Crypto coverage 29 percent, cause unknown (step 1).
2. Stock scorecard has no claims-check pass (step 3).
3. Pass line 30 bps against Robinhood's 0.95 percent standard fee (step 4).
4. Coinbase and Kraken terms unread while the run uses them (step 2).
5. Zac's Robinhood app check, 0 of 13 verified (step 5).
