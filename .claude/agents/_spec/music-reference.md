# WWD Music Reference

Working knowledge for the `music` bench. Update every job. Each entry: finding, source, date, how sure. Created 2026-10-26.

## House rules (from WWD/CLAUDE.md, Zac)
- Music is intro and outro only. No beds under the talk (locked 2026-10-17).
- Match the movie's tone. No comedy cues over heavy scenes.
- Owned library first: catalog `D:\WKP\data\assets\music-catalog.md` (built 2026-11-19, 5,450 audio files). Channel theme: `L:\Winter Wolfs Den review show\Audio\Main Channel Theme.mp3` (117.2 s).

## Suno: where things go (community guides, 2026-10-26, not official docs)
- **Style box:** genre, mood, instruments, vocal type, tempo as comma-separated descriptors.
  What the whole track should sound like goes here.
- **Lyrics box:** words and section tags. For an instrumental, use tags only (examples: [Intro], [Build], [Outro]) and no words, or stray "ghost" vocals can appear. Use Instrumental mode for true instrumentals.
- **Exclude Styles box:** keep to 1 to 3 closely related exclusions. Pair each with a positive replacement in the Style box, or the removed role sits empty. Exclusions are guidance, not a guarantee. Check that the positive prompt is not asking for what you exclude.
- **Order matters:** the first few words of the Style box carry more weight. Put the main genre or mood first.
- **BPM:** write it as a number. Skip vague praise words ("professional", "amazing").
- **Length of prompt:** sources conflict. 4 to 8 descriptors or under about 100 words is the common range. Test, do not trust one number.
- **Sliders:** Style Influence and Audio Influence control how tightly it follows. Use them in place of piling on adjectives.
- **Endings:** tags like [Outro], [Fade Out], [End] help it stop instead of running on.
- **Attempts:** expect several generations per good result (community data suggests around 5 or 6).
- **Artist names:** sources conflict on whether Suno allows or restricts them. Our rule: never prompt for a living artist or a named song, whatever Suno allows.
- **Versions change fast.** Sources named v5.5 and a v6 family. Check the interface in front of Zac before trusting a menu name.
Sources: learnprompting.org/blog/guide-suno, roo.beehiiv.com Suno guides, jackrighteous.com guides on where to put a prompt and negative prompting, suno.com/hub/how-to-make-a-song (the only official page found). Confidence: medium, mostly third-party.

## Suno rights (third-party summaries of Suno's terms, verify against suno.com before relying)
- Paid plan (Pro, Premier): commercial-use rights on output made while subscribed. Free (Basic): non-commercial. A later subscription does not reach back to older free-tier songs by default.
- Commercial rights are not copyright. Suno makes no warranty that copyright vests in output, and no indemnity.
- Content ID can still flag AI music. Keep proof: plan status, download records, creation dates.
- YouTube Partner Program rules apply separately (reused or repetitive content).
- Litigation is ongoing between labels and Suno (one label settled with a license deal, 2025-11-25). Watch it.
- **Zac's plan has lapsed (2026-10-26).** No Suno track is commercially clear until he renews.
Sources: terms.law/ai-output-rights/suno, suno.com/hub/copyright-free-music, dynamoi.com, jackrighteous.com monetization guide. Confidence: medium.

## Horror and dark-ambient scoring (starting notes, to be researched further)
- Not yet researched beyond generic Suno guides. First job: search dark ambient, horror score technique, and tension building, then fill this section with tested descriptors per mood (haunted, dread, body horror, carnival, sci-fi cold).
- Instrument and texture words to test: sustained cello, bowed piano, detuned music box, choir pads, granular swell, sub drone, glass harmonica, tape warble. Mark each "untested" until Zac auditions a result.

## Intro and outro craft (to research and fill)
- WWD review intro sting is 6 seconds or less (Zac 2026-11-19, the 12 s A Knight's Tale intro was way too long). Hook lands inside that. Outro resolves clean, no hard cut at the host's last word.

## Owned library notes (from file names, not heard)
- `bcc-031814-slow-and-somber-haunted-piano-notes-157.mp3`: haunted piano. Copied to `P:\WWD Kit\Clayface\Sounds\` 2026-10-26 as the Clayface pick.
- `bcc-031814-eerie-ghosts-175.mp3`, `jdi-0414-eb-min-sad-cinematic-piano.mp3`, `bbc-051117-Horror-Film-Opening.mp3`, `short-horror-sting-build-up_MyTehEEu.mp3`: candidates.
- Adobe pack: `P:\Sounds\Music\adobe\Ambient\Chamber_Strings_60BPM\`, `...\Choir_Emin_160BPM\`.

## Learning log
- 2026-10-26: reference created from three web searches. Next: horror scoring research, the YouTube Audio Library filters, and a first audit with ffprobe and ebur128 of every track in the owned library.

## ElevenLabs Music (official docs, fetched 2026-11-19)
- Model ids: music_v2_5 (newest), music_v2; music_v1 deprecated, removed 2027-01-31, and is still the API default, so set the model on purpose. Source: elevenlabs.io/docs/overview/capabilities/music and /docs/api-reference/music/compose. Official.
- Compose settings: prompt OR composition_plan; music_length_ms 3,000 to 600,000 (overview page says 3 s to 5 min, conflict); force_instrumental (prompt only); seed (not with a prompt); store_for_inpainting; output mp3 or WAV. Official.
- Prompting: state genre, mood, instruments, tempo as a number, key ("in A minor"), "instrumental only", narrate the arrangement in time order ("start with", "then", "bring in"), give a length. Source: /docs/overview/capabilities/music/best-practices. Official. Untested by us.
- Terms (eleven-music-model-specific-terms, dated 09 October 2026): no artist, song, album, label names or distinctive lyrics in prompts; Free plan no downloads and attribution required; Starter and up no attribution; commercial use online and offline allowed except film, TV, radio, studio games; no indemnity, user clears output. Official. Older Nov 2025 version reported stricter (search summary only, not opened).
- Connector tools (creative_get_model_guide, get_model_schema) were not exposed to the music subagent on 2026-11-19.

## Learning log (cont.)
- 2026-11-19: A Knight's Tale stomp and clap job. Original song tempo about 81 BPM (162 double time), key reported D major, D minor or E minor depending on tool. Our difference plan: 108 BPM, four-beat pattern with a late second stomp, G Dorian, horns and war drums. Prompts in reports\music-stomp-clap-prompt-2026-11-19.md. Owned rock-the-crowd.mp3 measured -7.4 LUFS, +1.1 dBTP: generated and library tracks run hot, always measure.

## Leveling job 2026-11-22 (sources retrieved today, tags per SOP-Agent-Leveling)
- CORRECTION (SOURCED, https://suno.com/terms, saved `data\assets\music-license-receipts\2026-11-22-leveling\suno-terms-of-service.txt`): Pro or Premier users get Output assigned, and commercial rights on a permitted Download "are perpetual and are not affected by ... the expiry, cancellation, downgrade or suspension of your subscription." So a lapsed plan blocks only NEW tracks. Tracks downloaded while on Pro or Premier stay commercial if proof of plan and date exists. The older line "Zac's plan lapsed so a Suno track is not clear" is true only for tracks made on Basic or after the lapse. Free tier: "personal and non-commercial purposes." Suno Help (edited 2026-09-04): "Music made 100% with AI would not qualify for copyright protection".
- Pixabay (SOURCED, WebFetch, https://pixabay.com/service/terms/): AI tracks must be labelled, "You must clearly label any Content which is AI-generated by selecting the "AI-generated" checkbox". On track pages the label appears as the tag "Ai Generated". Section 11: if a claim arises you "have to stop using the Content immediately, at your own expense." The summary page says "only the full Content License is legally binding."
- Content ID (SOURCED, https://support.google.com/youtube/answer/2797370): a match can "Blocks a video from being viewed", "Monetizes the video", or "Tracks the video's viewership statistics". YouTube Audio Library is the only source YouTube says won't be claimed (https://support.google.com/youtube/answer/3376882). The older line "Content ID can still flag AI music" is not in any retrieved page: PROPOSED.
- ElevenLabs Music Terms (SOURCED, https://elevenlabs.io/music-terms, 09 October 2026, the old model-specific-terms URL now redirects here): Creator "For Individual Use Only", not defined in the text. Section 1.5 rights stay with the plan at creation. Section 4.4 AI-disclosure duty is the user's.
- Adobe (SOURCED for SFX only, https://www.adobe.com/products/audition/free-sound-effects): "Audition's sound effects are always royalty-free". Music loops: UNPROVEN. Adobe EULA: NOT RETRIEVED (403).
- incompetech (SOURCED, FAQ): CC BY 4.0, credit "Licensed under Creative Commons: By Attribution 4.0", YouTube monetization allowed.
- Candidate free tracks checked today (page text, not heard): see `SOP\leveling\drills\music-drill-1.md`. AI-labelled Pixabay track found by keyword search: "Cinematic Horror Intro" (tag "Ai Generated"), rejected.
- Full brief: `memory\agents\briefs\music-craft-brief.md`.

- 2026-12-07: incompetech catalog is searchable at https://incompetech.com/music/royalty-free/pieces.json (official, 1,443 tracks: instruments, bpm, length, feel, isrc). Instruments field can omit percussion. Track pages render empty to WebFetch; filmmusic.io gave a TLS error. CC BY 4.0, YouTube monetization allowed with credit in description (faq.html). Content ID: add credit, then dispute (youtube-contentid.html). Tavern candidates, not heard: Midnight Tale (guitar, lute, 73), Suonatore di Liuto (lute, 70), Teller of the Tales (lute, guitar, 130). No lute or tavern track found by file name in the owned library.

## 2026-12-07 (Wolfie Awards job)
- LIVE streams (SOURCED, support.google.com/youtube/answer/3367684): a match can place a placeholder, interrupt or end the stream, even for licensed content unless the channel is allowlisted. For live shows use only own generated music or Adobe SFX; YouTube Audio Library is stated claim-free (live not mentioned). Keep incompetech (pre-registered in Content ID), Scott Buckley and Content ID registered Pixabay tracks off live air.
- Adobe SFX license IS on disk: P:\Sounds\Sound FX\Adobe\<category>\LICENSE.pdf (use, modify, distribute; no stand-alone distribution). The Adobe music loop folders have no such PDF.
- Receipts: data\assets\music-license-receipts\2026-12-07-award-show-webfetch.md
- Cue family built: P:\WWD Kit\Wolfie Awards 2026\Sounds\ (AWD-01 to 08, about -16 to -17.5 LUFS, not heard).

## 2026-12-08 (Wolfie Awards keep or replace)
- ElevenLabs Music Terms re-read (https://elevenlabs.io/music-terms, 09 October 2026): Creator online commercial use except film, TV, radio, studio games; 'For Individual Use Only'; output keeps the plan in force at creation; nothing on live streams. Pricing page: Creator 121,000 credits a month. CORRECTED 2026-12-09: the 'about 900 credits a minute' figure was WRONG; Zac read the app: 900 credits per 30 seconds (about 30 a second, about 1,800 a minute). Minimum billed length for very short cues not verified; trust the app number before Generate.
- YouTube Audio Library page (support.google.com/youtube/answer/3376882): not claimed by Content ID, monetizable; live streams not mentioned.
- YouTube Replace Song 'Create' generator: no own prompt, instrumental, reported as YouTube-only license (third party: mubert.com/blog/youtube-replace-song-ai-tracks-copyright-claims, ppc.land; official page not read). Not a source for a live-show theme.

## 2026-12-09 (Wolfie Awards music, five rounds)
- Rejected in order: A harp/celesta ('boring castle ball'), C/D rock and brass band ('90s corporate training video'), E/F synth hype ('80s, not an award show'). Zac's choice: modern superhero movie trailer score (G bright, H dark). Lesson: ask which real-world sound fits before writing; words like hype, synth stab, arcade, stomp-and-clap pull to 80s; 'upbeat, uplifting' pull to corporate; harp, strings, celesta pull to gala.
- ElevenLabs Music bills a 30 s minimum, 900 credits per generation (Zac read the app). Prompts for fixed-length takes must say where hits and the clean ending fall.

## 2026-12-10 (ElevenLabs Pro vs Creator, retrieved 2026-12-10, WebFetch summaries of official pages)
- Tiers in order (https://elevenlabs.io/pricing, VERIFIED): Free $0 10k credits; Starter $6/mo 30k; Creator $22/mo 121k; Pro $99/mo 600k; Scale $299/mo 1.8M; Business $990/mo 6M; Enterprise custom. Pro is directly above Creator. Pro line: "600k creditsper month", "192kbps quality audio", "Everything in Creator, plus". Prices carry no date: confirm at checkout.
- Music credit cost (pricing FAQ, VERIFIED text): "Eleven Music uses about 900 per minute, and the exact cost varies by plan and is shown before you generate." CONFLICT: Zac read the app 12-09 as 900 credits per 30 s generation (about 1,800 a minute). Trust the app number. No per-plan rate stated on the page.
- Music Terms (https://elevenlabs.io/music-terms, "Last updated: 09 October 2026", VERIFIED, unchanged since last read): Exhibit A eligibility row says "For Individual Use Only" for Free, Starter, Creator AND Pro (not defined anywhere). Scale: fewer than 10 employees; Business: fewer than 50. So the upgrade to Pro does NOT remove the label; only Scale and up change the wording (and those are entity-size limits, not an Individual Use label).
- Media Rights, Free through Business: "All online and offline commercial use permitted, except film, TV, radio, and Studio Games." Enterprise Music: no exclusions; Enterprise Music Lite keeps them. Sec 4.8(d) Media Rights = "the right to use Output in any digital or non-digital media". The word "broadcast" is not used.
- Exhibit A Creator vs Pro (summary, my wording): generation 62 vs 304 min a month; download 250 vs 500 min; streaming distribution permitted on both; attribution not required on both (Free requires it); high-quality download: Creator no, Pro yes; API yes both; concurrency 2 both; Model Resale and Music Library creation prohibited on both.
- NOT in the page: YouTube, live streams, monetization of a channel (only game monetization definitions), Content ID or claims, indemnity, and any definition of Individual Use. Live-use question stays OPEN (Zac's support ticket). A fetch tool summarizes the page, so exact table text was paraphrased: treat the row values as read, not verbatim.
