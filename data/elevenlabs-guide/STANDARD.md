# ElevenLabs working standard (voices, TTS models, v3 tags, scripts)

Built 2026-12-01 by music-researcher on Zac's order (angry: "learn the software we use"). Read before ordering or writing ANY ElevenLabs voice prompt, settings sheet or TTS script. Nothing was generated, no credits spent.

Tags: MAKER-DOCUMENTED (ElevenLabs docs or help center, retrieved 2026-12-01), COMMUNITY (third party), UNTESTED (inference or not retrieved, test before relying). Dated "ElevenLabs docs" pages carry no page date except the use policy (updated 09 Oct 2026). Re-test every few weeks, the docs say model behavior shifts.

## 0. The five-line summary

1. Settings sheets must name the model first. Controls differ per model, never write a control the model does not show.
2. Eleven v3 shows NO Speed, NO Similarity, NO Speaker Boost. Eleven v4 shows only Stability and Similarity (no Style, no Speed).
3. Voice Design: describe language and dialect first, then gender, age, quality, persona, timbre, pacing. Description 20 to 1,000 characters, preview text 100 to 1,000.
4. v3 and v4 do not support `<break>` tags. Pauses come from tags, ellipses and line breaks.
5. Write the script WITH its performance tags and punctuation from the first draft. Zac must never hand-add tags.

## 1. Models and exact controls

| Model (id) | Char limit per request | Languages | Web credit cost | Controls shown |
|---|---|---|---|---|
| Eleven v4 (`eleven_v4`) | 100,000 | 90+ | 1 per character, excluding multipliers (help center) | Stability, Similarity. Clone Strength only on a Professional Voice Clone. NO Style, NO Speed, no SSML |
| Eleven v4 Turbo (`eleven_v4_turbo`) | not listed | 90+ | not listed | Stability, Similarity (both variants). Built for real-time agents |
| Eleven v3 (`eleven_v3`) | 5,000 | 70+ | 1 per character on the website (help center) | Stability. NOT available: Speed, Similarity, Speaker Boost. No SSML break. Style: page does not say, treat as not shown |
| Multilingual v2 (`eleven_multilingual_v2`) | 10,000 | 29 | 1 per character (help center) | Speed, Stability, Similarity, Style Exaggeration, Speaker Boost. Break tags work. "Most stable on long-form" |
| Flash v2.5 (`eleven_flash_v2_5`) | 40,000 | 32 | help center says 1 per character; a search summary said 0.5. CONFLICT, see below | same family as Multilingual v2. Text normalization OFF by default. Phoneme tags only on `eleven_flash_v2` |
| Turbo v2.5 | n/a | 32 | same as Flash | Deprecated, use Flash v2.5 |

Sources (all MAKER-DOCUMENTED unless marked):
- Char limits and languages: https://elevenlabs.io/docs/overview/models and https://elevenlabs.io/docs/overview/capabilities/text-to-speech (retrieved 2026-12-01, both agree).
- Credits: https://elevenlabs.io/docs/help-center/technical/what-models-do-you-offer-and-what-is-the-difference-between-them and https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-much-does-it-cost-to-generate-using-eleven-v3-alpha.md ("1 credit per character on the website", API is discounted, see elevenlabs.io/pricing/api, not read here).
- CONFLICT: a web-search summary quoted Flash v2.5 and Turbo as 0.5 credit per character and Multilingual v2 as 1. The model help page fetched directly states 1 per character for all web-app models "excluding credit multipliers". Per rule, not averaged. Treat Flash as "0.5 or 1, confirm in the app's character counter before generating". The app's character count box shows the deduction (Voice Design page says so). Third parties claiming a 2x multiplier on Multilingual v2 conflict with the help center (COMMUNITY, not used).
- Controls: https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech (Speed, Similarity, Speaker Boost "not available for the Eleven v3 model") and https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/what-is-eleven-v4.md (v4 has Stability and Similarity only, no Style, no Speed, no SSML).
- Speed range where it exists: default 1.0, min 0.7, max 1.2, "extreme values may affect quality" (https://elevenlabs.io/docs/best-practices/prompting/controls).
- Style Exaggeration: amplifies speaker style, uses more compute, can make output slightly less stable, docs say keep it at 0 (playground page). Speaker Boost: small latency cost, effect "generally subtle".
- Common starting values quoted by a search summary of the docs: stability about 50, similarity about 75, style 0. Treat as UNTESTED starting points, not rules.

### v3 Stability modes
The v3 Stability control is a three-position control, not a number. MAKER-DOCUMENTED (the v3 prompting page, seen through a search-result summary on 2026-12-01; the page itself was not directly retrievable, the host `cdntest.elevenlabs.io` failed and the live `/best-practices/prompting/eleven-v3` page no longer lists them):
- Creative: more emotional and expressive, prone to hallucinations (may add or alter words).
- Natural: closest to the original voice recording, balanced and neutral.
- Robust: highly stable and consistent, less responsive to direction prompts (tags).
- For maximum expressiveness with audio tags use Creative or Natural.
- COMMUNITY (Runware guide): if an `[excited]` tag still sounds flat, drop stability to 0.3 to 0.5. That is a numeric slider on the API, not a v3 UI mode. UNTESTED on Zac's app.
- ElevenLabs now recommends v4 over v3, and says v4 prompting techniques also apply to v3. The v4 pages do NOT define named modes, only a continuous Stability slider. Reading the actual panel on first use is the final authority: screenshot or read it, then write the sheet.

### Which model for what (UNTESTED recommendation, derived from the docs)
- Dramatic character performance with tags: v4 (flagship, best tag following) or v3. For Professional Voice Clones and Voice Library voices the docs recommend v4 (PVCs "not fully optimized" for v3).
- Long steady narration: Multilingual v2 (docs: most stable on long-form), has Speed and break tags.
- Fast or cheap or real-time: Flash v2.5 or v4 Turbo.

## 2. Voice Design

Page: https://elevenlabs.io/docs/eleven-creative/voices/voice-design.md (MAKER-DOCUMENTED, retrieved 2026-12-01). Status on the help page: "experimental".

### Limits and flow
- Voice description: 20 to 1,000 characters, required (docs overview page, and the Voice Design guide). The API reference itself states no limit.
- Preview text: 100 to 1,000 characters, optional. Longer previews (a full sentence or short paragraph) give more stable, more expressive results. Preview text must match the voice, a contradictory line gives inconsistent results. Auto-generate text includes fitting audio tags.
- One click generates THREE previews. Credits are charged once for the preview text, not per sample. The "Text to preview" box shows the character count to be deducted. Save one, saving uses one voice slot.
- Controls: Loudness (API range -1 to 1, default 0.5, 0 is about -24 LUFS) and Guidance scale (API default 5). Higher guidance follows the prompt strictly (use for accent or tone accuracy) but can lower quality if the prompt is very niche or sound robotic at very high values. Lower is more creative, less accurate. Longer, more detailed prompts go with lower guidance (API doc).
- API extras: `seed` (same seed and inputs give the same voice), `quality`, `should_enhance` (AI expands the description), `reference_audio_base64` and `prompt_strength` (only with `eleven_ttv_v3`). Models: `eleven_multilingual_ttv_v2` (default) and `eleven_ttv_v3`. Source: https://elevenlabs.io/docs/api-reference/text-to-voice/design.md.
- Voices made here work on v4 and earlier including v3. On v4 they "may be less performative" than on earlier models, so for a dramatic character try the v3 designer.
- Designed voices cannot be shared to the Voice Library (help center via search summary, MAKER-DOCUMENTED but snippet only).

### Prompt structure (MAKER-DOCUMENTED, the recommended order)
1. Language and dialect (first sentence, prevents drift).
2. Gender and age.
3. Quality level.
4. Persona and emotions.
5. One or two sentences on timbre, pacing, delivery.

### The attributes that matter
- Age: "old man", "in their 20s", "Female, 35-40".
- Gender: describe the SOUND ("soft and mid-pitched"), not only the identity.
- Tone and timbre (pitch, resonance, texture): smooth, rich, gravelly, raspy, airy, breathy, tinny, metallic. Pitch: low-pitched, high-pitched, normal pitch.
- Pacing: "deliberate and measured", "staccato", "erratic pacing with abrupt pauses". Say where and why if it shifts.
- Audio quality tiers: Ok, Good, Very good, Excellent, Studio, Broadcast, or "studio-quality recording". Quality phrases can reduce accuracy for very niche voices.
- Character and profession: pirate, ogre, farmer, therapist, TV announcer. Emotion words: energetic, sarcastic, dry, reassuring.

### Accents (MAKER-DOCUMENTED)
- Be specific, never "foreign" or "exotic".
- Use "thick" rather than "strong", "thick" often works better.
- Combine accent with tone, age or pacing for control. For fantasy voices reference a real accent ("an elf with a proper thick British accent").
- Do not write "accent" when you mean intonation or emphasis, it triggers dialect shifts, describe the delivery pattern instead.
- Examples from the docs: "a young woman with a slight Southern drawl", "a cheerful woman speaking with a crisp British accent".
- Avoid FX words: reverb, echo, phone, tape (they hurt quality).

### Non-native speakers (failure 2)
The docs have no field for "learned English as an adult". "Native English" is a claim of fluency and dialect that contradicts such a character. Write the accent and rhythm directly: "English as a second language, [region] accent, careful deliberate pacing, slightly formal word stress". Name the accent by a real region (UNTESTED combination, the docs only document accent plus pacing plus age). Do not write "Native" anywhere for these characters. In the script use the `[X accent]` tag or spelling cues, see section 5.

### Safety filter (failure 3)
- The Design API documents NO moderation field and no error code for it (only 409 and 422). The Voice Design guide and help center list no content rules. So the exact trigger of a "potentially doesn't follow our safety guidelines" block is NOT PUBLISHED.
- Policy that could apply (MAKER-DOCUMENTED, Prohibited Use Policy, updated 09 Oct 2026, https://elevenlabs.io/use-policy): impersonating or synthesizing the voice, identity or likeness of a living individual without consent (and deceased where harm is likely); infringing IP "including by using copyrighted material, trademarks, or a person's voice or likeness without authorization" (Section 9); threats and harassment; glorifying serious violence or those responsible; hateful attacks; minors; political candidates. "No-go voices" is a separate safeguard that blocks clones approximating prominent public figures (help center).
- A third-party wrapper (Picsart) exposes a content-moderation toggle defaulting to true (COMMUNITY, wrapper layer only).
- A fal.ai example prompt for "a scary old and haggard witch who is sneaky and menacing" exists (COMMUNITY), so "menace" alone is not proof of a block. UNTESTED.
- Working hypothesis, UNTESTED: trademarked or copyrighted names ("Latveria", "Doctor Doom", a character or actor's name) plus power words (tyrant, dictator, conqueror, menace, "rules by fear") together read as impersonation of a protected character or glorified violence. Fix by describing only the sound, never the franchise, and keeping the description to voice attributes.
- Safe prompt rules: no franchise, place, character or actor names; no real person or "sounds like"; use generic roles ("a monarch of a fictional northern country" becomes "a regal older man"); describe voice, not deeds; avoid violence words and words that glorify or threaten; keep it to timbre, age, accent, pace. If blocked, remove names first, then power words one at a time, one change per retry (a retry that fails still costs nothing documented, but the connector warns never repeat a generation call blindly).
- If it still fails, use the alternative below.

### The Voice Library alternative
10,000+ community voices, preview before adding, add to your collection (https://elevenlabs.io/docs/overview/capabilities/voices). Voice Library voices are not available via the API to free-tier users. Docs recommend v4 for Library voices. Use it when Design is blocked or when a voice must be consistent across many scenes.
Also the docs say Professional Voice Clones are the highest quality and consistency. Cloning a person needs that person's explicit consent (Prohibited Use Policy), no cloning of anyone under 18.

## 3. Audio tags

Docs: "wrap a short instruction in square brackets" at the point the delivery should change. Both v3 and v4 support tags. Experimental ones vary per voice. Tags can be read aloud as a sound if they sound like a cue, so describe the voice quality too ("[low, gravelly voice]"). Match tags to the voice (a serious voice may not take `[giggles]`).

### Documented lists
- v3 and v4 prompting page, "voice-related" (MAKER-DOCUMENTED, https://elevenlabs.io/docs/best-practices/prompting/eleven-v3 and overview best-practices): `[laughs]`, `[laughs harder]`, `[starts laughing]`, `[wheezing]`, `[whispers]`, `[sighs]`, `[exhales]`, `[sarcastic]`, `[curious]`, `[excited]`, `[crying]`, `[snorts]`, `[mischievously]`.
- Sound effects: `[gunshot]`, `[applause]`, `[clapping]`, `[explosion]`, `[swallows]`, `[gulps]`.
- Experimental: `[strong X accent]` (replace X), `[sings]`, `[woo]`, `[fart]`.
- v3 launch blog (MAKER-DOCUMENTED, https://elevenlabs.io/blog/v3-audiotags, alpha-era):
  - Emotions: `[sad]`, `[angry]`, `[happily]`, `[sorrowful]`, `[excited]`, `[worried]`, `[awe]`, `[booming]`, `[big laugh]`, `[tired]`, `[upset]`, `[sarcastically]`, `[cheeky]`, `[dismissive]`.
  - Delivery and pacing: `[whispers]`, `[shouts]`, `[shouting]`, `[softly]`, `[quietly]`, `[pause]`, `[rushed]`, `[drawn out]`, `[slowly]`, `[cautiously]`, `[panicking]`.
  - Non-verbal: `[laughs]`, `[chuckles]`, `[sighs]`, `[sighing]`, `[gasps]`, `[clears throat]`, `[coughing]`.
  - Multi-speaker: `[interrupting]`, `[jumping in]`, `[overlapping]`, `[beginning to speak]`.
  - Accents and voices: `[French accent]`, `[british accent]`, `[australian accent]`, `[pirate voice]`.
- v4 page examples: `[whispering]`, `[shouting]`, `[laughing]`, `[sigh]`, `[giggle]`, `[soft chuckle]`. It says tag following "is not yet fully reliable and is still improving".
- Tags Zac typed by hand that are NOT on any documented list: `[sharp exhale]`, `[voice breaking]`. They are plausible free-form instructions and the docs do not ban free-form ones, but treat them as UNTESTED. Documented near-equivalents: `[exhales]`, `[sighs]`, `[crying]`, `[sorrowful]`, `[whispers]`, `[pause]`. `[pause]` IS documented (v3 blog list).
- The UI "Enhance" button adds tags by LLM and must not change your words. Use it as a draft pass, never trust it for a dramatic read (UNTESTED quality).

### Placing tags
- Immediately BEFORE the words they change, or immediately after. Mid-sentence is fine: "I guess you're right. [sighs] It's just..." (MAKER-DOCUMENTED).
- Combine tags for a layered delivery in one line (blog). Keep to one or two per beat, stacking more is UNTESTED and may be read aloud.
- Do not put emotional guidance as plain text, the model may speak it aloud (best-practices page).
- Use tags that the voice can do. Deliveries inside the voice's training data are easier. Outside it results are less reliable.

## 4. Pauses, punctuation, emphasis

- v3 and v4: NO `<break time="x.xs" />`. Use `[pause]`, ellipses, dashes, line breaks and sentence structure.
- Ellipses add pauses and weight. Dashes `-` and `--` and ellipses suggest short pauses but are "less consistent". A line break gives a longer beat (blog). Commas make breathing patterns. ALL CAPS on a word adds emphasis. Full stops and exclamation marks build emotion.
- Multilingual v2 and Flash: `<break time="1.5s" />` up to 3 seconds. Too many in one generation can cause instability, speed changes or artifacts.
- Pace comes from the voice's training audio and a narrative style of writing. Speed slider 0.7 to 1.2 only where shown (not v3, not v4).
- Numbers, dates, currency, units, URLs: normalization is on by default but can fail (Flash v2.5 misread "$1,000,000" where Multilingual v2 did not). Spell them out in words, expand "Dr." to "Doctor", state date format.
- Pronunciation: respelling and alternate spellings work (docs). IPA works in v4 wrapped in slashes. Phoneme tags only on `eleven_flash_v2`. Pronunciation dictionaries (TXT or PLS, case-sensitive, first match only) work in Studio and Dubbing Studio. Alias tags replace a word.
- Generate more than once and pick the best (docs). For complex audio generate segments separately and layer in the editor.

## 5. Accent by spelling and by tag

- MAKER-DOCUMENTED: `[strong X accent]`, `[French accent]`, `[british accent]`, `[australian accent]`, `[pirate voice]` tags. Experimental, results vary by voice. Written text and the designed voice carry most of the accent.
- The model reads spelled text. Respelling for sound ("zis" for "this") is COMMUNITY practice and UNTESTED here, it also hurts readability and can break normalization. Safer: pick the accent in Voice Design, keep the script in standard spelling, add a tag on the first line of each scene, respell only one or two signature words and pronunciation-dictionary the rest.
- Never write "accent" for a delivery pattern in a Voice Design prompt, see section 2.

## 6. How to write a script that sounds human (TTS)

Sources: ElevenLabs prompting pages (MAKER-DOCUMENTED) plus common practice (UNTESTED where noted).
1. Write for the ear: short sentences, contractions, one thought per line. Vary length so the rhythm is not even.
2. Put the performance IN the script on the first draft: a tag at every change of emotion or physical state, an ellipsis where the character hesitates, a dash where they cut off, a line break for a long beat. A flat script with tags added later is failure 4.
3. Scriptwriting style: "write in a scriptwriting style to guide tone and pacing" (docs). Use clear emotional context in the words themselves, explicit tags are more predictable than implied emotion.
4. Mark emphasis with CAPS on one word per phrase at most.
5. Each tag must fit the voice. Do not give a calm voice shouted tags.
6. v3 limit 5,000 characters per generation, so split by scene or beat, and keep one character per generation unless using the dialogue endpoint (Speaker labels with a distinct voice each).
7. Prefer tags the docs list. Test one line of any custom tag before the full script.
8. Write numbers and names as spoken. Respell hard names once, test, then dictionary them.
9. Remove stage directions that are not tags. Plain "(he whispers)" text may be spoken.
10. Always do a one-line audition read of the riskiest tag and the accent tag before the full batch. Budget credits: one character is one credit on the web app, so a 600-character line costs about 600 credits per take.

## 7. Settings-sheet template (what a sheet may say)

- Header: model name, then the controls that model shows (copy from the table in section 1).
- v3 sheet: Stability mode (Creative or Natural for tag-heavy reads, Robust only for steady narration). Nothing else. Never list Speed, Similarity, Style or Speaker Boost.
- v4 sheet: Stability and Similarity only.
- Multilingual v2 sheet: Speed, Stability, Similarity, Style (keep 0), Speaker Boost.
- If the sheet was not checked against the app panel, the internal notes must say so. Zac-facing sheets carry no "not verified" lines, so verify first.

## 8. Not retrieved, still open

- API and plan credit multipliers (elevenlabs.io/pricing/api, not read).
- Exact v3 Stability mode text on a live maker page (only through a search summary of the page).
- The v4 "Prompting Eleven v4" page tag section was reached only through the v3 and overview pages above.
- The exact trigger of the Voice Design safety block. Needs a test, one change per try, logged.
- Whether `[sharp exhale]` and `[voice breaking]` work as free-form tags.
- Any rule on credits spent by a blocked Voice Design prompt.
