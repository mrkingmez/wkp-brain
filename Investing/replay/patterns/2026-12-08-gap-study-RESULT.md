# Overnight gap-down study: result

2026-12-08, pattern-historian, for trading-director. Full tables: `2026-12-08-gap-study-tables.md`. Method: `2026-12-08-gap-study-PREREG.md`. Script: `gap_study.py` (`python -B`, cached data only). Description, no rule tested, no returns computed, so no cash or buy-and-hold comparison.

Gap = open below the prior close by more than X. Hold = at least one such open among the 5 opens after the entry session. Regime = SPY above or at/below its 200-day average, known the day before.

## 2022 to 2025 (percent)

| | >0.5 | >1 | >1.5 | >2 | >3 |
|---|---|---|---|---|---|
| One open, all 20 | 22.9 | 11.7 | 6.4 | 3.7 | 1.5 |
| One open, ETFs, SPY above | 14.3 | 4.6 | 1.4 | too few | too few |
| One open, ETFs, SPY at/below | 29.8 | 14.8 | 7.0 | 4.2 | 1.5 |
| One open, singles, SPY above | 22.3 | 11.6 | 6.6 | 3.7 | 1.4 |
| One open, singles, SPY at/below | 34.6 | 22.3 | 14.3 | 9.0 | 3.9 |
| 5-day hold, all 20 | 67.6 | 41.1 | 24.7 | 15.1 | 6.5 |
| 5-day hold, ETFs | 59.9 | 28.9 | 12.0 | 5.9 | 2.1 |
| 5-day hold, ETFs, SPY above | 50.8 | 20.6 | 7.1 | 2.6 | too few |
| 5-day hold, ETFs, SPY at/below | 83.1 | 49.8 | 24.4 | 14.5 | 5.2 |
| 5-day hold, singles | 72.8 | 49.2 | 33.3 | 21.1 | 9.5 |
| 5-day hold, singles, SPY above | 67.9 | 42.2 | 26.9 | 16.2 | 6.9 |
| 5-day hold, singles, SPY at/below | 85.4 | 67.2 | 49.6 | 33.6 | 16.0 |

## 2026 January to November (check)

| | >0.5 | >1 | >1.5 | >2 | >3 |
|---|---|---|---|---|---|
| One open, all 20 | 24.3 | 12.5 | 6.9 | 4.3 | 1.8 |
| 5-day hold, all 20 | 72.5 | 44.5 | 27.3 | 17.2 | 7.5 |
| 5-day hold, ETFs | 64.6 | 32.1 | 16.0 | 7.8 | too few |
| 5-day hold, singles | 77.7 | 52.8 | 34.8 | 23.6 | 10.9 |

XLF alone, 2022 to 2025: one open 17.6 (>0.5), 5.9 (>1); 5-day hold 54.0 (>0.5), 21.7 (>1). Above 1 percent: too few (under 30 gaps).

## Limits
- A gap below the prior close is not a stop being jumped. The stop is measured from entry, so drift before the open counts too. This study does not give the odds of filling under a stop.
- A real position can exit before day 5, so the hold figures describe a full 5-session hold.
- IEX open and close are IEX prints, not the official auction prices.
- Dividends are not adjusted. If a name pays quarterly, up to about 4 days a year (about 1.6 percent of days) can carry a false piece of gap, mostly affecting the 0.5 percent column. Ex-dividend dates were not checked; a crude calendar-band look showed no clear clustering for XLE or XLF.
- Survivorship: the list was picked in late 2026 and is mostly large winners.
- Cases are not independent: symbols gap on the same days and hold windows overlap (the every-5th-day check lands close to the full figures). The 30-case rule counts distinct gaps (symbol and day), not overlapping windows; some cells still sit on far fewer dates (ETF >3 percent at/below: 33 gaps on 16 dates).
- At/below-200d is 281 of 1003 days, mostly 2022 to January 2023 and March to May 2025. One big bear market, no 2008 or 2020-style crash inside the span.
- 2026 holds very large November moves (example: NVDA open 33 percent above the prior close on 11-23) that were not checked against a second source.
- Held-out months in `..\HOLDOUT.md` and 2026 have now been looked at for gap statistics. A later stop-width, gap-cancel or overnight-exit rule cannot call them unseen. Design-month-only tables are in the tables file.
- The XLF 2026-12-03 event is after the data ends (11-30).
