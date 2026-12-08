# Doom Expose Upload Package: internal notes (not for Zac's docx)

Built 2026-12-05 by wwd-director on Zac's order ("need a full upload package for this one"). This overrides the 2026-12-02 lock that packages wait for the finished edit; the export does not exist yet, so chapters and Shorts are pre-export and must be re-keyed.

## Sources and timing
- Voice words and times: `scratch\doom-sync\segs.json` with part offsets 6.0 s + part durations (204.75, 140.43, 145.32, 87.48); "My name is Victor" lands at 39.86 s, matching the sync CSV (put_it_at is M:SS:FF at 24 fps) and the voice-timed picture track (`EXPOSE\Doom\export\Doom Expose Picture Track voice-timed - Timing List.csv`, 91 stops, 588.9 s). The 6 s sting is already inside it. Voice ends 9:43.22, end card 9:42.9 to 9:48.9.
- Chapter times are floor of the first word of each topic, 14 entries, all at least 10 s apart (script check). Short timecodes from the same word list.
- Track contents (counted by script): 75 pictures all different, 11 clips 75.8 s (budget in rights note: about 20 clips, 140 s, so well inside; none of the eight flagged clips used), 4 cards, 1 sting. Only the Downey photo (picture 57) needs a CC credit; Kebbell and the Latveria flag are not on the track.

## Gates run
- devils-advocate: all five Shorts GO WITH CHANGES (`scratch\doom-pkg2\devils-advocate.md`). Changes applied by script-room: Short on Doombots rebuilt as a double (two cuts), Strange ends on "I kept it.", Valeria loses the "girl I left behind" sentence and the issue is captioned vol 3 #54 (2002), Reed opens on "The power of the Beyonders", Thanos opens "Doom applies one rule" with an end card question and posts second. Hostile read of the faceless AI-voice Marvel Shorts format is in that file; mitigations (owned frame, 2 s silent end card, non-affiliation label, AI box, comic stills only, cap of five) are in package Section 8.
- script-room wrote all copy (its copywriting and social desks could not be called, no Agent tool in that run); marketing-director judgment pass 9 edits (log at the bottom of `scratch\doom-pkg2\copy.md`). graphic-design wrote four 16:9 social prompts (`scratch\doom-pkg2\firefly-social.md`), confirmed the three thumbnail prompts (PASS, one wording fix, build order appended to the Thumbnail Concepts file). Nothing generated, no credits.
- slop_check on copy.md and the package md: exit 0 (mechanical pass only). Em dash count 0. Backend tags 484 characters (len()). Description 4,984 characters (cap 5,000). Hashtags exactly 5 in the description. Titles under 70. No "I am Doom", no Den plug, no Matt-OK line anywhere (grep).
- No fact-research pass on this package: copy is limited to facts spoken in the script, which had three fact checks (d05, d06, the DA notes).
- qa-director not run.

## My edits to the writing room copy (mechanical, logged)
- Overclaim fixes: "tells them all" and "every version" became "several" and "the major versions" (draft 09 cut Ultimate Doom and others). Title 1 "Every Origin" not picked for the same reason; PRIMARY is Title 3, ALT is Title 2.
- Length trims to fit 5,000: IN THIS VIDEO shortened to 8 bullets, origin quick answer, subscribe line, flickr URL dropped from the Downey credit (Wikimedia link kept). IG V2 line "Do you know who Doctor Doom is?" replaced after slop_check QHOOK.
- "#5" and "#54" written as "No. 5" and "No. 54" in all public text so YouTube cannot read them as hashtags that jump above the title.

## Facts not independently re-checked today
- Avengers: Doomsday date Friday 2026-12-18 and the Russo and Downey lines come from the locked script (last web check 2026-11-30, old Idea file). Recheck on posting day.
- "Less than two weeks from now" is literally true 2026-12-05 to 12-17 (voice already recorded).
- Video library IDs (LhANB5v98ag, YWRdI5A_cdw, I5CdyOrJuX8, Bl-_L0lhFYQ) come from the 2026-11-02 pull; board last updated 2026-11-27 (stale, disk shows EP 123 newest). EP 123 ID NOT KNOWN.
- Posting times from `WWD\data\post-times.md` (researched 2026-11-02, all LOW to MED).

## Queue
- Thumbnail Iron Stare build: graphic-design order in the Thumbnail Concepts file, not generated (TASKS row added).
- Shorts build after the export (shorts-factory rules, owned frame and 2 s end card per devils-advocate).
- Chapters re-key after export.
- Old `Doom-Expose-Upload-Package-Idea.md` is superseded by this package.
