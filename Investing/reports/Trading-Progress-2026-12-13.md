# Trading Progress, Sunday 2026-12-13

Paper only. No real order has ever been placed. Nothing here is investment advice or a promise of results.

## Bottom line

**Not ready for real money.** Every bot is still on paper and none of them has shown a profit once costs are counted. Nothing went wrong this week that the rules did not already allow. The watch week keeps running to 12-24.

## 1. Stocks watch week (ends 12-24)

Numbers are from the scorecard written Fri 12-11 after the close. The market is closed today, so nothing has changed since.

| Item | Result |
|---|---|
| Counted decisions | 17 of 50 |
| Closed paper trades | 10 on each of the two books, none open |
| Wins and losses (Zac book) | 2 wins, 8 losses (20 percent) |
| Average R per trade (Zac book) | -0.40 |
| Net result, Zac book, 5 bps cost | +$24.88 on a $100,000 paper book (+0.025 percent) |
| Net result, Zac book, 30 bps cost | -$1,214 (-1.21 percent) |
| Net result, main book, 5 bps cost | -$65.83 (-0.07 percent), average R -0.26 |
| S&P 500 fund (SPY), same days | -3.94 percent |
| If it were a $60 account (30 bps) | -$0.73 (-1.2 percent) |

- The two wins were UNH and META, each about +2.5R. The other 8 closed at the stop or on the time limit.
- The 30 bps line is the pass line. It is negative, so checklist item 3 fails.
- Pace: about 1.9 counted decisions a day so far. With 9 trading days left (12-14 to 12-24), my projection is roughly 34 by 12-24, short of 50. That is a projection, not a count.

## 2. Crypto paper watcher

Scorecard read 12-13 at 11:04 AM.

| Item | Result |
|---|---|
| Coverage | 61 percent of the period (needs 80), 6 offline gaps |
| Counted decisions | 35 (20 needed for the plumbing check, 50 for any edge claim) |
| Zac-can-act $60 book | 5 trades closed, 1 win, average R -1.80, cash $58.19 |
| Result at the 30 bps pass line | -$1.81 on $60 (-3.0 percent) |
| Result at the 0.95 percent fee route | -$2.60 |
| Bitcoin buy and hold, 12-01 to 12-13 | -21.36 percent |
| Open now | nothing |

- Two of the five trades lost more than 1.5R. The big one was closed late after the 45 hour outage of 12-01 to 12-03.
- Prices come from Coinbase, not Robinhood. 0 of 13 Robinhood facts are confirmed.

## 3. Regime shadow (task WKT-Regime-Shadow, 6:30 PM daily)

| Item | Result |
|---|---|
| Did it run | Yes. Two start-up runs on 12-08, then 6:30 PM on 12-08, 12-09, 12-10, 12-11 and 12-12, all marked ok. Tonight's run is due 6:30 PM |
| Regime called | Downtrend every day, stocks and crypto |
| Trades | 0, so nothing to compare on results |
| Frozen watch week, same days | 10 closed trades per book, so the shadow sat out while the frozen rules traded |
| Known data hole defect | NOT fixed. Still listed as open in its own README (a hole every stock shares in one fetch is kept for good). Held-out data was checked by hand once |

The shadow has no result yet. It cannot say it is better or worse.

## 4. Trend coin ledger (task WKT-Trend-Ledger, every 15 minutes)

| Item | Result |
|---|---|
| Running | Yes. Last check today 11:22 AM, last task result 0 |
| Errors | 2 failed runs (12-10 7:52 PM and 12-11 6:07 PM, network timeout). Both recovered |
| Coins flagged | 108 |
| Entered (paper, $10 each) | 4: ENA, AERO and FET closed at the stop, PONS still open |
| Closed trades | 3 trades, 0 winners, total -$2.27 |
| PONS (open) | Bought at 0.1357, best price seen 0.1576 (about +16 percent), stop 0.1261. Not sold, so no result yet |
| Meme runs | 15 flagged coins were marked RAN. 14 of them are not on the Robinhood list, so they could not have been traded there. The one tradable runner is PONS, entered and still open |
| Surges not on Robinhood | 99, of which 64 failed |

Answer to "did it catch a meme run": it caught one so far (PONS), unsold, and the other 14 runs were on coins Robinhood does not list.

## 5. Replay, pattern historian, intel

- Replay (12-08): edge NOT shown. At 30 bps every stock cell is negative. Routing by regime helped a little on design months and hurt on held-out 2026 stock months. Gapped stops average -1.3R to -2.8R, so a loss like the XLF one is normal for these rules.
- Pattern historian: one entry (P1, gap study, 12-08), description only, no rule. Nothing new since.
- Intel: no brief on disk. Nothing new since 12-08 from either desk.

## 6. Health

| Task | State |
|---|---|
| WKT-Watcher (stocks) | Ready, last run Fri 12-11 9:20 AM, result 0, next Mon 12-14 9:20 AM |
| WKT-Crypto-Watcher | Running now, last start today 9:30 AM, next 12-14 9:30 AM. Task result code shows an old non-zero value (2147946720), not explained |
| WKT-Regime-Shadow | Ready, last 12-12 6:30 PM, result 0 |
| WKT-Trend-Ledger | Ready, last 12-13 11:22 AM, result 0 |

- Crypto gaps (6): 12-01 to 12-03 (about 45 hours), then 12-04, 12-05 to 12-06, 12-09, 12-11 and 12-12 overnight. Each ended at 9:30 AM when the task restarts, so the PC was off or asleep at night. No gap since 12-12 morning, so last night worked.
- Stocks: 373 to 383 scans every day 12-02 to 12-11, a few days with data failures (40 to 120 lines).
- Big log file (decisions.jsonl, 60 MB): already untracked and ignored by git since 12-07, so the 12-18 untrack task is done. It grows about 7 MB a day, so the file itself reaches 100 MB around 12-19. That does not break anything on disk. The git history still holds older copies, and the .git folder is 1,031 MB.
- Last nightly system check (12-12) is RED, mostly backups. Not trading specific.

## 7. Decisions for Zac

| ID | Question | My recommendation |
|---|---|---|
| TRADING-2026-12-08-01 | Stop rule for overnight holds | A: keep through 12-24, then test one alternative on paper |
| TRADING-2026-12-08-02 | Leave the PC on so crypto does not drop out | A: yes. Last night worked |
| TRADING-2026-12-08-03 | Confirm which Liquid site | A: you read the sites yourself, no account, no wallet, no leverage |
| TRADING-2026-12-08-04 | Trend ledger exits differ from the locked rules | A: leave, review after about 30 closed trades (3 so far) |
| TRADING-2026-12-07-01 | Watch week likely short of 50 | A: let it finish, start a fresh four week run 12-28 |
| TRADING-2026-12-04-01 | Why the crypto loop stops | Best explanation is the PC being off at night, not proven. Folds into -02 |

No new decisions this week.

## 8. Go-live checklist (last checked in the 12-07 report, nothing since has changed an answer)

| Item | Status |
|---|---|
| 1. 50 decisions, 20 trades, scorecard | No (17 decisions, 10 trades per book) |
| 2. Quality check of the numbers | No, not run |
| 3. Positive after costs | No (-$1,214 at 30 bps) |
| 4. Security test of the watcher | Yes, passed with notes |
| 5. Daily stop and 25 percent cap proven in demo | No, the demo never tripped the daily stop |
| 6. Hostile review on file | Yes for the paper plan, a go-live review is still needed |
| 7. Your account size and loss limit in your words | No |

2 of 7, none signed. **Verdict: not ready, and nothing this week argues for it.** The insider scanner has never run on real data.

## 9. This week

- Runs: stocks Mon to Thu 9:20 AM (last day 12-24), crypto and trend ledger around the clock, shadow at 6:30 PM.
- Measured: counted decisions toward 50, crypto coverage toward 80 percent, trend ledger closed trades toward 30, PONS outcome, first shadow trades.
- Needs from you: keep the PC on and signed in, and answer the six decisions above (the one that matters most is -02, PC on). The shadow data hole fix and a quality check of the numbers wait until after 12-24.
