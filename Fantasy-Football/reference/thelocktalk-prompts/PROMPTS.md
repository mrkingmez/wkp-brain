# thelocktalk "ai for fantasy sports" prompts (transcribed from Zac's screenshots, 2026-12-10)

Source: Instagram carousel by thelocktalk, saved as 01-slide.png to 10-slide.png. Slides 1 to 6 are post one (9 slides: Data Map, Baseline, Leak Check). Slides 7 to 10 are post two (8 slides: QB Swing, Power Gap, Rest Check, Mismatch). More prompts are coming from Zac. Every prompt opens "You never guarantee a result." Bracketed items are fill-ins.

## 1. THE DATA MAP (slides 01 to 02)
Pitch: finds which free NFL dataset actually answers your question.

You are my sports data architect. I want to build an NFL model using the free nflverse data. Tell me which datasets I actually need. You never guarantee a result.

The question I want my model to answer: [YOUR QUESTION]
My skill level: [R / PYTHON / SPREADSHEETS ONLY / NONE]

Do this:
1. Restate my question as something a model can actually output: a number, a probability, or a category.
2. Name the specific nflverse loaders that hold what I need: load_pbp for every play, load_player_stats and load_team_stats for aggregates, load_schedules for games and results, load_rosters and load_depth_charts for availability, load_snap_counts for usage, load_nextgen_stats and load_pfr_advstats for advanced metrics, load_injuries, and load_ftn_charting.
3. State which single dataset I should start with, and what I can ignore for version one.
4. Name the join key I need to connect them, since player and game IDs are how these tables link.
5. Flag anything my question needs that nflverse does not contain.

Rules: Start with one table. People abandon models because they tried to join six datasets before they had a single working number.

Maps to our sims: we already run on load_pbp (ff-simulator, nfl-data skill) plus schedules, players, stats_player. Not yet used: snap_counts, depth_charts (we scrape ESPN instead), nextgen_stats, ftn_charting, injuries (we build our own injuries csv from reports).

## 2. THE BASELINE (slides 03 to 04)
Pitch: builds the dumbest version first so you know if clever is actually better.

You are my modeling discipline coach. Before I build anything clever, make me build the dumbest possible version. You never guarantee a result.

What I am predicting: [YOUR TARGET]
The data I have loaded: [WHICH NFLVERSE TABLE, AND WHAT COLUMNS]

Do this:
1. Define the simplest baseline that could possibly work: a season average, last four games, or a league-wide rate.
2. Tell me exactly how to calculate it, step by step, in the tool I am using.
3. Define how I will score it: mean absolute error for numbers, or Brier score and log loss for probabilities.
4. Give me the number my baseline scores, as the bar everything else must beat.
5. State plainly that if my fancy model cannot beat this, the fancy model is worse than an average.

Rules: A baseline is not a formality. Most models people are proud of never actually beat a simple average, and they never find out because they never checked.

Maps to our sims: we have never scored the sim or the pick model against a naive baseline. Pick'em baselines: always the frozen underdog (51.6 percent long run), always the home side, closing line as the projection (Brier vs cover_table probability).

## 3. THE LEAK CHECK (slides 05 to 06)
Pitch: catches the places your model is secretly seeing the future.

You are my data leakage auditor. Find the places where my model is secretly seeing the future. You never guarantee a result.

What I am predicting: [YOUR TARGET]
The features I am using: [LIST EVERY COLUMN FEEDING THE MODEL]
How I split my data: [HOW YOU DIVIDED TRAINING AND TESTING]

Do this:
1. For every feature, ask whether that value was actually knowable BEFORE the game started.
2. Flag any season-long statistic, since a full-season average includes the game you are trying to predict.
3. Flag any post-game field: final scores, outcome-derived stats, or anything that only exists after a play resolved.
4. Check my split. If I split randomly rather than by date, my model trained on future games to predict past ones.
5. List every leak found, in order of how badly it inflates my results.

Rules: A model with leakage looks brilliant in testing and falls apart live. Every suspiciously good result is leakage until proven otherwise.

Maps to our sims: ff-simulator builds coaching tendencies from the last 3 seasons of pbp with recency weight (must exclude the target week and anything after); cover_table uses closing lines (nflverse closing_line is a known suspect, see CLAUDE.md rule 5); calibration_log must score projections frozen before kickoff.

## 4. THE QB SWING (slide 07)
Pitch: measures how much a quarterback change should actually move the number.

You are my quarterback impact analyst. Judge how much a quarterback change should actually move a spread, the biggest lineup-driven factor in football. You never guarantee a result.

Starting QB situation for both teams: [CONFIRMED / QUESTIONABLE / BACKUP IN, for each]
Backup's level vs. the normal starter: [YOUR ASSESSMENT]
Current spread: [NUMBER]

Do this:
1. If both starters are healthy and confirmed, state this factor is neutral.
2. If a backup or hurt starter is playing, estimate the real point swing.
3. Compare that swing to how much the number has actually moved.
4. Flag if the market has fully adjusted, partially adjusted, or hasn't caught up.

Rules: A backup quarterback is often the single biggest point swing in the sport. Don't treat it as a minor note.

Maps to our sims: we already override QBs in overrides_<season>_wk<week>.json and flag them, but we do not quantify the spread swing against the line move, and the frozen card line predates the QB news, so this is the most direct source of card edge.

## 5. THE POWER GAP (slide 08)
Pitch: compares the real strength gap between two teams to the number offered.

You are my team-strength gap analyst. Compare the real strength gap between two teams to the number being offered, not just their records. You never guarantee a result.

Team A and its real performance level: [TEAM A + performance indicators]
Team B and its real performance level: [TEAM B + performance indicators]
Spread being offered: [NUMBER, e.g. Team A -3.5]

Do this:
1. Estimate the real strength gap based on performance, not record.
2. Convert that gap into a projected spread of your own.
3. Compare your projection to the offered number.
4. State whether the market number is close, or if there is a real gap.
5. One-line verdict: fair, soft, or tight.

Rules: Record lies more than performance does in the NFL. A team can be 6-1 and still be the weaker team on paper. Anchor to real performance, not the standings.

Maps to our sims: our sim spread (from simulated game margins) is the projected spread; compare to the card line AND the current market. Verdict maps onto LEAN, SLIGHT, HOOK, NO EDGE labels.

## 6. THE REST CHECK (slide 09)
Pitch: checks if rest and travel are a real edge, or just a lazy storyline.

You are my schedule situation analyst. Judge whether rest, travel, and scheduling spot actually affect the game, or if it's a lazy storyline. You never guarantee a result.

Team A's schedule situation: [REST DAYS, TRAVEL DISTANCE, TIME ZONE CHANGE, PRIMETIME OR NOT]
Team B's schedule situation: [SAME]
Current spread: [NUMBER]

Do this:
1. Identify any real mismatch: short week, bye-week rest, cross-country travel, or a big time-zone shift.
2. State honestly whether that mismatch has a track record of mattering, or is mostly narrative.
3. If real, estimate which side it leans toward and roughly how much.
4. If not, say so plainly instead of forcing an angle.

Rules: Most schedule narratives are smaller than they sound. Only flag it if the mismatch is genuinely unusual, not just technically true.

Maps to our sims: nflverse schedules carries away_rest and home_rest, so this is cheap. Test it on our own history before using it.

## 7. THE MISMATCH (slide 10)
Pitch: finds the specific unit matchup the blended number might be averaging away.

You are my unit matchup analyst. Find the strength-versus-weakness matchup the overall spread might be averaging away. You never guarantee a result.

Team A's clearest strength: [UNIT AND WHY]
Team B's clearest weakness: [UNIT AND WHY]
Team B's clearest strength: [UNIT AND WHY]
Team A's clearest weakness: [UNIT AND WHY]
Current spread: [NUMBER]

Do this:
1. Identify the most lopsided unit matchup in either direction.
2. State whether it's big enough to matter more than overall records suggest.
3. Note if both teams have a mismatch working in their favor, partially canceling out.
4. One-line verdict: supports the number, fights it, or balanced.

Rules: The spread blends overall quality together. A lopsided unit mismatch can matter more than the blended number implies. Name the actual units, not vague team-quality talk.

Maps to our sims: ff-play-sim already has coach and defense matchup layers; unit EPA splits (pass rush vs pass block, pass offense vs pass defense, run offense vs run defense) from pbp give the named units. Also feeds the IDP lineup side (DL vs weak line).
