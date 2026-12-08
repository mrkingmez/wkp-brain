# Doom Expose Run Sheet: Internal Notes (agents only, not for Zac)

2026-11-30. Moved out of the Zac-facing run sheet and asset list.

## For wwd-director (was Still open 11 to 14)
11. 14 of the 60 pictures come from USE\_spare\, and 7 more (PNG 61, 62, 64, 65, 66, 67, 69, added in the gap fill) are new. None of these has been rated by wwd-rights. Rate them before export (QA blocker B1).
12. Attorney question, not decided: does CC BY-SA share-alike reach the whole video through the one flag cutaway (same question as Vision Quest EP 8)? 6 of the 10 clips are Marvel's own recap pages, the likeliest to match Content ID. The same pages as stills avoid it.
13. Sound pull folder P:\WWD Kit\Doctor Doom Expose\Sounds\ does not exist. The paths on the run sheet are the master list for assistant-editor.
14. Two scratch pulls D:\WKP\scratch\doom\raw and D:\WKP\scratch\doom\tm are still on disk (delete was blocked earlier).

## Post-export checks (qa-media, after Zac exports)
Loudness: ffmpeg -hide_banner -nostats -i "<export>.mp4" -af ebur128=peak=true -f null -
Black tail: ffmpeg -hide_banner -i "<export>.mp4" -vf blackdetect=d=0.5:pix_th=0.10 -an -f null -   (limit 1 s)
ffmpeg path is in D:\WKP\LOCAL-PATHS.md.

## Asset list cleanup when the cut is done
Delete D:\WKP\scratch\doom\raw, D:\WKP\scratch\doom\gap\raw, D:\WKP\scratch\doom\tm and D:\WKP\scratch\doom\src1080. Keep D:\WKP\scratch\doom\urls.txt.

## Change record for the asset list (kept here, not in Zac's doc)
Against Script A the run sheet drops 3 pictures (doom-panel-latveria-castle-iron-man-v3-1.png, spare-panel-doombot-books6.png, doom-panel-mother-cynthia-mephisto-books-of-doom-2.png) and adds 7: doom-secretwars2015-9-cover.png (stop 13), doom-what-if-22-cover.png (27), doom-panel-infamous1-armor-flight.png (41), doom-panel-infamous12-mephisto.png (46), doom-panel-infamous5-cynthia-simulacrum.png (48), doom-one-world-under-doom-9-cover.png (50), doom-captain-america-12-2026-cover.png (72). 56 - 3 + 7 = 60.
