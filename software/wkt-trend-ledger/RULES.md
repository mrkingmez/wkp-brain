# Trend coin paper ledger: rules (written 2026-12-08, before the first run)

PAPER ONLY. No keys, no orders, no account access. It watches and writes down.

**Coins.** On Robinhood's public currency-pair list as "tradable" AND quoted in USD on Coinbase. Not BTC, ETH, SOL, stablecoins or gold tokens. Whether Zac's own account and state can buy each one is NOT VERIFIED.
**Check.** Every 15 minutes while the PC is on.
**Flag (a surge).** Up 15% or more in 24 hours, OR up 8% or more with 24-hour volume at least 3 times the coin's 30-day daily average. Needs $100,000 of 24-hour Coinbase volume to be written down.
**Get in (all must be true; missing data = no).**
1. 24-hour dollar volume at least $1,000,000.
2. Bid/ask spread 1.0% or less.
3. Not chased: 24-hour rise 40% or less, last full hour 10% or less, and no more than 10% above the price at first flag.
4. Still moving: last full hour closed up, and price within 7% of the 24-hour high.
5. Fewer than 4 open paper trades.
A refused flag is rechecked for 12 hours. Same coin is not flagged again for 48 hours.
**Stake.** $10 of paper money per trade.
**Get out (first that happens).**
1. Stop: 2 x ATR (14, 1-hour bars) below the fill, never tighter than 5% or wider than 15%.
2. Trailing exit: once up 15% from the fill, out if price falls 20% from the highest price seen.
3. Time stop: 3 days (locked crypto rule).
**Costs.** Buy at the ask, sell at the bid, plus 0.30% slippage and 0.95% fee on each side. Robinhood's real spread and fee are NOT AVAILABLE here; these are assumptions.
**Honest limits.** Prices are Coinbase, not Robinhood. A stop is checked every 15 minutes, so a fast crash fills worse than the stop, as written in the ledger. If the PC was off, the exit line says so.
**Failed spikes.** Every flag, entered or not, is judged over 72 hours from the flag price: RAN (hit +20% first), FAILED (hit -10% first), FIZZLED (neither). Highest price seen over 7 days is kept, so a payout missed by an early exit or a refusal still shows.
**Differences from the locked rules.** No 0-100 score and no 2.5R target (a fixed target would cap the run this ledger exists to see). This is observation, not a trading phase. Thresholds are in config.json; they are untested guesses. Change one at a time.
