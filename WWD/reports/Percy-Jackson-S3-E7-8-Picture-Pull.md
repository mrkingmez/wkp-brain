# Percy Jackson and the Olympians S3 eps 7 and 8: Picture Pull (2026-12-14)

By wwd-pictures for wwd-director. Folder: `L:\Winter Wolfs Den review show\Raw Footage\Percey Jackson\Season 3\EP 7 and 8\` (`USE\`, `USE-extra\`, tag file `USE\pictures-tags.md`). Show: Percy Jackson and the Olympians (2023), Season 3 = The Titan's Curse, the finale. Ep 7 "I Put on a Few Million Extra Pounds", ep 8 "The Gods Vote How to Kill Us" (the StreamYard files say '6 & 7', ignored per order). Beat-to-picture table: `Percy-Jackson-S3-E7-8-Picture-Fit.md`. Source URLs: `D:\WKP\scratch\pj_s3_e78_urls.txt`.

## Counts
- USE: 57 PNG = 1 poster (000) + 56 numbered (001 to 056), all 1920x1080 RGBA, contain/fit, checked in code: 0 bad of 81 files. USE-extra: 24 (057 to 080). Total 81.
- USE mix: 1 poster; 39 stills (38 with a Disney press caption naming the actors, 1 TMDb ep 7 backdrop with no caption); 17 frame grabs from official Disney+ videos (Official Podcast 307 and 308, Demigod Diaries 307). USE-extra: 13 stills (12 press, 1 TMDb) and 11 frames. Cast event photos: 0.
- Numbering: `NNN - description.png`, numbers in story order (ep 7 beats, then ep 8), extras continue the count. Tags file uses the same numbers. The USE folder was created today so no Premiere link exists.

## Cast coverage (every character with a real subplot)
Pictured by a captioned still or a face-matched frame: Percy, Annabeth, Thalia, Grover, Zoe (portrait, golden-apple backstory, death), Luke, Nico (card game and forest), Atlas, Artemis, and the gods in the council: Zeus, Poseidon, Hera, Athena, Ares, Apollo, Hephaestus, Aphrodite, Hermes, Dionysus (Demeter in USE-extra). Clarisse has a portrait. Frames add the Percy and Atlas face-off, Atlas against Zoe, the sky disc, the council chamber and Percy's water.
Not pictured: Tyson (hosts mention him), Chiron (hosts say "Kiran", i.e. Chiron), the dragon Ladon, Cronos, Sally, the post-credits scene, the ep 7 constellation shot, Zeus-versus-Poseidon "the war starts today" moment (only the two gods' portraits and frames exist). No official source I reached gave those.

## Sources
| source | result |
|---|---|
| Disney press kit ep 307 (19 stills) and ep 308 (31 stills). Clean URL `press.disneyplus.com/disney-plus/percy-jackson-and-the-olympians-season-three/307` worked with curl this time (the old `https:/press...` form returned 404). Captions name the actors | 50 stills downloaded at original size (query string stripped), all viewed on labeled sheets, all 50 staged (38 in USE, 12 in USE-extra) |
| TMDb ep 7 and ep 8 backdrops (WebFetch, show 103540) | 3 each; ep 7 gives Percy holding the sky (one image in three files, one high-res kept), ep 8 gives the alley trio (same). 2 staged |
| Official Podcast 307 and 308 (Disney+ YouTube), letterbox cut-detect | 26 and 76 letterboxed inserts, all viewed on sheets, 26 frames staged (15 in USE, 11 in USE-extra) |
| Demigod Diaries 307 (Disney+ YouTube) | 17 letterboxed inserts, 2 staged (Percy and Atlas, Atlas and Zoe) |
| Cast list d23.com | names every role used above |
| IMDb ep 7 and 8 pages | not available: curl returns an empty 202, and the claude-in-chrome browser is not connected in this session (list_connected_browsers returned none). The press galleries made up for it; IMDb per-actor galleries were not run |
| TMDb pages by curl | 403; WebFetch worked |

## Identity checks (what I saw)
- Every STILL is named from a Disney press caption (actor names). Character names come from the press cast list; the hosts' own words confirm Hephaestus (Timothy Omundson) and Aphrodite (Kate McKinnon).
- Frames are named only when a face or costume matches a captioned still: Atlas (face, armor), Zoe (circlet, fur vest), Hermes, Poseidon, Zeus, Dionysus (face and loud shirt), Aphrodite, Hephaestus, Percy, Thalia, Nico. Frame 054 shows ghostly armored figures behind Nico; I did not name what they are.
- Zoe golden-apple still (002) and Zoe backstory readings: the caption names only Saara Chaudry. The apple scene reading comes from the hosts calling it her backstory.
- 015 (Percy under the sky) is a TMDb ep 7 backdrop with no caption; Percy by face against captioned Scobell stills, scene matches the hosts' description.
- Left out because identity was not sure: frames of a man in a fedora, a black-suited figure in a cave (could be Lance Reddick footage in the podcast), lightning in a park, a hug between Annabeth and a figure in silver armor (face half hidden).

## Duplicate check
dHash (9x8) plus 32x32 grey correlation over USE and USE-extra, cropped to the opaque area: 81 files, 3240 pairs, flagged 3 (distance under 14 or correlation over 0.85). All 3 had distance 11 to 12 and correlation 0.26 to 0.40; I looked at them by eye on the contact sheet: different people, different shots (a Zeus close-up against Percy's water, Hera against Dionysus, Atlas against Poseidon). Minimum distance in the set 11. No twins. TMDb twin files (same image in three sizes) were collapsed before staging.

## Flags
1. Frames carry the Disney+ corner mark and show logo. Rights (wwd-rights): official Disney promo material, commentary use only.
2. Gaps with no honest picture: Tyson, Chiron, Ladon the dragon, Cronos, the post-credits scene, the constellation. A Disney clip frame would be needed.
3. Scratch leftovers: `rm` is denied by the permission layer, so the originals (`D:\WKP\scratch\pj78\orig`) and the two podcast videos plus Demigod Diaries (`D:\WKP\scratch\pj78\vid`, about 1.3 GB) are still on disk. Add to the cleanup list. Nothing was left in the show folder; it holds only the mp4, txt, StreamYard files, USE and USE-extra.
4. The raw first-pass transcript was read only to learn which characters and scenes the hosts cover. Nothing is placed against it; the run sheet must be keyed to the CUT transcript (a second pass for transcript-driven extras comes later).
5. Nothing posted, nothing spent. Existing mp4, txt and StreamYard files untouched.
6. Reusable scripts left in `D:\WKP\scratch\pj78\`: `stage.py` (press, frame and TMDb staging table), `podframes.py` (letterbox detect), `dup.py` (dHash and correlation check), `cs2.py` (labeled contact sheets), `gen.py` (tags file).
