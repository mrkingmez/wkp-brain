---
name: project-ai-filmmaker-department
description: AI video prompts belong to the ai-filmmaker director with a researcher bench and a checker bench, not graphic-design (Zac 2026-11-29, said he had already changed it over a month earlier)
metadata:
  type: project
---

Zac 2026-11-29: "We need an AI film maker who handles AI video prompts, and they have agents to research proper prompting and to check it against our prompting we have already learned. I am so tired of repeating myself." He says he made this change more than a month ago, but no spec or memory on disk recorded it (checked 2026-11-29), so I kept routing video prompts to graphic-design.

**Why:** Video prompts are a different craft (keyframes, transitions between pictures, continuity) from still-image prompts, and past video prompts all failed lint (negation in 24 of 24).

**How to apply:** AI video prompts and video-gen sheets go to `ai-filmmaker` (answers to studio-director, open to every director), which orders `ai-video-prompt-researcher` and `ai-video-prompt-checker`. graphic-design keeps still-image prompts. Sheet format: style line, PICTURE, PROMPT, PICTURE, PROMPT..., ending prompt, nothing else. When Zac says he changed something before, record it the same turn in the right spec and say so out loud. Related: [[feedback-answer-only-what-asked]].

**Delegation, said again 2026-11-29 ("this is not your job, why no delegate, we literally just talked about this"):** Jarvis never drafts or edits an AI video prompt itself, even a small tweak. Any prompt change goes to `ai-filmmaker` (new agents load next session; until then run via the ai-filmmaker agent type or general-purpose with the spec). Jarvis only routes, reviews and emails. See also [[feedback-operating-procedure]].
