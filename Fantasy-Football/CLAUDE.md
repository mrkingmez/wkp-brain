@../ME.md
@../projects.md

# Fantasy Football — Venture CLAUDE.md

## Status
PERSONAL. Off the WKP income venture board — does not compete with Kingdom
Planners, WWD, or any business venture for build hours or scheduling.
Goal is competitive: bragging rights and the league trophy, not revenue.
Real weekly deadlines still apply (see below), so this folder is fully
built out like an active venture even though it stays off the board.

## What this venture is
Two competitions, one repo:

1. **Dynasty fantasy league** — Imperium Romanum Fantasy League (IRFL).
   12 teams, 3 divisions (Italia, Macedonia, Aegyptus). Team: Caerellius
   Lions, franchise ID 0012. Full PPR, heavy IDP scoring (8 of 17 starters
   are defensive: DT+DE, LB, CB+S combined pool). $5000 soft salary cap,
   contracts tracked through 2028. 2026 is an all-in year — win it now,
   before a likely rebuild.
2. **Pick'em pool** — long-running league with army buddies (Brad, Rice,
   others), 12+ years running. 20-game card: 4-6 college games plus all
   pro games, against the spread. Commissioner sets the line Monday and
   it's frozen all week. Underdog wins ties. Card locks at Thursday-night
   kickoff — except Week 1 2026, which is a Wednesday opener (Sept 9,
   8:20pm ET), so that week's deadline moves up a day. Historical 12-year
   hit rate is ~62% against the spread, likely because the line is
   frozen Monday and real money moves the number Tue-Thu.

   **The card is always 20 games, full stop — repeated correction
   2026-09-16 after the Week 2 doc dropped this.** The Monday Night
   Football game is game 20 of 20, not a separate category — it gets a
   real ATS pick (or straight-up pick) formatted exactly like games 1
   through 19, and that pick counts toward the score the same as any
   other game. The Monday-night total-points guess submitted alongside
   it is ONLY the tiebreaker mechanism (used to settle ties in total
   correct picks) — it is never itself a scored pick and never a
   substitute for an actual winner/spread pick on that game. Every
   weekly pick doc (model card, `docx_picks.py` output, any prep
   summary) must show 20 numbered PICK lines, never 19 plus a
   "tiebreaker note."

## Hard deadlines
- Lineup and pick'em card: locked at kickoff of the first game of the
  week (normally Thursday night, Wednesday for Week 1 2026).
- No agent submits anything on MFL or the pick'em platform. This folder
  is decision support only — Zac makes the final call and submits by hand.

## League IDs / config (not secret, safe to keep in plain files)
- MFL host: www44
- MFL league ID: 43094
- MFL season year: 2026
- MFL username: mrzacking

## Credentials (never in files — env vars only)
Two tokens this venture expects to find as environment variables, not
committed anywhere:
- MFL_API_KEY — read access to roster/player exports
- ODDS_API_KEY — The Odds API, NFL + CFB spreads

## Known platform constraints
- MFL's API will not return raw player stats (licensing restriction,
  confirmed in their own developer terms). Box scores have to come from
  a screenshot of MFL's live-scoring page each week — this cannot be
  automated around, it's a deliberate ToS block, not a technical gap.
- Odds API is connected two ways: through Composio for in-chat pulls,
  and via ODDS_API_KEY for anything Claude Code runs locally. Same key,
  two paths — use whichever surface you're in.

## Dead cap on drops (roster-move decisions)
Cutting a player costs dead cap against this year's $5000 soft cap. The
hit is a percentage of that player's contract (their `salary` in the MFL
export), set by how many years are left on the deal (`contractYear` in
the export):

| Contract runs through | Years left | Dead cap if cut now |
|---|---|---|
| 2026 | 1 | 20% of salary |
| 2027 | 2 | 40% of salary |
| 2028 | 3 | 60% of salary |

So an expiring cheap contract is nearly free to cut; a long expensive
one is not. Examples from the current roster: cutting a $600 / 2026
player costs 120; cutting a $425 / 2028 player costs 255.

**90-day no-team exception (locked 2026-10-07, Zac's call, stated from the
league rules):** a player with no NFL team for 90 days carries NO dead cap
when cut. Open points not yet confirmed by Zac: whether a practice-squad
signing counts as "with a team," and whether a new signing restarts the
clock. Until he answers, treat a practice-squad player as still attached
and quote normal dead cap. Current cases: Troy Andersen (released by ATL
2026-08-07, unsigned, clear to cut free on 2026-11-05); Sterling Shepard
(on NYJ practice squad since 2026-09-15, status depends on the open point).

RULE: any time a drop is on the table, state the dead-cap cost of that
specific drop (salary x the rate above) and what it does to available
cap room. Never recommend a cut without that number. Prefer dropping
expiring (2026) and low-salary contracts; flag when a proposed cut
carries a dead-cap hit large enough to matter against the $5000 cap.

## Roster maximizer model (lineup decisions) — corrected 2026-09-15
Never just pull a consensus projection number and rank by it — that is
not the model, that is skipping the model. For every start/sit call,
actually research and weigh, per player, per week: snap % trend (last
3 games), target share / touch share (last 3 games), opponent
points-allowed to that position, game total + spread, and any current
injury/practice-report news. Weight recency > name recognition. Full
PPR inflates pass-catching backs and slot WRs relative to standard
scoring. IDP scoring here is volume-heavy (1pt/tackle, 3pt/sack), so
high-tackle LBs often outscore big-play DBs — rank the combined S/CB
pool by projected points, not by position label. Deliverable is a
specific recommended starting lineup with the reasoning behind each
close call, not a projections table.

## Card structure (updated after seeing the actual Week 1 card)
Every weekly card has three parts on different resolution timelines:
1. **20-game ATS pool** — the recurring weekly pick. Normally locks
   Thursday kickoff; check the actual card, since the NFL schedule can
   move the lock (Week 1 2026 is a Wednesday opener).
2. **Eliminator Challenge (EC)** — league rule (Zac, 2026-10-15): the EC
   team must ALSO be the ATS pick in its game. You cannot take a team in
   the EC and its opponent against the spread (Rams EC means Rams -12.5
   ATS, not Arizona +12.5). Pick the EC first, then force that game's ATS
   pick to match. EC restarted Week 6 2026 after EC 1 ended
   with a winner, so every team was available again that week. One team per week, marked with an X
   in a yellow box, season-long survivor-style side pool. Logged
   weekly in `FUTURES-PICKS.md` even though it's a recurring pick, since
   it's tracked across the whole season.
3. **Season-long futures** — Super Bowl winner, 14 playoff seeds, and
   the final NCAA CFP top 12 in order. Made once, on the Week 1 card,
   graded only at season's end. Live in `FUTURES-PICKS.md`, never
   graded against a weekly result.

Cards live in `cards\` inside this venture folder. The standing filename
convention for every week is `CODENAME_WeekN Entry.xls` (e.g.
`Fantasy-Football\cards\CODENAME_Week1 Entry.xls`) — that's the real
naming used on disk, not `2026-wkN-card.xls`. Picks get entered directly
into the card file's blank cells — the card is the record, there's no
separate answer sheet.

## Pick'em model (card decisions) — corrected 2026-09-15
**The blank card Zac drops in `cards\` each week is the trigger to
produce picks, not something to wait on.** He is not filling it out
himself before handing it over — a blank frozen-line card IS his normal
weekly input. Do not report "no picks yet" and stop; that misreads the
whole workflow.

The actual weekly cycle, three separate cards:
1. **Model card (this venture's job, due same day the blank card
   appears, before Thursday kickoff).** Take the blank card, compare
   the frozen line against current lines pulled Wednesday/Thursday
   (flag any game moved 2+ points, that's the edge — the frozen number
   goes stale against a market that keeps moving on injuries and sharp
   money), and pick a winner for every game: against the spread AND
   straight-up. Set the Monday-night tiebreaker off the Vegas
   over/under, shaded slightly under (posted primetime totals skew a
   touch high). Hand back a finished set of picks, not a diff report —
   this is the model's submission for the week.
2. **Zac's card** — he fills out his own picks separately, later,
   from his own read (not from the model card). Not this venture's
   job to produce.
3. **Reality** — actual game results after Monday Night Football.

After MNF, grade all three against each other (model vs Zac vs
outcome) to build the season prediction model — that's what
`tracker\predictions.csv` / `grader.py` are for. Never skip straight
to grading without having produced the model card first.

## Straight-up picks are NFL only (locked 2026-10-07, Zac's call, future weeks)
The straight-up card (winners only, no spread) covers NFL games only. Do not
produce SU picks for college games. The ATS card still covers all 20 games.
Applies from Week 6 on. The Week 5 doc already has college SU picks, ignore them.

## Pickups folder layout (locked 2026-10-07, Zac's call, it was jumbled)
`D:\Documents\Pickups 2026\` has one `Week N\` folder per week holding that
week's .docx and the card .xls files (blank, Sanders, Sanders P). All of
Claude's .md working copies live in `Claude MD Files\` there, never loose in
the root or in a week folder. `dashboard\config.py` reads the week folders.

## Weekly workflow fixes (locked 2026-11-10, Zac approved after a bad Week 9)
Details, numbers and code: `Fantasy-Football\fixes-2026-11-10\` and `reports\Fixes-2026-11-10-Report.md`. Every rule below says what evidence
supports it; the samples are small, so none is sold as a proven edge.

**1. Thursday saved-lineup input (screenshot).** Every Thursday Zac sends a screenshot of his SAVED MFL lineup. The Thursday rerun
(lineup and report) starts from that screenshot, not from the last known sheet. Order: (a) run
`fixes-2026-11-10\read_saved_lineup.py <week>` first; it reads the saved starters through the read-only API (works from Tuesday, confirmed 2026-11-10;
NOT yet confirmed for a lineup edited Thursday morning); (b) if the screenshot and the API disagree, trust the screenshot and say so;
(c) if no screenshot has arrived by the time the Thursday rerun is due, run it anyway from the API read, label the report
"SAVED LINEUP NOT CONFIRMED BY SCREENSHOT", list the swaps as "from the API read, last updated <time>", and ask for the screenshot in the first line of the output.
Never assume the lineup on MFL is the lineup in the report (Week 9: the report's 17 and the saved 17 differed at TE and DL).

**2. Pick'em labels.** Every game on the card gets: gap in points between the frozen card line and the current market, a probability
(`pickem_labels.py`: Phi(gap/13.2)), and one of LEAN (gap 2+, about 56 to 60 percent), SLIGHT (gap 1 to 1.9, about 53 to 55 percent) or NO EDGE, COIN FLIP
(gap under 1). A pick for a NO EDGE game is shown as "no edge", with Zac's own read in its own column; if Zac has no read, the long-run tiebreak is the frozen
underdog (51.6 percent on half-point lines 2016 to 2025, n=1,358, not statistically separable from 50). College games have no market data in the tracker: always
NO EDGE unless a gap is supplied. Never present an ATS pick as conviction; always show "expected right out of 20" (about 10.3, SD 2.2). Week 6 to 9 NFL
games: 38 of 57 were NO EDGE.

**AMENDED 2026-11-12 (Zac approved the audit proposals in chat, "do all that is proposed").** Rule 2: probability now comes from `ff-simulator\scripts\cover_table.py` (real games with the same closing line, blended with the curve). LEAN and SLIGHT are unchanged. A game under 1 point is HOOK when the table gives one side 53 percent or more (take that side), otherwise NO EDGE and the frozen underdog. Straight-up picks use the market only (play-sim tilt removed). Rule 3: lineups score about 13 points above the sim because managers start the players who beat their number, so do not correct for it in head to head. Rule 4: Questionable and no practice now has a 40 percent play chance from the injury file (replaces the 0.55 multiplier); limited or full stays at 75 percent; the 1.8x bench rule is retired because the optimizer sees the risk directly. Backtests in `reports\Fantasy-Sim-Audit-2026-11-12.md`.

**3. Ranges, not points.** Every lineup projection is quoted with its range: one sigma 30 points on a 17-man lineup (80 percent range projection plus or minus 38),
and head-to-head win probability = Phi((mine minus theirs) / 42). Run `fixes-2026-11-10\run_weekly_calibration.py <last completed week>` every Tuesday after MNF; it re-scores
every projection against MFL results and appends to `calibration_log.csv`. Do NOT shrink sim means: weeks 6 to 9 show the means are unbiased (see report).

**4. Injury rule for Thursday-lock slates.** Questionable and did NOT practice Wednesday: multiply the blend by 0.55 (exact-timing check: actual was 0.48 of
projection, zero rate 67 percent, n=57). Questionable and limited or full on Wednesday: no change. Starting QB Out or Doubtful: multiply that team's RB/WR/TE
by 0.86 (3 seasons n=113: 0.80 vs 0.93 healthy). In practice a Wednesday-DNP Questionable starts only when his blend is at least 1.8x the healthy bench alternative. Always list the player's Wednesday practice status
in the status line.

**5. Escalate data errors.** nflverse closing_line for JAX at BAL Week 9 is +3.0 against an Odds API market of home -10: treat nflverse closing lines as suspect when they
differ from the Thursday pull by 5+ points (grading uses the frozen line, so grades are unaffected).

## Escalation
Flag to Zac, don't guess, on: any player tagged questionable/doubtful
with no clear source, any line move that looks like a data error rather
than real movement, and anything that would require submitting a pick
or lineup on his behalf.

## Logging
Every director session ends with a one-line entry in `LOG.md` in this
folder — date, week number, mode, and a pointer to any deliverable
produced. Newest on top. This is the season's record; without it the
roster model has no history to weight against and Zac has no way to
check whether the pick'em edge is actually beating 62% ATS.

## Jarvis integration
No manual registration needed. Claude Code auto-discovers everything in
`.claude/agents/` and `.claude/skills/` — placing the director and skill
files in the right folders (see repo structure below) is the whole
setup. Jarvis just needs to recognize casual cues like "it's Monday" or
"let's pull stuff" and hand off; the director's own description field
carries those trigger phrases, and the director itself resolves which
mode (Monday / Lineup / Card / Recap) a vague nudge means — see
`fantasy-football-director.md` for that logic. This venture is not on
the main venture status board (personal, not income), so it won't
appear there — that's expected, not a gap.

## Repo structure (once built tonight)
## No pick counts as a wrong pick (Zac 2026-12-19)
In the pick'em pool, a game with no pick marked on the submitted card is scored as a LOSS (a wrong pick), not skipped or excluded. Grading, the tracker and the dashboard pick'em panel must count unmarked games as wrong. Example: Week 15 row 1, SF at LAC, had no pick on the submitted card and counts as a miss. (memory/feedback-no-pick-is-wrong-pick.md)
