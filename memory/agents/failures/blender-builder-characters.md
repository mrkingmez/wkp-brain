
## 2026-11-29 | Drill B-5 planar head (graded FAIL, critical 2) | cost: one drill run, no credits
- What happened: head built from a numeric vertex table; renders show banded shelf mouth, one flat cheek panel, box ears, streaks from 16 non-planar quads. `ANIMATION\training\round-2026-11-29\grades\B-5-GRADE-2026-11-29.md`
- What the maker's guidance said: skill blender-planar-head-modeling (Zac's starterKit) wants planes read in side view; STANDARDS correction 2026-11-01.
- What we did instead: table-driven rows, measured proportions from our own labels (circular).
- Root cause: wrong method (numeric table instead of hand box-modeling over loaded reference).
- Fix: box-model by hand in edit mode over loaded references, more columns at cheek and jaw, ears as sub-mesh, check face planarity before rendering.
- Re-drill: OPEN (B-5 v2 not yet re-run).
