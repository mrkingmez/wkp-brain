# How to switch a venture room on or off

Rooms are the doors into the factory: FrostCast, Books, Latest. They are controlled by one file.

1. Open `ventures.json` (in this folder) in Notepad.
2. Find the room by its `"id"`. Change `"enabled": false` to `"enabled": true` (or back).
3. Save. Open a terminal in this folder and run: `python build.py`
4. Open `site\index.html` to check. Upload the `site` folder contents as in `notes\INTERNAL-NOTES.md`.

A room that is `false` is not built at all: no page, no menu link, no door on Home, no line in the sitemap. If every room is off, the "The Factory" menu item and the doors list disappear too.

## What each room needs
- FrostCast: ON now. Lists the episodes stored in `ventures.json` under `items`. To add a new episode, copy one `items` entry, set `ep`, `title`, `date` and `youtube_id` (the part after `v=` in the link), and put the newest first. Keep five.
- Books: OFF. Add each book under `items` as `{"title": "...", "blurb": "...", "url": "..."}` with the real Amazon link, then turn it on.
- Latest: OFF. Turn it on when there is something new to show. Its words are in `copy\rooms.md`.

Room words live in `copy\rooms.md`. Prices live in `prices.json` (empty keeps the price off the page).
To see everything on at once without touching the real site: `python build.py --preview-all` (writes to `D:\WKP\scratch\wkp-preview-all`).

If you turn every room off, also delete the line about doors in the last Home section of `copy\pages.md` ("The doors on this floor are open...") so the page does not point at doors that are not there.
