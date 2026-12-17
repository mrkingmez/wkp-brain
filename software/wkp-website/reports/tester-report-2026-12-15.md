# Tester report: wkp-website, 2026-12-15 (software-tester)

Scope: `D:\WKP\software\wkp-website\` offline only. Nothing deployed, nothing contacted. Report only, nothing fixed. Python: `C:\Users\kingz\AppData\Local\Programs\Python\Python312\python.exe`.
Scratch (not in site\): `D:\WKP\scratch\wt\` (scripts, shots, working copy `copy_1797392472`), `D:\WKP\scratch\site_before` (snapshot taken before the real build).

Verdict: no blockers. 0 FAIL, 8 NOTE (minor), the rest PASS.

## Summary table
| # | Test | Result |
|---|---|---|
| 1 | Build and ventures.json switch | PASS, 1 NOTE (dangling copy when all rooms off) |
| 2 | Link, file and font check | PASS |
| 3 | No third-party request on load, YouTube after play | PASS |
| 4 | Headless Edge 1440 and 390 | PASS, 1 NOTE (404 unstyled only under file://) |
| 5 | Accessibility | PASS with 4 NOTEs |
| 6 | Security, .htaccess | PASS with 2 NOTEs |
| 7 | Forbidden content | PASS |
| 8 | Page weight | PASS, 1 NOTE (TTF fonts, no compression rules) |

## 1. Build and room switch: PASS
- `python build.py` on the real folder: exit 0, "built index, services, about, contact, factory, frostcast", "sitemap: 6 urls". Output byte-identical to a snapshot taken just before (`diff -rq` = SAME), so the real site was unchanged.
- Switch tested ONLY on a copy (`D:\WKP\scratch\wt\copy_1797392472`, real ventures.json never edited). Script `D:\WKP\scratch\wt\switch_test.py`.

| State | html files built | menu "The Factory" link | door on index | factory.html | sitemap |
|---|---|---|---|---|---|
| all off | about, contact, index, services | none on any page | no door list | absent | 4 urls: /, services, about, contact |
| frostcast only | + factory, frostcast | present | frostcast link on index | present | + factory, frostcast |
| books only | + factory, books | present | books only | present | + factory, books |
| latest only | + factory, latest | present | latest only | present | + factory, latest |
| all on | + factory, frostcast, books, latest | present | all three | present | 8 urls |

- Room pages are linked from factory.html and index.html only when enabled (e.g. no frostcast.html link on any page when frostcast is off).
- Stale-file test (`stale.py`): built all on, then set all off and rebuilt WITHOUT manually deleting. Result: books.html, latest.html, frostcast.html, factory.html all removed (build.py lines 292-295 unlink). Sitemap back to 4 urls.
- NOTE 1.1: with all rooms off, index.html keeps the section "Come inside: The doors on this floor are open. Walk through one, or tell us what you are making." There are no doors. Cosmetic copy gap, copy source `copy\pages.md` line 19-21. The all-off state is not the live state.
- NOTE 1.2: HOW-TO says the pages build with `python build.py` but gives no hint to remove an old room when the builder is run from another folder: builder uses `Path(__file__).parent`, so it is safe. No problem found, listed only to record it was checked.

## 2. Link, file and font check: PASS
Script `D:\WKP\scratch\wt\analyze.py`, all 7 html files (6 pages + 404.html).
- Broken internal href/src/fragment links: `[]` (none). Skip link `#main` present on all 6 pages and id="main" exists on all 6.
- css url() refs: `../fonts/Cinzel-VF.ttf`, `Barlow-Regular.ttf`, `Barlow-SemiBold.ttf` all exist. No external URL in css. `favicon.png`, `wkp-aperture.webp`, `sword-crown.webp`, og:image `img/share.jpg` all exist.
- Files not referenced from html: `fonts/OFL.txt` (licence, fine), `img/sword-crown.jpg` (unused). NOTE 2.1: sword-crown.jpg is an unused leftover and `img/share.jpg` is only used by the og:image meta. Harmless.
- Font licence file present (OFL.txt).

## 3. No third-party request on load: PASS
- Grep of every page: the only absolute URLs are `<link rel=canonical>` (own domain), 5 `<a href="https://www.youtube.com/watch?v=...">` episode links on frostcast.html (links only, no load), `mailto:zac@warriorkingproductions.com`, and the JSON-LD block (own domain). No external `<script src>`, `<link href>`, `<img src>`, no `<iframe>` in any html, no `@import`, no external url() in css, no Google Fonts.
- js\site.js (1,033 bytes, 26 lines): the only external URL is `https://www.youtube-nocookie.com/embed/`, and it sits inside the `play` button click handler (`play.addEventListener('click', ...)`), which creates the iframe. Video id goes through `encodeURIComponent`. frostcast.html as served contains zero iframes until the click. The visible note says "Nothing loads from YouTube until you press play."
- NOTE 3.1: without JavaScript the Play button does nothing, but the five episode links still work, so the page degrades fine. Created iframe has no `referrerpolicy` or `loading` attribute (minor privacy hardening, optional).
- Not run: a live network capture (offline rule). Evidence is static analysis plus page-by-page source.

## 4. Headless Edge screenshots: PASS
Script `D:\WKP\scratch\wt\shots.sh`, images in `D:\WKP\scratch\wt\shots\` (`<page>_1440.png`, `<page>_390.png` via 390 px iframe wrapper, `services_390_full.png`). Viewed: index 1440 and 390, frostcast 390, services 390 (full length), about 1440, 404 1440.
- No horizontal overflow, no clipped or overlapped text, nothing unreadable at 390 or 1440 on the pages viewed. At 390 the menu collapses to a MENU button, hero buttons stack full width, FrostCast door stacks, episode titles wrap cleanly. Services headings, h3 labels and the Sports block render fully.
- Pages 390 and 1440 images produced for all 7 pages; contact, factory, and frostcast 1440 and the other 390 shots were produced but not individually opened.
- NOTE 4.1: 404.html renders as plain unstyled black on white in the screenshot. Cause: it links `/css/style.css` (root-absolute), which does not resolve under `file://`. On a real host the path is correct. It also has no header, nav, skip link or footer by design. Not testable offline; check once after upload by visiting a bad URL.
- NOTE 4.2: the animated gates entrance (no-preference only) had finished in the 5 s virtual-time shots; I did not capture a mid-animation frame.

## 5. Accessibility
- Heading order: PASS. Every page has one h1 then h2s then h3s (index h1, 4 h2; services h1, 5 h2, h3 under h2; no skips). NOTE 5.1: frostcast.html and factory.html have only an h1 and no h2 (the episode list has no heading). Acceptable.
- Alt text: PASS with NOTE 5.2. All `<img>` have `alt=""` (decorative): header logo (link has visible text "Warrior King Productions"), footer-less hero. The hero sword-crown image on index.html (a content picture) is also alt="" and the WKP seal on index too. If the hero art should be described, it needs alt text. Judgement call, not an error.
- Tap targets: PASS. Nav links, brand, menu button, footer email 44 px min; .btn 48; .play 48; door-go 44; episode rows are large full-width links.
- Contrast (computed WCAG ratios, script `D:\WKP\scratch\wt\contrast.py`), on #0a0a0d:
  - ivory #ece6d8 15.89, prose #d8d2c4 13.12, muted #a8a396 7.86, steel #9aa3ad 7.74, gold #e7a908 9.49, hover gold #ffd15c 13.68, red-hi #ee4b5c 5.46 (wordmark). All pass AA and AAA for body text.
  - White on red button #c20415: 6.32 PASS.
  - NOTE 5.3: white on the button HOVER colour #ee4b5c is 3.62, below 4.5 for 16 px text. Hover state only.
  - Red #c20415 vs ink is 3.13 (used only as button fill and the 3 px underline, non-text, passes the 3:1 non-text bar barely).
  - Gold on ink-2/ink-3 panels 8.96 / 8.22 PASS.
- Focus ring: PASS. `:focus-visible{outline:3px solid gold;outline-offset:3px}`, 9.49:1 against the background; `.door:focus-visible` has inset offset.
- Reduced motion: PASS. Gates, stamp, rise, ticket and sheen animations are inside `@media(prefers-reduced-motion:no-preference)`; the `.gates` overlay is `display:none` by default; reduce path sets `scroll-behavior:auto` and transition 0.01 ms. Content visible with no animation.
- Skip link: PASS (first link in body, becomes visible on focus). Menu button has aria-expanded and aria-controls, updated by JS. `aria-current="page"` set on nav items (checked about, contact, factory).
- NOTE 5.4: without JavaScript, on phone widths the nav is `display:none` and the MENU button does nothing, so no-JS phone visitors cannot reach other pages except through in-page buttons. Low risk, noting.

## 6. Security: PASS with notes
- Secrets, tokens, keys, absolute local paths (D:\, C:\, kingz, /Users/): grep over html, js, css, xml, txt, .htaccess found nothing.
- Inline handlers (`on*=`): none on any page. Inline `style=` attributes: 0. `<style>` blocks: 0. Only inline script is the JSON-LD data block (type application/ld+json, not executable). That means a strict CSP without 'unsafe-inline' for scripts is possible except the JSON-LD (data blocks are not blocked by CSP).
- Only mailto link: `zac@warriorkingproductions.com`. No forms, no tel:, no other contact method.
- .htaccess: `Options -Indexes`, ErrorDocument 404 to /404.html, http to https 301 rewrite (checks `%{HTTPS}` and `X-Forwarded-Proto`, so no loop behind a proxy that sets the header), 13 old-WordPress `Redirect 301` lines, all targets exist (`/about.html`, `/contact.html`, `/services.html`, `/`). No redirect chain and no loop (targets are not themselves redirect sources). Headers inside `IfModule` (nosniff, SAMEORIGIN, Referrer-Policy); HSTS commented out on purpose.
- NOTE 6.1: if the host is behind a proxy/CDN that does NOT set X-Forwarded-Proto and reports HTTPS as off, the https rewrite could loop. Verify the first request after upload (offline, cannot be tested here; Apache rules were read, not executed).
- NOTE 6.2: old `/index.php/...` redirects are prefix matches (mod_alias Redirect) and the old WordPress `?query` URLs and wp-admin paths are not covered; not an error. No Content-Security-Policy header is set (optional hardening).
- robots.txt allows all and names the sitemap; sitemap lists only live pages, no 404.

## 7. Forbidden-content grep: PASS
Script `D:\WKP\scratch\wt\forbid.py` over every file in site\ (html, js, css, xml, txt). Zero hits for: Fiverr, Iraq, SDVOSB, Ian, Wrench, LLC, Wonka, chocolate, testimonial, placeholder, TBD, lorem, TODO, XXX, "coming soon", insert, em dash (U+2014, &mdash;, &#8212;), en dash, `$` anywhere, phone number patterns, `tel:`. "Veteran-owned" and "US Army veteran" appear (allowed). No empty price lines: services.html has no price text at all, and prices.json is all empty strings, which build.py (lines 44-47) leaves off the page.
Also no `.stub` placeholder element in the pages (class exists in CSS only).

## 8. Page weight: PASS with note
Bytes transferred per page, uncompressed, including CSS, JS, fonts, images actually referenced (favicon included):
| Page | Total |
|---|---|
| 404.html | 351,306 (html 505, CSS, fonts) (page uses CSS only) |
| about | 402,767 |
| contact | 402,427 |
| factory | 402,676 |
| frostcast | 404,260 |
| services | 405,728 |
| index | 419,499 |
Whole site folder: 540,343 bytes (about 528 KB). Components: html 505 B to 6.2 KB each, style.css 11.9 KB, site.js 1.0 KB, wkp-aperture.webp 37.0 KB, sword-crown.webp 14.9 KB, favicon 11.8 KB, fonts 104 KB + 108 KB + 125 KB TTF.
- NOTE 8.1: fonts are 337 KB of TTF (about 84 percent of every page). No woff2 and no compression or cache rules in .htaccess (no mod_deflate or mod_expires block). A page is still under 0.45 MB so this is a speed note, not a fault. Only the Cinzel font is preloaded.
- Weight figures are file sizes on disk; real transfer with gzip not measured (offline).

## Housekeeping
- Real site\ untouched (build output identical to the snapshot); nothing left in site\ besides the deployable files (`.htaccess`, 404, 5 pages + factory, css, fonts, img, js, robots.txt, sitemap.xml).
- One side effect to know: step 1 ran `build.py` against the real folder as ordered; it rewrote site\ with identical content.
- Not tested (offline, no deploy): real server behaviour of .htaccess, gzip, live YouTube embed after click, real phone and Safari or Firefox rendering (Edge only).
