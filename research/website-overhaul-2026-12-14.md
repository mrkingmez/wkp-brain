# Website Overhaul Plan: warriorkingproductions.com
Date: 2026-12-14, updated 2026-12-15. Author: web-director. Audit is public view only. Nothing logged into, deployed, bought, posted or contacted.

## 1. The short answer
The live site is a 2019 to 2020 podcast and short-film portfolio. It loads and is on HTTPS, but it sells the wrong things, shows 2019 prices, and has an exposed admin name and an empty store.

Zac keeps his HostGator plan (hosting, domain and email all live there, sunk cost, and his wife's site is on the same account). The plan is never cancelled. Recommendation: a fresh rebuild as a five-page static site that deploys on that plan for $0 extra. The site leads with one offer, monthly editing for podcasters and churches, shows prices, and says veteran-owned in plain words. The local build in `D:\WKP\software\wkp-website\` was redesigned 2026-12-15 (Zac: the first draft looked AI-made): black, crimson, gold and steel from his three logos, an arrival animation, sports editing kept as a service, and switchable venture rooms (FrostCast on, Books and Latest off). Nothing is deployed. Do not cancel HostGator, do not touch nameservers or mail records. Back up the old site before any upload.

## 2. Public audit (retrieved 2026-12-15)

### What is on the site
| Item | Finding |
|---|---|
| Theme | BLDR 1.2.6 by ModernThemes (read from style.css). Page builder: SiteOrigin Page Builder 2.39.0 and SiteOrigin Widgets Bundle 1.77.1 |
| WordPress | Generator tag says WordPress 7.2 (so core is being updated, likely auto-update) |
| Other plugins seen in source or REST list | Easy Digital Downloads 3.6.9.1 (the empty Checkout cart), Jetpack and Jetpack Boost, PowerPress (podcast), MonsterInsights (analytics), WPForms (contact form), Akismet, Ultimate Social Media Icons, Simple Social Icons |
| Host | DNS nameservers are ns8245/ns8246.hostgator.com. Response headers show Apache plus an Endurance cache header (HostGator family). So the host is very likely HostGator. Account login NOT checked |
| Mail | MX record points to mail.warriorkingproductions.com, so email likely runs on the same host |
| Registrar, domain expiry | NOT AVAILABLE. RDAP lookup failed. Zac must check |
| Hosting renewal date and price | NOT AVAILABLE. Only Zac's HostGator portal shows it |

### Content and dates
- 25 pages, 11 posts. Newest post: 2020-05-13 ("So... What's Next?"). Newest content page: Heroes Never Die, 2020-05-13. The only 2023 items are the five Easy Digital Downloads checkout pages (empty store).
- Podcast "Zac's Film Odyssey": posts dated 2019-02-02 to 2019-03-23 (Eps 0 to 7), one update post 2019-09-15.
- Upcoming Projects says "two new short films... start production planning soon as we get more back to normal" (a 2020 sentence).
- Videos page says "small things I have worked on around the house" with three 2019-era demo clips ("The power of the SNAP!", "Logo Reveal", "orb").
- About says "one person on staff with others on retainer" and "we will be launching a Podcast". The podcast launched and ended in 2019.
- Services page typo "Serivces" is in the page title and the menu.
- Prices on the live site: Promotion videos from $300, Actor reels $150, Transcribing from $50, others "contact for pricing".
- Public phone number on the Contact and Videos pages. Zac decides whether to keep it public.
- Clients page lists New Passion Church, Work the System (Josh Fonger), The Puck Stops Here. Whether these are still current clients is NOT VERIFIED.
- Pages with no obvious menu link but live: Social Media Marketing, Clients, CR Beer League (a 9-video Red Wings beer-league gallery), Promotion Videos, Actor Reels Creations, Heroes Never Die, Reflections (short horror film, points to "Wages of Cine" channel and a "future" WKP channel).
- Draft or leftover pages: Recommenddations (typo), Writing, Store, Work Request.

### Do the old videos and podcast still play?
| Item | Result |
|---|---|
| 7 YouTube embeds (3 on Videos, 1 sports mixtape, 1 promo, 2 actor reels) | All 7 return valid oEmbed data, so the videos exist. Channel is youtube.com/@mrkingmez (author "Zachary King"). Actual playback in a browser NOT tested |
| Podcast Ep 1 MP3 (Blubrry) | HTTP 200, audio/mpeg, 20 MB. Works. Other episodes not each tested |
| Apple Podcasts link | 200, show page present |
| Spotify show link | 200 (page loads; whether the show is still listed NOT verified) |
| Stitcher link | DEAD. Redirects to a Pandora page (Stitcher shut down) |
| Google Play Music link | DEAD (service discontinued; link not fetched, known shutdown) |
| Facebook page link | 200, redirects to a current page URL |
| Fiverr mrkingmez | 200 |
| newpassionchurch.com | 406 to a script request (blocked bots). NOT verified either way |
| workthesystem.com link | 200 (lands on the site home, not the old person page) |

### Technical and SEO
| Check | Result | Fix needed |
|---|---|---|
| HTTPS | Valid Let's Encrypt cert, expires 2027-02-24 | Fine |
| HTTP to HTTPS redirect | NONE. The http:// address serves the page with 200 | Yes |
| HSTS, security headers | None seen (no Strict-Transport-Security, X-Frame, CSP) | Low priority |
| Mobile viewport tag | Present (width=device-width). Actual look on a phone NOT tested | Check by eye |
| Page weight | Home HTML 74 KB (20 KB gzipped). First-party and wp.com image/CSS/JS about 1.3 MB. Third-party scripts (Jetpack, analytics, social icons) not counted. Load time 0.38 s for the HTML | Acceptable |
| Title tag | "Warrior King Productions" only. No keywords, no location | Yes |
| Meta description | None on the home page | Yes |
| Open Graph | Present but image is a 2019 cover, og:image URL is http, alt empty | Yes |
| Structured data (schema) | None found (no ld+json) | Add LocalBusiness or ProfessionalService |
| sitemap.xml and wp-sitemap.xml | Both work (WordPress core sitemap: posts, pages, categories, users) | Fine now, rebuild after |
| robots.txt | Blocks only /wp-admin/. Points to the sitemap | Fine |
| Users list exposed | REST API and users sitemap list the admin user "WKPadmin" | Gone with a rebuild |
| Image alt text | 1 image on the home page with no alt | Minor |
| Broken links | Two dead podcast directories (Stitcher, Google Play). No broken internal link found in the 18 pages fetched. A full crawl was not run | Remove dead links |
| Empty store | Checkout page shows "Your cart is empty", EDD with no products | Remove from menu |
| Fiverr and contact | WPForms form is on the Contact and Freelancer pages (embed text shows as shortcode in the text extract; the form itself NOT tested, nothing submitted) | Replace |

Not tested: real mobile rendering, form delivery, Google Search Console, Google Business Profile, analytics numbers (MonsterInsights/Jetpack data needs a login), search rankings.


## 3. Platform decision (Zac 2026-12-15: HostGator hosting, domain and email stay, sunk cost)

### Recommendation: fresh rebuild as a static site on the existing HostGator plan, $0 extra
HostGator already serves the domain, the mail and the files. Keep the account. Do not cancel, do not touch nameservers or mail records. Only the files in public_html change.

Static files, not a clean WordPress, for these reasons:
1. The job is five pages and an email link. A WordPress install adds a login page, a database, plugins and updates for no gain.
2. Security fixes come with the design. The exposed admin user "WKPadmin" disappears (no WordPress), the empty store and the old BLDR theme go with the old files, and the http to https redirect ships as a rule in the build's `.htaccess`.
3. Nothing to patch. No plugin, theme or core updates, so nothing to rot after Zac walks away.
4. Agents build and edit it from the repo, matching how Zac runs everything else. Cost stays $0.
5. Fast: pages are a few KB, one stylesheet, no outside scripts or fonts.

Counter-argument kept: WordPress lets Zac edit in a browser. Answer: edits are rare and an agent makes them in minutes. If Zac ever wants click-to-edit, a clean WordPress on the same plan is still available later.

Hosting renewal price and date stay NOT AVAILABLE (only Zac's HostGator portal shows them) but no longer matter for this decision. Other platforms priced earlier (Carrd $19 a year, Squarespace, Wix) are dropped: they cost money for no gain on a plan Zac already pays for.

### Risks and handling
1. EMAIL. zac@warriorkingproductions.com and the KDP login depend on the domain's mail records. Handling: nothing in the build touches DNS, nameservers or MX. Replacing files in public_html should not affect mail, but this is not tested: Zac sends a test email to and from the address right after upload.
2. HER SITE. Zac's wife's site shares the account and may be an add-on domain with its folder inside public_html. Never delete or replace public_html as a whole. Replace only the warriorkingproductions.com files, check the add-on domain list in cPanel first, keep any `.htaccess` lines her site needs, and after upload confirm her site still loads.
3. BACKUP FIRST. A full account backup (covers both sites) and a copy of the warriorkingproductions.com files before any file is removed (steps in the build's `notes\INTERNAL-NOTES.md`, from HostGator's public help article read 2026-12-15).
4. OLD URLS. The main old addresses (all under /index.php/) are mapped with 301 redirects. Old dated posts are not mapped and show the 404 page.
5. `.htaccess` behavior on Zac's HostGator plan is untested (Apache seen in headers, mod_headers not confirmed). Check http to https redirect after upload.
6. Contact is a mailto link only. No form, so no spam-form to maintain. Zac can add a form later.

## 4. Sitemap and page-by-page content (redesign 2026-12-15)
Concept from Zac: a creativity company (video, audio, animation, what comes next), the new royalty on the block, a look into the factory without giving away the secrets, a golden-ticket feel, no Wonka name. Devils-advocate rulings: `research\devils-advocate-website-2026-12-15.md` and `research\devils-advocate-website-redesign-2026-12-15.md` (GO WITH CHANGES, changes applied: one ticket only, a plain line on Home saying what is edited and for whom, a short arrival, Cinzel only for the wordmark and headlines).

| Page | Purpose | One action | Claims needing a source |
|---|---|---|---|
| Home | Arrival, what is sold, the rooms list | Email Zac, See services | veteran-owned and US Army veteran (ME.md) |
| Services | Single episode edit, Podcast Starter, Podcast Plus, Church Weekly, Sports editing, price slots | Email with the package name | prices (Zac's, empty) |
| The Factory | The rooms hub. Appears only if a room is on | Enter a room | none |
| Room: FrostCast (ON) | Weekly show, last five episodes with click-to-play | Watch | EP 123 to 119 verified live 2026-12-15 (YouTube oEmbed) |
| Room: Books (OFF) | Zac's books, needs real titles and links | Open a book | titles, links (Zac) |
| Room: Latest (OFF) | The newest finished piece | Open it | the piece (Zac) |
| About | Veteran-owned, Grovetown, who is behind it | Email Zac | Grovetown, Augusta area |
| Contact | mailto only | Email | none |

Rooms are controlled by `ventures.json` (enabled true or false) and rebuilt with `python build.py`. An off room is not built: no page, menu link, door or sitemap line. Private ventures (trading, Fawn Forest, PAWS) have no room. Each room shows the product and the feel, never prompts, tool settings, pipelines or client names.

Dropped: shop and checkout, old posts, podcast archive, Actor Reels, Social Media Marketing, Clients page, CR Beer League, Reflections, Heroes Never Die, Upcoming Projects, Etsy, KDP and WWD sales content, the Fiverr link, phone, forms, testimonials, client names, Ian, old 2020 sports prices.

Copy: marketing-director brief (`copy\marketing-brief.md`), script-room pages (`copy\pages.md`, `copy\rooms.md`), slop_check exit 0. Image prompts for five pictures are written (`copy\image-prompts.md`), nothing generated.

## 5. Build plan and status

| Step | Work | Status |
|---|---|---|
| 0 | Zac confirms HostGator login works and mail is on it (he has said so) | Zac told us 2026-12-15 |
| 1 | Devils-advocate ruling | DONE, fix list applied |
| 2 | Marketing brief, then script-room page copy, slop check | DONE |
| 3 | Local build in `software\wkp-website\` (five pages, CSS, robots, sitemap, 404, `.htaccess`, `build.py`, `prices.json`) | DONE, local only |
| 4 | software-tester pass (links, mobile widths, speed, accessibility, real-browser check) | Report at `software\wkp-website\reports\tester-report-2026-12-15.md` |
| 5 | qa-director pass | Verdict in `logs\qa\2026-12-15-wkp-website.md` |
| 6 | Zac sets prices (WEB-2026-12-15-01), decides the open items, previews on the main PC | Zac |
| 7 | Backup of the old site in HostGator (Zac) | Zac, before any upload |
| 8 | Zac uploads the contents of `site\` into the warriorkingproductions.com folder only, tests email, checks redirects, confirms his wife's site still loads | Zac |
| 9 | Search Console and sitemap submit, check at 2 and 6 weeks | tracking-director, Zac verifies ownership |

Time not measured. Cost $0 extra.

## 6. Only Zac can do
- Set prices (including sports editing), decide Ian, phone, samples, entity, trust facts, voice, the crown image, and supply Books titles and the EP 124 link (decisions WEB-2026-12-15-01 to -10 in `logs\DECISIONS.md`).
- Back up the old site in HostGator, upload the files, test email.
- Search Console ownership.

## 7. Not available or not verified
- Hosting plan, renewal price and date, registrar and domain expiry: NOT AVAILABLE (logins not allowed, RDAP failed).
- `.htaccess` behavior and mod_headers on the host, real phone rendering, real browser check, mail after upload: NOT TESTED.
- Whether the old Clients page businesses are current, and whether the Spotify show is live: NOT VERIFIED (not used on the new site).
- No software-tester, qa-director or marketing-director judgment pass yet.

## Sources (retrieved 2026-12-15)
- warriorkingproductions.com pages, wp-json, sitemap.xml, robots.txt, theme style.css (curl); YouTube oEmbed; public DNS
- HostGator help article, how to generate or download a full backup: https://www.hostgator.com/help/article/how-to-generatedownload-a-full-backup
- Business rebuild brief: `research\business-rebuild-2026-12-14.md`
