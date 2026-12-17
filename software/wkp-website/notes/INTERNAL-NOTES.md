# Internal notes (never uploaded: this folder is outside site/)
Web-director, 2026-12-15. Open items with decision IDs are in logs\DECISIONS.md (WEB-2026-12-15-01 to -10).

## Placeholders kept OFF the pages
| Item | Where it goes when Zac decides | Decision |
|---|---|---|
| Prices: Podcast Starter, Podcast Plus, Church Weekly | Type the full line into `prices.json` (example: "From $XX per episode"), run `python build.py`. An empty value leaves the price line off the page. Research ranges (proposals only, not facts): starter $75 to $125 an episode, plus $175 to $275, church $299 to $399 a month. Devils-advocate: a site with no prices repeats the old site's problem, set them before launch. Fiverr gigs are $20 to $65, so the site prices will look high next to them; the Fiverr link is off the site on purpose | WEB-01 |
| Ian "Wrench Turner" trailer name or clip | Not on the site. Needs Ian's OK and the spoiler fence in memory | WEB-02 |
| Phone number (old site showed one publicly) | Not on the site. Add to the footer in build.py and the Contact copy only if Zac wants it | WEB-03 |
| Reel or sample clips (no Work page now; would go in a room) | None exist. The site has no Work page. Do one free sermon edit or podcast sample, then add an embed or a local MP4 (host file, no third-party embed) | WEB-04 |
| Sole proprietor or entity, and any "LLC" wording | No entity word on the site. Footer says Warrior King Productions, veteran-owned | WEB-05 |
| Client names, testimonials, years, Fiverr earnings, Iraq, 90 percent rating, SDVOSB, "over 120 episodes" | Not claimed. Add only on Zac's word (SDVOSB only after SBA certification) | WEB-06 |
| Real photo of Zac for About | Slot not built; add an image and one line of CSS | WEB-06 |
| Church sample | Devils-advocate: churches are not believable without one sermon sample. Home leads with podcasters for that reason | WEB-04 |

## Known limits
- Contact is a mailto link only. No form, no tracking, no third-party scripts, no external fonts.
- Old content removed: the Work page, shop and checkout, 2019 and 2020 posts, podcast archive, Actor Reels, Social Media Marketing, CR Beer League, Reflections, Heroes Never Die, Clients page.
- Old URLs: `.htaccess` sends the main old addresses to the new pages (301). Old dated post addresses are not mapped and will show the 404 page.
- Social share image: none built (needs an image-model graphic with the flag rule; order from graphic-design later).
- Not tested here: real phone, real HostGator (Apache, mod_headers, .htaccess behavior), mail after upload.

## Deploy and backup (Zac does it, agents never)
WARNING: Zac's wife's site is on the same HostGator account. Hosting is never cancelled, and there is no plan to move email or cut the plan. Her site may be an add-on domain whose folder sits INSIDE public_html. NEVER delete or replace public_html as a whole. Replace only the files that belong to warriorkingproductions.com. First, in cPanel open Domains (or Addon Domains) and File Manager and write down every add-on domain folder inside public_html. Leave those folders alone, including when removing old WordPress files and when uploading `.htaccess` (the new `.htaccess` goes in the warriorkingproductions.com folder, and an existing one that her site depends on must not be overwritten blindly: open the old one first and keep any lines for her site).
Steps from HostGator's public help article (https://www.hostgator.com/help/article/how-to-generatedownload-a-full-backup, read 2026-12-15). Menu names may differ on Zac's plan: check on screen.
1. cPanel, Files section, Backup, Download a Full Account Backup. Destination Home Directory, enter your email, Generate Backup, wait for it to finish. Download the tar.gz to your PC (Backups Available for Download). It holds files, email and databases. Keep it.
2. The full account backup in step 1 covers her site too. Also copy only the warriorkingproductions.com files (not her add-on folder) into a folder named old-site-2026-12 outside public_html. Never delete it for 30 days.
3. Do NOT touch Nameservers, DNS zone or MX records. Only files in public_html change.
4. The parent `.htaccess` rules (https redirect, 404 page, no directory listing, headers) also apply to an add-on domain folder inside public_html, so her site gets them too. Put the new `.htaccess` only in the folder that serves warriorkingproductions.com, and after upload load her site over both http and https. Upload the CONTENTS of `software\wkp-website\site\` (including the hidden `.htaccess`) into the folder that serves warriorkingproductions.com. Remove the old WordPress files from that folder only after the backup is downloaded, and never touch her add-on folder.
5. Check on a phone and a PC: all five pages, http redirects to https, an old address such as /index.php/about-us/ lands on About.
6. Open her site in a browser and confirm it still loads, on a phone and a PC.
7. Send a test email to and from zac@warriorkingproductions.com, and confirm the KDP login email still works.
8. If anything is wrong, restore the old files from the folder in step 2.

## Claims on the pages Zac should read
- About and the FrostCast room name FrostCast and The Winter Wolf's Den as "my own weekly shows" (Matt is the WWD co-owner and is not named; confirm the wording is fine).
- "Recorded on Wednesday nights" (standing schedule), "a small number of shows at a time", "I have not built a church client list yet" (honest, may cost Church Weekly credibility; consider dropping that package until one church sample exists).
- Review owed: marketing-director judgment pass on finished pages, software-tester, qa-director.

## Redesign 2026-12-15 (Zac: first draft looked AI-made)
- Look: black ground, crimson, gold, steel and ivory taken from the three logos. Self-hosted Cinzel (wordmark and headlines) and Barlow (OFL licence, files in site\fonts with OFL.txt). Real assets only: the aperture ring cropped from Warrior King Productions-01.jpg (round, transparent edge), the sword and crown render cropped from wklogo2.png (title strip cut off), a share image made from both. The YouTube Banner castle photo is NOT used (licence of the castle photo NOT VERIFIED).
- Arrival: gates open, seal stamps in, wordmark tracks in, headline and ticket rise. About 1.5 s, once, CSS only. Reduced-motion shows the final frame. No scroll animation.
- Rooms: ventures.json (on or off per room), words in copy\rooms.md, how-to in HOW-TO-VENTURE-ROOMS.md. An off room is not built. Defaults: FrostCast ON, Books OFF (no verified titles or links), Latest OFF.
- FrostCast room: the five newest episodes verified live by YouTube oEmbed on 2026-12-15 (EP 123 to 119). EP 124 was recorded 12-09 but no link is on file. Play button loads YouTube only on click.
- Prices: prices.json slots single, starter, plus, church, sports_starter, sports_redshirt (all empty, price line left off). Old 2020 sports rates are NOT used (WEB-07).
- Image prompts for five new pictures (night hero, factory floor, books, audio, latest door) are in copy\image-prompts.md. Nothing generated, no credits spent. The site ships without them.
- Checks: design-taste consistency check run (headless Edge) on index.html: real findings fixed (skip link, tap sizes, contrast, focus ring, share tags). Remaining FAILs are that tool's one-section-per-screen and container-class rules, the text-only sections (no pictures yet), and Zac's own headline wording; the aperture seal overlaps the ticket on purpose. Impeccable has no engine installed here (spec note): its craft-floor list was checked by hand (no kicker, no section numbers, no gradient text, no coloured side borders, self-hosted face, one authored motion).
- The checker writes a .taste-skill folder next to the page it checks. It was deleted from site\. Never upload it.
