# Percy Jackson S3 Eps 5 and 6: Upload Package internal notes (marketing-director, built 2026-12-10 for wwd-director)

Not for Zac. The Zac-facing sheet is `Percy-Jackson-S3-E5-6-Upload-Package.md` and its docx.

## Timing basis
- Source: `Percy Jackson S3 EP 5 and 6  the pices are on the board_transcript.txt` (finished render, read as cp1252, 442 lines, last stamp 00:29:06, elapsed HH:MM:SS, Speaker labels already Matt/Winter Wolf and Zac/KingZ). Render ffprobe from the rights note: 1756.97 s (29:17), 1920x1080, 30 fps. No timecode conversion done. Run sheet times are CUT times about 53 s early and were never used. UTF-8 copy for the desks: `scratch\pj56s\pkg_transcript.txt`.
- Chapters: 14 including Start, each over 10 s, every marker is the start second of a real transcript line. Spoiler Alert time 00:02:09 comes from the rights note (frames viewed at 129 to 132 s), it is not a line in the transcript. The card times keep clear of the Subscribe overlay (106 to 112 s) and the Spoiler Alert overlay (129 to 132 s).
- Cards: 00:02:20 Eps 3 and 4 (`AjQK_o0JlBI`, ties to Bianca and the forbidden children line), 00:03:40 Eps 1 and 2 (`38ou8utxshQ`, ties to the Hades line), 00:04:40 FrostCast. IDs from `REFERENCE\VIDEO-LIBRARY.md`. EP 124 is recorded 12-09 and its YouTube ID is NOT KNOWN (library row), so card 3 asks Zac for the link and falls back to EP 123 `hU3iGCwiaWg`.
- End screen: the render's End Card is 6 s (1751 to 1757 s), not the 12 s of the Eps 3 and 4 package. YouTube's 5 to 20 s end screen window comes from secondary guides (invideo, nexlev, frameos, cliptude), the official help page was NOT read. Elements start 00:28:57 to use the last 20 s. Tile 2 is Vision Quest 8 (`rVYD-z1HfW4`, library, checked live 12-07). The "Percy Jackson and the Olympians" playlist is in `WWD\data\video-inventory.md` (13 videos on 2026-11-02, scraped, find by title).
- Post times: `WWD\data\post-times.md` is dated 2026-11-02, 38 days old, older than the 30 day limit. NOT refreshed: a refresh needs VidIQ credits (5 each) or Studio, which is spend or Zac's login. Reused with this change: every slot is shifted to the nearest slot at least 60 to 90 minutes away from the EP 124 Opus schedule (`WWD\opusclip\schedule-log\P3121003q5CI.json`, 53 posts, times converted to EST). EP 124 Shorts on that week: YouTube 6:30 PM daily, Facebook 4 a day Fri to Tue, Instagram 4 a day Fri to Tue. Review Shorts therefore add to those posts. Zac decides whether to space them or skip a day.
- Spoiler short (Short 5, bane reveal) is last, Wed 12-16, which is more than 72 hours after the assumed Fri 12-11 noon go-live.

## Copy and gates (who touched what)
| Section | Written by | Checked by |
|---|---|---|
| Description opening, keyword line, spoiler note, QUICK ANSWERS, bullets, comment question | `copywriting` desk (script-room's copywriting desk, called directly because script-room has no Agent tool in this run) | marketing-director judgment pass: quick answer 5 reworded (the hosts say "two books left", the book names come from the fact notes), slop_check |
| Facebook V1 and V2, Instagram V1 and V2 | `social-media` desk | marketing-director: B1 reworded so "both lost it" and "plays the whole scene" are not attributed from the mixed line 12, B2 dropped "you can see coming from a mile away" (not said), B4 #Disney changed to #DisneyPlus, "Hook line" labels removed |
| Firefly prompts (4) | `graphic-design` | prompts unchanged, spoiler-free, Firefly settings line carried in |
| Shorts copy | `social-media` desk, see section below | marketing-director judgment pass |
| Chapters, tags, hashtags, cards, end screen, post times, thumbnail brief, rights lines, fair use | marketing-director (pipeline facts) | rights lines pasted from `Percy-Jackson-S3-E5-6-Rights-Note.md` |
| QA | qa-director NOT run, owed (SOP step 9). wwd-director to order it. devils-advocate not run (template reuse) | |

## Rules honored
- No verdict anywhere: the "may be the best two of the season" line (00:00:31), "another great year", "I think they did a great job" and the Percy-over-Vision-Quest hot take are not used. Chapter 2 is titled by topic only.
- Left out on purpose: "one more week", "Doomsday next week", the Marvel dig, Season 4, the dam height, Nereus as a take on Nereid or primordial, "Daryl", "Springser", "Dahlia", "Betsy", Zeus's staff or spear, where the arrow hit Luke, any Eps 7 and 8 date, any audio-only line.
- Spoiler fence: Bessie as the bane, Thalia leaving with Luke, Zoe shooting Luke and Zoe as a daughter of Atlas are only in chapter and bullet topic names or Short 5. Chapter 8 names "the Bane Of Olympus" and chapter 13 says "what happens to the bane" without naming Bessie.
- Title: the primary asks a question the show asks and the video answers, alt uses the StreamYard session name "The Day Before the Vote" (Zac's file name, not an agent's), which matches the gods' vote at 00:00:05 and 00:11:30. Zac's render file name "the pices are on the board" was not used in public copy.
- Facts from outside the transcript used in the package: episode titles, the December 4 release date, the cast names (fact notes, Wikipedia plus two recaps) and the two book names. Each is in `Percy-Jackson-S3-E5-6-Fact-Notes.md`.
- Handles only, no actor-tag text on screen, no veteran-owned, 5 hashtags that are not channel-branded.

## Tags
480 characters, Python `len()` on the exact fenced string (450 to 500 target). First draft was 562, cut: separate episode 5 and 6 tags, rick riordan, hades and nereus variants kept as single words, the E3-4-only names (adam copeland, kate mckinnon, dafne keen, talos) dropped, since those actors are not in the hosts' talk here. Dafne Keen and Holt McCallany do not appear in the finished talk.

## Slop gate
slop_check.py run on the assembled package, result in the handback. The fair use block does not trip it (the Eps 3 and 4 package passed with the block in).

## Not done, not verified
- Whether the Veo intro, the 3.5 s landscape footage, the outro theme and the Subscribe animation match the rights lines (Zac's five questions).
- The spoiler alert second and the dam fries scene place come from frame viewing and the picture file name, not from a listen.
- No audio was listened to. No video was posted, scheduled or spent on.
