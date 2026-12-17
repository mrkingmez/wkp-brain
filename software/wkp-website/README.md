# wkp-website

Local build of warriorkingproductions.com. Five plain pages, no tracking, no outside scripts or fonts, $0 to run on the existing HostGator plan. Nothing here is deployed.

## Open it
- Double-click `site\index.html` (links are relative, it works from the folder). Or in a terminal: `cd site`, then `python -m http.server 8080`, then open http://localhost:8080
- Phone check: same Wi-Fi, use the PC's address with :8080 (Windows may ask to allow Python on the private network).

## Edit it
- Words: `copy\pages.md` and `copy\rooms.md`. Prices: `prices.json` (blank leaves the price off). Rooms on or off: `ventures.json` (see `HOW-TO-VENTURE-ROOMS.md`). Then `python build.py` rebuilds `site\`.
- Preview screenshots (phone and desktop): `D:\WKP Reports\Website Overhaul\preview\`.
- Only the `site\` folder is ever uploaded. `notes\`, `copy\`, `reports\`, this README and `build.py` stay on the PC.

## Deploy (Zac only)
Back up first. Full steps are in `notes\INTERNAL-NOTES.md` (HostGator full backup, copy of public_html, do not touch nameservers or mail, upload contents of `site\` including `.htaccess`, test email).

## Costs and limits
$0 extra (hosting is already paid). Contact is a mailto link, no form. Real HostGator behavior of `.htaccess` is untested. No sample work to show yet (there is no Work page; the proof is the FrostCast room).
