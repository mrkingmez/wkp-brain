# Held-out months, written before any data was pulled or any replay run
Written: 2026-12-08 10:37 EST (trading-director)

Replay span: 2022-01 through 2026-11. The live watch week (December 2026) is excluded.

- DESIGN months (may be looked at): every month of 2022 to 2025 EXCEPT February, May, August and November.
- HELD-OUT months (never used to choose or tune anything): February, May, August, November of 2022, 2023, 2024 and 2025, AND all of 2026-01 through 2026-11.

A trade belongs to the month of its entry. Indicators use past bars only, across the boundary.

Rules of use:
1. The current frozen rules have nothing to tune; they are run once on both sets and reported separately.
2. The regime-switching shadow rules are fixed in writing (Investing\upgrade-2026-12-08\SHADOW-DESIGN.md) BEFORE the held-out months are run.
3. Any change made after seeing held-out results makes those months spent for that rule family. It must be said in the report.
4. Known limit: the four regime names and strategy ideas came from a social post made in late 2026, and the author of these rules knows market history through mid 2026. "Held out" means not tuned on by running code, not "unknown to the author".

## Changes after the first design-month results, before registration (software-director, 2026-12-08)
Bug fixes from software-tester pass 2, not tuning. No threshold, router rule, brake value, cost level or set changed.
- Stock replay: exits from completed bars are now booked, and the brakes checked, before a waiting signal fills (a brake could be missed). Design rerun: same 3719 trades with the same entries and exits; 25 stock rows differ in share count only.
- Held-out gate: refuses if a first run is already recorded here, and refuses short data.
- Shadow run only: fetch guards (new data-guard config key shadow.max_crypto_gap_hours = 6, which moved the config hash from 21a53c66aefe35c2), carried-over ledger rows.
- One report header line (added after the last design run).
- Design-month runs logged in out\design-runs.log: two full runs and one diagnostic run (stocks A only).
- The drawdown halt 10 percent and dropped losing-day pause (SHADOW-DESIGN v3) were set before any design run.

## Registration 2026-12-08T17:28:39Z (software-director)
- SHADOW-DESIGN.md sha256: 03daa9b7bdcea607ec9e5fe13b49a363edf04c90dcd523da80a44722b7ff61ac
- shadow strategy code sha256 (rs, vendor, run.py, replay.py): 63769de61707ebd0f8df254258b179bbcf295111d496e2423f1f1cf8b7b1a961
- config hash (config.yaml plus vendor configs): 8d44a12eeaa08b49
- design-month runs before this registration: 3

## Held-out first run 2026-12-08T17:28:44Z
- code sha256: 63769de61707ebd0f8df254258b179bbcf295111d496e2423f1f1cf8b7b1a961
- config hash: 8d44a12eeaa08b49
