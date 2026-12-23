# Doomsday review intro: internal notes (ai-filmmaker, 2026-12-22)

Not for Zac. Final section for the run sheet: `D:\WKP\scratch\doomsday-intro\intro-section.md`. Hit times: `scratch\doomsday-intro\beat-times.md`. Length changed from 8 s to 10 s on Zac's word the same day (up to 10 allowed), which overrides the 6 s review intro lock for this video only. No docx or txt per prompt made (coordinator change of delivery).

## Decision: ONE route
Text-free green-magic plate from one text-free start frame, lettering added in the edit. Why: our own evidence. A logo or lettering in a start frame was shown for about a second, then the model cut away and redrew it with wrong spacing and shapes (LESSONS F3, 2 of 2 clips, PROVEN). STANDARD R14 says never trust a model with lettering. Third-party text guidance (Veo3Gen vendor blog, COMMUNITY) says legible text needs locked or slow camera and long holds, and we need a push in plus energy blasts. Backup (one line): lettered keyframe stills from graphic-design, then image to video between them; weaker because the model redraws letters in motion (F3).
Open risk: the SPOILERS "conjured" look is made in Premiere or After Effects (fade up from green sparkle and blur), so it needs someone to build the lettering layer. Suggest motion-graphics builds it as a transparent layer on the hit times; Zac drops it on top.

## Research and sources
Poster colors: sampled in Python (Pillow) from `L:\...\Avengers Doomsday (2026)\USE\000 - poster.png` (one-sheet, TMDb source bh2OuKvq19jBHsloUVCfPSZZw81, tagged "official-style one-sheet"). Quantized smoke and shadow greens #04070C, #0D1B17, #1D3524, #39482F, #51643F, #747E4B, #929D70; strongest glow greens #1E9636 to #36BA42 (used #2AAE36); title silver #727E7E to #A2AEAE (used #A2AEAE); gold trim #A28A42 to #C6A25A (used #BA964E). Only this one poster was viewed as an image. Other posters (first teaser logo, D23 stained glass, Comic-Con green smoke, Shanghai Expo logo variants) known only from text reports (comicbookmovie.com, thedirect.com, bleedingcool.com, search snippets), COMMUNITY/press level. All describe green as the campaign color, tied to Doom.
Doom power set and source of each:
- Film (Slashfilm "Doctor Doom's Powers And Abilities In Avengers: Doomsday, Explained", spoiler article, read 2026-12-22): sorcery with green-black energy and a green glow, power siphoning, near-invulnerable armor, magnetic resistance with green electrical arcs, magic shielding, engineering. Used: green-black energy, green arcs, force dome, blast.
- Comics (Marvel.com Doctor Doom page via search snippet only; the page itself returned HTTP 403): titanium armor, force field generator, concussive blasts from the gauntlets, flight, plus sorcery (secondary sources). Used: gauntlet blast, force dome.
- Marketing: runes in the title logo and a green stained glass window (press reports, not seen as images). Runes NOT used in the plate, models garble glyphs.
Firefly model and credits:
- Kling 4.0: 3 to 30 s, first frame sentence `Use @Image1 as the first frame`, ask for a single shot in the first sentence (STANDARD K1, maker doc read 2026-11-22). 600 credits for 10 s read by Zac at the Generate button 2026-11-25. Not re-read today.
- Veo 3.1: 4, 6, 8 s only (G3), 400 credits for 8 s 1080p (Zac, 2026-11-25). Adobe help page snippet (partner model rates, Dec 2025) lists Veo 3.1 at 50 credits per second and Veo 3.1 Fast at 10 per second at 720p; Adobe page itself returned 403, rates change by version.
- Kling 4.0 credit rate on an Adobe page and Seedance rate: NOT retrieved.
- Zac 12-17: 4,000 credits arrive 12-20 and 7,000 on 12-25. Balance today not known. Exact cost and Zac's yes before any spend (TASKS row "AI video credits").

## Not verified
- Whether Kling 4.0 keeps a single shot on the Firefly panel (multi-shot toggle on 3.0 panel seen; 4.0 panel not checked), and whether it honors scene time ranges to the half second.
- Whether the Nano Banana still shows the arm on the viewer's right, a black void under the hood and no accidental runes. Poster-lookalike risk: low-angle hooded green figure with gold trim could read close to the poster, checker asked to look at design originality; Zac eyeballs the four variations.
- Commercial safety of partner models (Kling, Nano Banana) NOT VERIFIED.
- Ready for the real poster look: the film's Doom wears a mask; this figure has a black void face by design (no likeness).
- Full 8 s version was dropped when Zac allowed 10 s; no Veo 3.1 prompt written (fallback only, same start frame, prompt would need an 8 s rewrite).

## Checker result (ai-video-prompt-checker, 2026-12-22)
First pass: fix list of 6 (second hand not in the still, too many events in scene 2, table vs prompt mismatches, credit numbers, partner-model line, hex codes in the still prompt). All six applied in the final section (wisps now rise from the raised gauntlet, dome replaces ring plus draw-in, table relabeled as targets, hex words replaced by color words in the still, hex table kept for the edit). Credit numbers kept in the section only because the coordinator ordered cost on it; both are Zac's 2026-11-25 readings. Partner models (Nano Banana, Kling 4.0, Veo 3.1): commercial safety NOT VERIFIED, relevant because the review is monetized. Not rechecked by the checker after the fixes (lint PASS still, WARN clip length only). Checker did not see the poster: Zac eyeballs the picked still against it. Check in the edit: the push in may lift the figure into the center band by 10 s; lettering legibility over the 2.0 s flare.
