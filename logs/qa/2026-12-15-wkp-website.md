# QA verdict: wkp-website redesign (2026-12-15)
qa-director. Order from web-director. Never edited the work. Nothing logged into, contacted or deployed.

## VERDICT: PASS WITH NOTES
No blocker found. Ship to Jarvis with the notes below. Tester report NOT AVAILABLE when I finished (`software\wkp-website\reports\tester-report-2026-12-15.md` does not exist, checked twice). Any FAIL it carries is NOT folded in: web-director must re-send for a recheck when it lands.

## What I ran
- Rebuilt a copy of the project in scratch with `build.py`: all 10 files in `site\` byte-identical to the shipped ones (html, sitemap, robots, htaccess, 404). The site is what the copy and config say.
- `slop_check.py` on `copy\pages.md` and `copy\rooms.md`: clean, exit 0 both (mechanical pass only). Em and en dash scan on site html, css, js and the docx text: zero.
- Network scan of html, css, js: no script or font from outside. Only outside address that can load is `youtube-nocookie.com`, created by `js\site.js` on a click of Play. Plain YouTube links are anchors only. Fonts are local `@font-face`. No form, no tracker, no phone, no tel link.
- Forbidden-claims grep over pages.md, rooms.md and built html: no testimonials, client names, Ian, $7,000, Iraq, 90 percent, SDVOSB, phone, reply-time promise, LLC, Etsy, shop, Fiverr, reel or actor reels, private ventures, rate numbers. PASS.
- FrostCast room vs `REFERENCE\VIDEO-LIBRARY.csv`: EP 123 hU3iGCwiaWg 2026-12-03, 122 zzNH6ZbC8u8 2026-11-26, 121 JmPNdwy7hR4 2026-11-19, 120 RSr9ArupH2o 2026-11-12, 119 VevRb1Ep9Wc 2026-11-05. IDs, titles, dates all match. I also hit YouTube oEmbed for all five today: all five live, titles match exactly.
- Rooms switch: `ventures.json` has FrostCast on, Books and Latest off. Built `index.html`, `factory.html`, `sitemap.xml` contain no Books or Latest line, no books.html or latest.html exist. `--preview-all` path writes to scratch only (code read). PASS.
- Docx vs md (plan): 121 paragraphs, 0 dashes, every md line present (the 11 numbered items matched on spot check, text is there, only list numbering differs). No tables in either. PASS.
- Previews: 12 PNGs in `D:\WKP Reports\Website Overhaul\preview\`. I read home (desktop, phone), phone FrostCast, phone services, desktop factory-all-rooms-on. Layout is clean, tap sizes fine, black, crimson, gold reads royal.
- Board row (PROJECT-BOARD line 39), agent-runs row (2026-12-15 web-director), decisions WEB-2026-12-15-07 to -10 present in DECISIONS.md, all OPEN. PASS.

## Notes (none block)
1. EP 124 and the word "newest". Library says EP 124 was recorded 12-09 and publish status NOT VERIFIED, ID NOT KNOWN. The FrostCast page button says "Play the newest episode here" and the room is called the five newest. If EP 124 is already public that line is false on launch day. I could not confirm either way (public search showed nothing usable). Fix looks like: Zac pastes the EP 124 link and web-director adds it, or the button reads "Play the latest listed episode". Tied to WEB-10, already open.
2. Package clip counts are not Zac's. "Three short vertical clips" (Podcast Plus) and "four short vertical clips for the month" (Church Weekly) trace to a research proposal ("my judgment", `research\business-rebuild-2026-12-14.md` line 50), not a Zac decision, and are not in any DECISIONS row. They are deliverable promises on a public page. Add to WEB-01 or a new row so Zac confirms or changes them before upload. Checklist: no invented numbers.
3. All six price slots empty, so Services shows no price anywhere. Honest and by design, but the devils-advocate warning stands (WEB-01 open). Not a QA fail; needs Zac before upload.
4. EP 121 real title has "Edwa-- er Bond". In the phone preview the double hyphen renders as one long dash. It reads as an em dash on a public page. Fix looks like: check the font ligature or show the title with a plain spaced hyphen pair. Low.
5. Stale preview. `desktop-factory-all-rooms-on.png` shows "Each room below is a working part..." while the copy and built `factory.html` say "Each room here". Retake the screenshot so Zac sees current text.
6. her-site safety, `.htaccess`. INTERNAL-NOTES tells Zac not to overwrite her `.htaccess` but does not say why this file is dangerous: if her site is an add-on domain inside `public_html`, the parent folder's `.htaccess` rules apply to it unless she has her own. That includes the http to https rewrite, `ErrorDocument 404 /404.html`, `Options -Indexes` and the headers. If her domain has no https that would break her. Add one plain line to the deploy steps: put the new `.htaccess` in the warriorkingproductions.com folder only, and after upload load her site over both http and https. Step 6 already says load her site; extend it to this.
7. Stale text for Zac. `README.md` ("No sample work on the Work page") and INTERNAL-NOTES ("Work and About name FrostCast and The Winter Wolf's Den as my own weekly shows") refer to a Work page that no longer exists. Matt is named nowhere, which is fine, but the line is wrong.
8. Honesty claims read and accepted: veteran-owned and US Army veteran (ME.md), Grovetown (ME.md), "Zac edits FrostCast himself" (Zac's brief, WWD CLAUDE.md has him cutting), recorded Wednesday 9 PM (standing schedule). Not independently shown: "cut every week" (EP 124 chain done, EP 125 due 12-16, consistent). Services meta description says YouTube editing but no YouTube package exists; minor.
9. Look: the hero render is a pale sky low-poly scene. It is Zac's own Blender work and the ticket and seal frame it well, but it reads less "futuristic" than the black and gold around it. Taste note only; the five image prompts are the planned fix.
10. Not tested and not claimed: real phone, Safari, Firefox, real HostGator `.htaccess` and mod_headers, mail after upload, motion in a live browser (I read CSS only: one authored arrival, reduced-motion shows the final frame). Marketing-director judgment pass and writing-room second pass not seen in logs for the final pages (agent-runs row for the marketing brief says "not verified: writing room pass"). Confirm before call it final.

## Gates
Slop mechanical pass run. Devils-advocate files exist (`research\devils-advocate-website-2026-12-15.md`, `-redesign-`). Writing room twice for these pages: not verifiable from logs (note 10). No ban-list item (Fiverr, phone, forms, trackers) breached.

## Standard
Would Zac hand this to Matt or a client? The look and the honesty yes. Package clips and blank prices need his word first, then yes.
