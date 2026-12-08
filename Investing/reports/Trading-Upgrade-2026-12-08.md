# Trading Upgrade, December 8

**Bottom line: the bot can now shift with the market, on paper. Tested on past prices, shifting did not make it profitable. No real money.**

"R" below means one planned loss. -2R is twice what the trade was supposed to risk.

## How the new version thinks
1. It first names the market: rising, falling, choppy, squeezing, or not sure.
2. It needs 4 of 5 checks to agree. Otherwise it is "not sure" and buys nothing.
3. Rising: buys dips and breakouts. Choppy: buys oversold bounces at half size. Squeezing: breakouts at three quarters size.
4. Falling: buys nothing. It never shorts and never borrows.
5. Wild markets make positions smaller, never bigger. New buys stop if the paper account drops 10 percent from its high.

It runs beside the frozen paper test, once a day at 6:30 PM. The frozen test is unchanged. It changes what gets bought, not how trades are sold. Today it called both stocks and crypto falling.

## Why XLF lost 2.45R
It closed at 57.21 and opened the next morning at 56.12, under the stop of 56.97. The sale happened at the opening price. Not a math error. In 2022 to 2025, about 4 of every 10 five-day holds on our list saw at least one overnight drop bigger than 1 percent (about 3 in 10 for the index and sector funds, 2 in 10 for XLF). Several of our stops are about that tight.

## What the closed paper trades showed
- Stocks: 7 signals closed, 1 winner. Most losers went against us almost at once.
- Crypto: 5 signals closed, 0 winners, during a hard fall.
- The two worst crypto losses (-6.46R and -3.67R) happened while the watcher on your PC was off for about 45 hours. Price data suggests about -1R if it had been running and you had sold by hand at the first chance. Why the watcher stopped is not known.
- A week of trades is too few to judge the rules.

## What the past-price test showed
Stocks, January to November 2026, months not used to build anything, with the higher trading cost (0.30 percent each way):

| Approach | Trades | Average per trade | Paper account |
|---|---|---|---|
| Current rules | 163 | -0.27R | down 10.84 percent |
| New shifting rules | 48 | -0.72R | down 10.78 percent |
| Just holding the S&P 500 fund | n/a | n/a | up 7.4 percent |

- The new rules hit their 10 percent safety stop on June 23 and bought nothing after it. Shifting alone, without that stop or the size cuts, was 79 trades, -0.65R, down 15.2 percent. Still worse than the current rules.
- With a much lower cost (0.05 percent) the current rules made 9.0 percent counting only the trades you could have made by hand around work, and the new ones lost 5.6 percent. Filled right away instead, the current rules lost 3.6 percent. In the other test months they lost to just holding the S&P 500 fund even at the low cost. Our real cost is not measured yet.
- Crypto: shifting traded far less, so it lost less (down 12.5 percent against 59.7, assuming the higher fee on Robinhood's published schedule). It still lost money per trade on average. 25 trades is too few to say more.
- Stocks: the new rules looked a little better than the current ones on the months used to design them, though they still lost 17.7 percent there at the higher cost. On the other months they were worse.

**No edge shown.** The shadow run stays on as a forward test.

## The three sites
| Site | What you can do |
|---|---|
| Forex Factory | Read it yourself. We could not open its terms, so the bot does not pull from it. |
| Capitol Trades | Read it yourself. Same reason. |
| Liquid trading | Probably liquid.trade, or Hyperliquid, the name on your screenshots. liquid.trade bans automated pulls and runs on Hyperliquid, whose terms bar US residents. Do not open an account or connect a wallet. |

## Two new helpers
- **intel** watches company and world news. This week: Federal Reserve decision Wednesday 2:00 PM ET, inflation report Thursday 8:30 AM ET.
- **pattern-historian** checks what happened in the past before we believe an idea.

## Go-live checklist: 2 of 7, none signed (unchanged)
| Item | Status |
|---|---|
| 50 decisions, 20 trades, scorecard | No |
| Quality check of the scorecard numbers | No |
| Still profitable after costs | No |
| Security test of the stock watcher | Yes, with notes |
| Daily stop and position limit proven in demo | No |
| Hostile review on file | Yes, for paper only |
| Your own words on what you can afford to lose | No |

## What only you can do
1. **The stop.** Keep it until December 24, then test one wider stop with smaller size on paper? I recommend yes.
2. **The crypto watcher.** Leave your main PC on and signed in. A restart check added after December 24 is my plan; say yes if you want it sooner, since it touches the frozen test.
3. **By December 24:** start a fresh four-week paper run on December 28, or stop? The current one will likely fall short of 50 decisions. I recommend the fresh run.
4. **Which "Liquid trading" you meant,** if neither of those.
