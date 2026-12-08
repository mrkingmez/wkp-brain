# Overnight gap study: written BEFORE the first run

Written 2026-12-08 by pattern-historian, ordered by trading-director. Budget set before the run: about 30 minutes, $0, no data pulls.

## Question
For the 20 watch-list stocks, how often does the open sit below the prior close by more than 0.5, 1, 1.5, 2 and 3 percent, and how often does a 5-session hold meet at least one such open?

## Data
`D:\WKP\Investing\replay\data\stocks-1day.json.gz` (cached; Alpaca IEX daily, split adjusted, not dividend adjusted).

## Spans
- Main: 2022-01-01 to 2025-12-31.
- Check, shown separately: 2026-01-01 to 2026-11-30.
- Side view: the main span restricted to the HOLDOUT.md design months (all months except Feb, May, Aug, Nov).

## Held-out status
`replay\HOLDOUT.md` reserves Feb, May, Aug, Nov of 2022 to 2025 and all of 2026. This job is description, not a rule being tuned, but it looks at gap statistics in those months. Any later stop-width, gap-cancel or overnight-exit rule built from these numbers must treat those months as seen.

## Definitions
- gap(t) = open(t) / close(t-1) - 1, where t-1 is the previous date on SPY's calendar. If the symbol has no bar on t-1, the gap is dropped.
- Event at X percent: gap(t) < -X/100.
- Window: entry during session e; the five opens e+1 to e+5, each against its own prior close (the watcher's time stop exits at the open of the 5th session after entry). A window counts when all five gaps exist and e through e+5 sit inside the span. Windows overlap; a non-overlapping count (every 5th entry day) is shown beside them.
- Regime for a gap: SPY close(t-1) above, or at/below, the mean of the 200 SPY closes ending t-1.
- Regime for a window: the same test on the day before the entry session (e-1).
- Groups: ETF = SPY QQQ IWM DIA XLK XLF XLE XLV. Single = the other 12.
- Reporting: a cell with fewer than 30 event cases is "too few to say". Distinct calendar dates are counted too, because symbols move together.
- Variants tried: the five thresholds above, nothing else.

## Amendment 2026-12-08, made AFTER the first run
Stricter reporting only, no definition of gap, window or regime changed: in hold tables the 30-case rule now counts distinct underlying gaps (symbol and day), not overlapping windows, and the dates shown are gap dates.
