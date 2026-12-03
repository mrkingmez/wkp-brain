# Ian trailer music: internal notes (music agent, 2026-11-30)

Tool: ElevenLabs Music only (Zac 2026-11-30). Suno removed from the sheet. Nothing generated, no credits spent, nothing heard.

## License answer (retrieved 2026-11-30)
Source: https://elevenlabs.io/music-terms (Exhibit A, Music Commercial Rights Table) and https://elevenlabs.io/terms-of-use (Section 1(c), 4(a)).
- Creator and Pro plans: eligibility labeled "For Individual Use Only", media rights "All online and offline commercial use permitted, except film, TV, radio, and Studio Games", attribution not required. Free tier: same media rights but attribution required and no downloads. Starter: same, no attribution, no streaming distribution.
- "Individual Use" is an eligibility label for who holds the plan (one person, not a company). It sits next to the commercial rights, it does not remove them. Terms of Use 4(a): the user retains rights in Output.
- So a track made on Zac's paid plan may be used commercially online, which covers a trailer posted on TikTok, YouTube and Facebook. Open points the terms do not answer: (1) the page never names social media or YouTube, only "online" use; (2) "except film, TV" could be read to reach a trailer, treat a social-only book trailer as online use, and do not send it to a theater or broadcast; (3) the track is made on Zac's account and Ian posts it, the terms do not address a third party posting, so Zac should give Ian the track as part of the trailer file, not as a standalone music file; (4) Content ID is not mentioned; (5) Section 4.5 attribution wording ("Created in collaboration with ElevenLabs") is required only on Free.
- Make the track while the plan is active. Keep proof of plan and creation date (receipt, the generation page). Prohibited prompts: no artist, song, album or label names (none used).
- Zac's call: whether the "Individual Use" wording is a risk he accepts for a free favor. Pixabay fallback stays on the sheet.

## Prompt guidance used
- https://elevenlabs.io/docs/overview/capabilities/music/best-practices (official): genre, mood, instruments, tempo, era; BPM and key cues; "instrumental only"; length stated; timing cues; narrate in order with "start with", "then"; "mark silences explicitly, since otherwise the model fills them".
- https://elevenlabs.io/docs/eleven-api/guides/how-to/music/composition-plans.md (official, music_v2_5): chunks, 3 to 120 s each, up to 30 chunks, total 3 s to 10 min, up to 50 positive and 50 negative styles per chunk, context_adherence low/medium/high, first chunk sets tone, use negative styles liberally, text prompt and plan are exclusive. No guidance on hard stops: the sheet's silence section is UNTESTED, this is why a 3 s silence chunk (the minimum) and a Premiere cut fallback are on the sheet.
- https://elevenlabs.io/docs/overview/capabilities/music: 3 s to 5 min overall length. music_v1 is removed 2027-01-31 (use v2_5).
- A composition-plan page returned 403 on the main docs URL, the .md copy worked.
- Sheet chunk times shifted about 1 to 2 s from Draft 3.3 (silence 29 to 32, chord at 46) because every chunk must be 3 s or longer. Slide in Premiere.
- Not verified: how ElevenLabs reads in-prompt timestamps in practice, whether the model leaves true silence, whether a 14 s ring-out stays clean. Needs a test take.
