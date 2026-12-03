# Doom ElevenLabs voice: internal notes (2026-12-01, wwd-vfx)

No generation, no credits, docs read only. Each source read 2026-12-01.

## Sources (URL, read date, what it gave)
1. https://elevenlabs.io/docs/eleven-creative/voices/voice-design.md (2026-12-01): prompt template (Native language, gender and age, quality, persona 2 to 5 words, emotion 2 to 3 adjectives, timbre pacing delivery), core attributes, accent advice ("thick" more consistent than "strong", name the accent precisely, use real accents as inspiration for fictional), audio quality terms, guidance scale (examples 20 to 40 percent), preview text should be a full sentence, v3 voices support audio tags, v4 voices may be less performative.
2. https://elevenlabs.io/docs/overview/capabilities/voices (2026-12-01): description 20 to 1000 chars, preview text 100 to 1000 chars, 3 previews, v4 recommended, v3 also supported.
3. https://elevenlabs.io/docs/creative-platform/playground/text-to-speech (2026-12-01): voice settings table. Speed 0.7 to 1.2 default 1.0, not on v3. Stability about 50 start. Similarity about 75, not on v3. Style keep at 0. Speaker boost not on v3. v4 has Stability and Similarity only. Audio tags on v4, v4 Turbo, v3. v3 and v4 no SSML break tags.
4. https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices (2026-12-01): v4 recommended, v3 no break tags, speed range, tags carry over from v4 to v3.
5. https://elevenlabs.io/docs/best-practices/prompting/eleven-v4 (2026-12-01): tag examples ([whispers], [sarcastic], vocal-quality tags like [low, gravelly voice] less likely misread), ellipses for pauses, caps for emphasis, [strong X accent] is experimental, tags work best when delivery exists in the voice's training data. No menace guidance, no v4 stability guidance, no text length tips.
6. Web search summaries (2026-12-01) for API defaults: stability 0.5, similarity 0.75, style 0, speaker boost on. Third party v4 vs v3 comparison (wavespeed.ai) only seen as a search snippet, not used for any value.

## Labels
- DOCUMENTED: prompt template and attributes, guidance scale examples 20 to 40, stability about 50 start, similarity about 75, style 0, speed range 0.7 to 1.2, v3 lacks speed, similarity, speaker boost, tags supported on v4 and v3, no break tags on v3 and v4.
- START HERE (my choice, no doc value): stability 55, speed 0.9, speaker boost on, guidance scale 30, all adjust steps in the "if wrong" column, the specific tag wording ([cold, contemptuous], [slow, measured], [calm fury], [menacing]). The v4 doc lists only example tags, not these. Tags like [menacing] are untested on any voice.
- NOT CONFIRMED: Multilingual v2 audio tag support (no doc found), Multilingual v2 per-model setting list, Creative/Natural/Robust stability modes (not in any page read), whether the Latverian prompt produces the accent (needs a Voice Design run, which spends credits).
- Mismatch: the order named v3 vs Multilingual v2. Docs now recommend v4 and say so, so the sheet leads with v4 and keeps v3 as second.
- Tag line "[pause]" is not a supported tag, only said not supported. Respell tip for Latveria is my suggestion, untested.
- Voice Design prompt length is about 470 characters, inside the 20 to 1000 limit.
- Test lines copied verbatim from Doom-Expose-Script-C-Doom-Narrates.md Section 2 and Section 5 as read 2026-12-01 (script-room is editing it).
- Cost: Voice Design charges for preview text characters once per three previews, Test Line 1 about 230 characters. Credit amount NOT RETRIEVED. Offer a cheap test first: run only the Voice Design preview with Test Line 1.
- WebFetch of elevenlabs.io/docs/capabilities/voice-design returned 403, other URL forms worked.
