---
name: feedback-no-pick-is-wrong-pick
description: Pick'em scoring: a game with no pick marked on the card counts as a wrong pick (loss), never skipped (Zac 2026-12-19)
metadata:
  type: feedback
---

Zac (2026-12-19): "if it is a no pick then it is a wrong pick." Said about the Week 15 card, where the already-kicked-off SF at LAC game had no mark.

**Why:** that is how the pool scores it; excluding unmarked games would overstate his record.

**How to apply:** grading, the accuracy tracker and the dashboard pick'em panel count an unmarked game as a loss. Dashboard code (pickem_card.py and the panel) may treat pick None as skipped today; software-director to fix after the Monday 12-21 reset. Related: [[feedback-fantasy-timing]].
