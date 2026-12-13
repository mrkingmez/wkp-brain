# Plan: applying the lenses to the pick'em card (written 2026-12-10, nothing run yet)

Hold: cards and the Week 14 / bowl docx are NOT touched until Zac's remaining prompts arrive. Everything below is analysis and new columns only.

## What is on disk to backtest (checked 2026-12-10)
- tracker\predictions.csv: 211 rows. Graded model picks exist for Weeks 6 to 9 only (80 rows, plus Week 8 control and assisted cards). Weeks 10 to 12 are logged but ungraded. Week 1 rows are ungraded, Weeks 2 to 5 and 13 have no model rows (backfill task FF-2026-11-12-03).
- data\nfl\schedules\games.parquet: results and spread_line for all 2026 games, so Weeks 1 to 13 can be graded.
- Frozen card lines: `cards\CODENAME_Week N Entry.xls` and tracker\historical_cards_2022_2026_raw.csv (2016 to 2025 frozen-line history behind the 51.6 percent underdog base rate).
- Not on disk: our Thursday market snapshots for most weeks (only odds files for recent weeks), so the model-vs-market comparison is limited to weeks that have one. Backfilled rows get labeled BACKFILL, not passed off as live picks.

## Step 1. Baseline and true hit rate (Baseline lens)
1. Grade the model picks Weeks 6 to 12 against results (ATS and SU), report n and a 95 percent interval. Expect about +-6 points of hit rate at n near 130, so a 60 percent claim cannot be proven yet.
2. Score against dumb baselines on the same games: (a) frozen underdog, (b) home side, (c) favorite SU, (d) current market as the projected spread. Score ATS hit rate plus Brier and log loss on cover probability, MAE on margin.
3. Rule: if the model does not beat the underdog baseline, say so, and change the default pick rule.
4. Reconcile the 9, 9, 6 run (and Zac's own card) with these figures.

## Step 2. Leak check on ff-simulator inputs (Leak lens)
Audit list, each marked knowable-before-kickoff or not:
- pbp window: confirm tendencies for week N exclude week N and later; check the 3-season recency weights.
- Injuries file: Wednesday report vs Thursday vs final designation; the backtest must use only what was posted at pick time.
- QB overrides: set by hand from news after the fact in past weeks; flag any backtest that uses a QB known only post-kickoff.
- Odds: which snapshot (Monday frozen, Wednesday, Thursday) feeds cover_table; closing lines include late news, so a closing-line-based table is slightly optimistic for a Thursday pick. nflverse closing_line has a known bad row (JAX at BAL Week 9).
- calibration_log and cover_table: split by date (train earlier seasons, test 2026), never random.
Output: ranked leak list with estimated inflation.

## Step 3. New per-game columns (QB Swing, Power Gap, Rest, Mismatch)
Added to the weekly pick table (md and docx, after Zac's go):
1. QB swing: starter vs backup per team, estimated points swing (QB EPA/play gap scaled to points), line movement since the frozen card line, verdict FULL / PARTIAL / NOT ADJUSTED. Source: depth charts, overrides, pbp EPA.
2. Power gap: sim or EPA-based projected spread vs card line and vs current market, verdict FAIR / SOFT / TIGHT, in addition to the existing LEAN / SLIGHT / HOOK / NO EDGE label.
3. Rest and travel: home_rest, away_rest from schedules, time zones, short week or bye. Only printed when genuinely unusual (rest gap of 3+ days, west-to-east early game, cross-country); otherwise the cell says "none". Validate on our history first, drop if it shows nothing.
4. Unit mismatch: one line naming the units (for example "KC pass rush vs LV pass blocking, sack rate allowed"), with supports / fights / balanced against the pick.

## Step 4. Disagreement list
After columns exist, list every game where a lens points to the opposite side from our current pick (Week 14 and bowls), with which lens, size, and the confidence. A flip needs the lens to clear the baseline test in Step 1, not just look good. Bowls: QB swing becomes opt-out and portal impact, rest check is mostly irrelevant, so lean on Power Gap and Mismatch.

## Data gaps seen
- Only 4 graded weeks of model picks; weeks 10 to 13 need grading first.
- nflverse has no practice participation by day we can use before kickoff other than what we build ourselves; depth_charts and snap_counts need a 2026 load check.
- College: no market history in the tracker, so no baseline backtest for the 5 college rows or the bowl card (45 games). nflverse is NFL only.
- Spread-swing for QBs needs a point value per QB; our sample of backup starts this season is small.
- ftn_charting and nextgen_stats not yet pulled or checked for 2026 coverage.

## Run order when the rest of the prompts arrive
1. Grade Weeks 6 to 13 and run the baseline table (Step 1).
2. Leak audit (Step 2).
3. Build the columns for Week 14 and the bowl card (Step 3), then the disagreement list (Step 4).
4. Fold any new prompts into PROMPTS.md and this plan; wait for Zac before editing the docx.

## Added 2026-12-10: "NFL Project Ideas" PDF by ethandojo (copy in reference\984f4b7f-NFL_Project_Ideas_by_ethandojo.pdf)
Three main ideas plus ten short ones. Mostly video and computer-vision projects, so little applies to picks.

Already do:
- #3 NFL Game Predictor (win probabilities from nflverse efficiency, turnovers, QB, home field): ff-simulator Monte Carlo plus cover_table already output probabilities. Gap is the same as the Baseline lens: no logistic regression or Brier score benchmark, and no "factors that drove it" readout.
- AI Scouting Assistant and NFL Play Search Engine (situational questions over pbp): ff-play-sim coach tendencies already answer "what does this offense do on 3rd and long".

Worth a build (cheap, free data):
1. Baseline game predictor, logistic regression on pre-game EPA, rest, QB, home field, trained by date split. This is the dumb-baseline yardstick the Baseline and Leak lenses need, and its top factors can feed the per-game note. Highest value, about one afternoon.
2. Blitz and coverage tendency by defense (nflverse pbp has pass rushers, pressure, man/zone from ftn_charting if 2026 coverage exists): feeds the Mismatch column (pass rush vs pass block).
3. QB Decision Analyzer, only as a QB-quality input: season EPA per dropback and sack rate by QB for the QB-swing value of a backup.

Not worth it for us:
- Highlight reel (#1), coverage vision model (#2), play diagram, route recognition, running lane, play similarity, draw-a-play: need video or Big Data Bowl tracking data, no pick'em or lineup payoff. Highlight reel belongs to the Studio/WWD side if ever wanted.
- AI Offensive Coordinator: not a pick or lineup input.
