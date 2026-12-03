# Percy Jackson and the Olympians S3 eps 3 and 4: Picture Pull (full pull, 2026-12-01)

By wwd-pictures for wwd-director. Builds on the 2026-11-29 pull (16 pictures, 17 extras, no transcript). The recording transcript was read in full (1204 lines) and walked beat by beat; the beat-to-picture table is `Percy-Jackson-S3-E3-4-Picture-Fit.md`. Folder: `L:\Winter Wolfs Den review show\Raw Footage\Percey Jackson\Season 3\EP 3 and 4\`.

## Counts
- USE now: 64 pictures (was 16). Added 48. Placed once each in the Fit table: 59. Spares in USE, not placed: 5.
- Added 48 = 29 frame grabs from official Disney video, 1 captioned official still (Atlas), 11 verified USE-extra pictures moved in (7 PNGs moved, 4 JPGs converted, originals kept in `USE-extra\_converted\`), 8 copied from the EP 1 and 2 set (4 S3 stills, 4 SEASON 1 stills).
- Twin removed: 1 (`nemean-lion-face-museum-ep303`, same lion shot as the hangar roar) to `USE-extra\_unverified\`.
- Gaps with no picture left: see the end of this file.

## What was added and where each came from
| source | what | count |
|---|---|---|
| Official Podcast 303 "All Hail the Hunters" (Disney+ YouTube 0U3aWkg_3v4, 2026-11-27), local muted 1080p copy in `clips\Premiere Ready\` | show-scene inserts (letterboxed, 125 shots listed by cut detection; 20 used): museum hall, jet, hunters walking, Artemis, Thorn (3), sky fortress (2), Bianca with Zoe and Thalia, debris, Annabeth hurt | 14 |
| Official Podcast 304 "The Season's Saddest Day" (Jmq-RzCAIT0, 2026-11-27) | Bianca in the hunter jacket, Bianca injured, Zoe tearful, Bianca and Nico hug, Percy and Nico in the field, Percy with the black horse, Thalia and Grover in the junkyard, Grover in the junkyard, Nico and the woman at the table | 9 |
| S3 final trailer (nD45l6hCyN8, 2026-11-02), local copy in the EP 1 and 2 clips | Aphrodite in the car, Thalia and uniformed soldiers, Mr. D in his floral shirt | 3 |
| S3 D23 teaser (dhXp_rpzUJ0, 2026-08-15), local copy in the EP 1 and 2 clips | Ares close up, Ares with Grover and Thalia, the TOL TOURS D.C. coach | 3 |
| TV Insider exclusive "Meet Percy Jackson's First Big Villain" (tvinsider.com article 1304177), photo credit Disney/David Bukach, caption names Holt McCallany as Atlas in S3; downloaded the clean 1014x570 version, the full 2028x3042 file carries a TV Insider watermark so it was not used | Atlas | 1 |
| USE-extra, verified in the 2026-11-29 pull and moved in | Annabeth, Luke (S3, episode unconfirmed), Artemis, Bianca and Nico, Artemis with Zoe and Phoebe, Nico with figures, Clarisse S1, Clarisse S2, Tyson S2, book cover, Zoe portrait | 11 |
| EP 1 and 2 USE, copied (not moved) | Percy portrait, Percy and Thalia, Grover forest, Annabeth and Percy winter coats (S3); Hades, Poseidon, Hermes, Luke in armor (SEASON 1) | 8 |

Frame method: cut detection with ffmpeg inside the letterbox windows of each podcast (the `.lb` and `.cuts` lists the clip scout wrote in `D:\WKP\scratch\pj34\pod\`), one frame at the middle of every shot of 0.9 s or more, contact sheets, picked by eye, re-extracted at 1920x1080 from the muted copies, letterbox bars cut (rows 131 to 949), contain/fit onto 1920x1080 transparent RGBA with the skill's own `fit_contain` (from `resize_broll.py`). Corner mark and show logo stay in the picture.

## Identity checks (what I saw, what rests on what)
- Atlas: captioned still (TV Insider page text). Armor in the D23 teaser grey-hair frame matches it, but that frame was not used.
- Aphrodite: the 2026-11-29 pull held this shot as unverified. Inverse (2 Nov 2026) states the final trailer shows Kate McKinnon as Aphrodite in a car with Percy; the frame is the one woman in the car with Percy in that trailer and the face is a visible match. Promoted, tagged with its basis.
- Ares: Copeland, face match to the captioned S1 Ares still, IMDb ep 4 cast list.
- Thorn in the podcast inserts: same white-bearded man as the captioned S3 Thorn still (David Costabile). The blade-at-throat frame and the skeleton-warriors museum display are Thorn by that face.
- Bianca (ep 4 frames): face and hair clip match the captioned ep 2 doorway still; the injured young woman in the fur collar carries the same fur-collar hunter jacket and is shown in the same scene as a tearful Zoe, and the synopsis puts Bianca's death in ep 4.
- Catch: a podcast 303 frame at 1207 s (smiling young man, shaggy hair, gold quilted jacket) first read as Luke does not match the captioned Luke stills and looks like Apollo, so it was dropped.
- Not named on purpose: the woman at the long table (ep 4), the boy beside the horse, the figure under the sky disc.

## Sources tried
| source | result |
|---|---|
| Disney press kit, season three episodic images (press.disneyplus.com, Windows browser) | 40 images listed, 303 and 304 still only the same two stills already in USE (id 179572 and 179575). Nothing new. |
| Disney press kit, other URL guesses (`/media-kits/...`, `/season-three/303`) | 404, not available |
| TMDb: show backdrops (46 files, downloaded and viewed), episodes 3 and 4 backdrops | key art and earlier-season stills, none of eps 3 or 4 beyond the 2 each already used |
| IMDb series photo grid (56 shown, no captions in the grid) and the 11 newest image ids | captions name only Scobell, Simhadri, Jeffries (lead cast promo), nothing for the gap characters |
| IMDb per-actor galleries filtered to the title: McKinnon, McCallany, Keen, Chaudry, Carriere | no image captions naming the title; Copeland: event photos only. Goodjohn, Diemer, Abercrombie, Bushnell have Percy-titled images but I could not read which season (the browser tab left the IMDb page before the id read), so none were pulled. Not a proven absence |
| TV Insider (Windows browser, not the walled curl route) | worked, gave the Atlas still. Other TV Insider pages not searched |
| Inverse trailer article | confirmed the Aphrodite scene (text only). Its page image is an ep 301 dance still, not Aphrodite, not used |
| Omelete Atlas article | image file is a Mindhunter photo (name `Bill-Tench`), not used |
| Official podcast and trailer videos | the main source of this pull, see above |
| Official Disney+ YouTube scene clips for ep 3 and 4 beyond the podcasts | not searched this run, not available to me as a finished list |

Browser: `list_connected_browsers` showed Browser 2 (Windows, local) in use, Browser 1 is a Mac and was not used.

## Gaps left (no picture, spoken only)
Oracle, Phoebe solo, Hephaestus and his command center, the Hephaestus key, Athena, Hera, Demeter, the Delta symbol, the gas station, Talos inside the heel, fireworks, Percy's fall, and a clear Spartoi zombie soldier. Atlas, Aphrodite, Ares, Artemis, Luke, Zoe, Bianca, Nico, Thalia, Grover, Annabeth, Thorn, Talos, Tyson, Clarisse, Mr. D, Poseidon, Hades, Hermes are covered by a tagged picture. Zeus has no picture (the S1 Zeus still was not pulled in). Bianca's death is pictured by two frames.

## Leftovers and notes
- Scratch: `D:\WKP\scratch\pj34\new\` (frames, stage2, contact sheets, scripts, the TV Insider watermark file, the 46 TMDb show backdrops) and `D:\WKP\scratch\percy-s3-e3-4\`. `rm -rf` was denied by the permission layer again, so nothing in scratch was deleted. Add to the cleanup list.
- Reusable scripts: `D:\WKP\scratch\pj34\new\podframes.py` (one frame per shot inside letterbox windows), `vidframes.py` (scene-cut frames for any video), `csheet.py` (labeled contact sheets). Copy into the photo-pull skill's `scripts\` when a director wants them kept.
- Timecodes in the Fit table are recording times; marked as such here and in the table header only, never for Zac. Re-key to the edited cut when his transcript arrives; the search phrases are the anchor.
- Rights: all pictures are Disney official promo material or the publisher's cover, commentary use only. Frame grabs show the Disney+ and Hulu corner mark. The Atlas still was published by TV Insider with Disney credit, an unlicensed press reuse the same as the studio stills; flag to wwd-rights.
- Nothing downloaded to a public place, nothing posted, no credits spent.
