# Picture intake: Avengers: Doomsday (2026) and Dune: Part Three (2026)
2026-12-16, wwd-pictures. Pictures only. Nothing posted, spent, or put on a calendar.

CALENDAR NEEDED (for Jarvis to add, not added by me): Zac gave no recording or release dates for the review events. Both films open 2026-12-18 per the brief. Record and Review Release events need Zac's dates.

## Counts
| Title | Folder | In USE | Poster | Film or official-teaser stills | Cast photos | Tags file |
|---|---|---|---|---|---|---|
| Avengers: Doomsday | L:\Winter Wolfs Den review show\Raw Footage\Avengers Doomsday (2026)\USE\ | 48 (000 to 047) | 1 | 47 | 0 | USE\pictures-tags.md |
| Dune: Part Three | L:\Winter Wolfs Den review show\Raw Footage\Dune Part Three (2026)\USE\ | 44 (000 to 043) | 1 | 43 | 0 | USE\pictures-tags.md |

All 1920x1080 RGBA, contain/fit, transparent padding checked (poster corner alpha 0, centre opaque), 0 files off spec. Named `NNN - description.png`, poster is `000 - poster.png`. Numbers are not yet issued to Zac, so they are free to change until the sheet is built.

## Sources
- TMDb image CDN, movie ids 1003596 (Doomsday) and 1170608 (Dune 3). Backdrops tab: 72 and 148 listed, I viewed the first 70 of each on contact sheets and chose from those. Poster picked from the first 12 posters of each.
- Source file names are in each tags file. Download lists: D:\WKP\scratch\dd3\ad_ids.txt, d3_ids.txt. Originals sit in D:\WKP\scratch\dd3\orig_ad and orig_d3 (they were never placed in the L: movie folders, so step 7.5 had nothing to delete there; scratch leftovers are there because rm is denied).
- Chrome: list_connected_browsers shows Browser 1 (Windows, in use) and Browser 2 (macOS, not local). Used Browser 1 only. curl to TMDb pages returns 403, so the TMDb page lists were read through the Windows browser, the image CDN downloaded with plain Python.
- Not used: IMDb, studio press sites. Not tried because TMDb covered the set. Disney Doomsday page (movies.disney.com/avengers-doomsday) exists and was not opened.

## Honest flags
1. No captions. TMDb backdrops carry none, so nobody was named from a caption. Tags say what is visible; names in brackets come from the cast list and the face or costume, marked "no caption". Where unsure the tag says unidentified. Doomsday named by costume/face: Doom (masked, RDJ is cast, face never seen), Thor, Loki, Shang-Chi, Black Panther suit, Yelena, Scott Lang, Steve Rogers, Professor X, Magneto, Beast, Cyclops, Shuri and M'Baku (not caption-verified), Gambit and Fantastic Four by costume or cast list only. Dune: Chani and Duncan by face, Paul by face plus cast list, Alia is "likely". These need a caption check (IMDb per-name still galleries) before any on-air name goes on a picture; wwd-run-sheet should trust description over name for the "no caption" rows.
2. Official status. The Doomsday and Dune stills match the studio teaser and trailer imagery and the Doomsday poster carries the Marvel Studios logo, but TMDb is user-uploaded, so "official" is not proven by a studio page. No leak or fan-site source was used. Excluded as fan or unofficial looking: Doomsday backdrop 66 (illustrated art) and group-art banners (key art, one-poster rule).
3. Excluded on purpose: Doomsday backdrops 68 and 69 (behind-the-scenes set photos, spoiler fence says no set photos); logo-only frames (21, 23, 29, 36); duplicate Doom variants 59, 62, 64, 65; group key art 0, 3, 6, 8, 10, 35, 43. Dune: twin frames (backdrop 23 poster art, 20, 22, 28, 29, 38, 46, 49, 50, 52, 54, 63, 65, 67 to 69), very dark frames (27, 39, 56, 58, 64), and the poster-art textless banner 0.
4. Dup check (picture_dup_check.py, dHash plus correlation): Doomsday 1128 pairs, 0 flagged, min dHash 16, max corr 0.705. Dune 946 pairs, 1 flag (d=13, corr -0.027, screaming man vs conical-hat soldiers): different pictures by eye, kept both.
5. Spoiler fence: file names are neutral descriptions, no plot words. Pictures themselves are marketing stills; I cannot rule out that a frame shows a reveal (e.g. Doom costume, X-Men cameos). Flag for Zac's call. The X-Men and Fantastic Four cast appear in teaser frames only.
6. Thin on cast coverage: Doomsday has no clear frame of the Falcon (Captain America) face, Bucky, Ghost, Namor; Dune has no clear frame of Jessica, Stilgar, Gurney, Irulan, Scytale, Reverend Mother. Not padded. A second pull from IMDb per-name galleries (needs the browser) is the route if the director wants them.
7. The sets are 70 of 72 and 70 of 148 backdrops reviewed; Dune has 78 more not yet viewed.
8. No qa-director pass. No transcript read, nothing placed.
