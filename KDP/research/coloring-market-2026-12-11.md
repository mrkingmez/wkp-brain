# Coloring book market and KDP rules, retrieved 2026-12-11
Analyst: market-research, for kdp-director. Internal input file.

## STATUS: MARKET PULL BLOCKED. RULES PULL DONE.
No Amazon competitor data was retrieved. No comps, no prices, no page counts, no BSR, no review counts, no result counts, no review complaints. Nothing below in the market section is a measured number. Verdicts are PROVISIONAL (inference only) until the comp pull is done.

### Routes tried for Amazon data
1. claude-in-chrome, Windows browser (Browser 2, deviceId 761e3ae3..., in use). Navigate to amazon.com search and to amazon.com home, two tabs, 3 tries: every one returned "Claude cannot access this site." The 12-02 job read Amazon in this same browser, so the extension block is new since then (cause not known; likely a site permission in the extension). I did not try to get around it by spoofing or by fetching Amazon from a different page.
2. WebFetch of an Amazon search URL: HTTP 503.
3. WebSearch: no Amazon rank data surfaced.
4. Composio: search found JUST_ONE_API_AMAZON_SEARCH_PRODUCTS, ..._GET_PRODUCT_DETAIL, ..._GET_PRODUCT_TOP_REVIEWS, ..._GET_BEST_SELLERS (connection active, "Estimated $0.014 per successful request", billed to Zac's Composio wallet). NOT CALLED: it costs money and the brief said no spending. About 40 calls (4 themes x search + 8 comps + reviews) would be roughly 0.56 dollars by that estimate. That is the fastest way through. Needs Zac's yes.
5. Amazon autocomplete (completion.amazon.com) via WebFetch worked. Note: WebFetch passes the result through a small model, so strings are as it reported them.

### Way through (for Zac or kdp-director)
- Option A: Zac says yes to the Composio Amazon tools, about 0.014 dollars a call, estimated 0.50 to 1 dollar total. I run it and fill every field.
- Option B: Zac re-enables Amazon for the Claude Chrome extension (site permission), then I rerun the 12-02 method at no cost.

## Keywords (Amazon autocomplete, Books dept, 2026-12-11). Shows what people type, NOT volume.
- "bible coloring book" prefix returned: bible coloring book; bible coloring book for women; bible coloring book for kids
- "christian coloring book" prefix returned: christian coloring books for kids; christian coloring books for adults; christian coloring books; christian coloring book; christian coloring books for women
- "scripture coloring" returned: scripture coloring books
- "coloring book for veterans" returned: coloring book for veterans
- "adult coloring book stress" returned: adult coloring book stress reliever
- "animal coloring book for kids 4-8" returned: animal coloring book for kids 4-8 color by number
- Observed: Bible and Christian have both adult/women and kids demand phrases. "for veterans" exists as a typed phrase (only the prefix echoed back, so weak). "color by number" attaches to kids animals (idea for a bonus feature).

## Market evidence from secondary sources (vendor blogs, unverified, directional only)
- A vendor blog (kdpbuilder.com) claims the Amazon coloring market has over 100,000 active titles. Unverified.
- Vendor blogs say narrow themes beat broad ones, and that licensed characters dominate kids coloring at big publishers (so animals and Bible heroes must not look like a licensed mascot).
- Vendor blogs (kdpeasy.com, inkfluenceai.com, bookcoverslab.com, kdpbuilder.com) name 8.5x11 and 8.5x8.5 as the common trims for coloring books. Inkfluence says about 40 designs with blank backs gives about 82 pages. Vendor claims, not retrieved from Amazon.
- Publisher listings show Beauty in the Bible (Paige Tate, Penguin Random House) as an established adult Scripture coloring title, premium edition 80 pages (penguinrandomhouse.com, listing page). Eden (UK) marks a Psalms adult coloring book as a bestseller. Walmart and AbeBooks list many Scripture coloring titles. This shows the adult Scripture lane has traditional-publisher competition. No rank or review numbers retrieved.
- Complaint patterns (secondary, vendor blogs plus one seller forum note): marker bleed-through on thin white paper is the most-cited one-star cause; fixes named: single-sided layout (blank back page), "best with colored pencils or light markers" in the description, no heavy black fills on groundwood. Tiny detail, blurry or gray lines, repeated images, wrong age level: NOT RETRIEVED from reviews. AI-art or spam complaint patterns: NOT RETRIEVED.
- Cover and A+ content of top sellers: NOT RETRIEVED.

## Per-theme view (PROVISIONAL, inference, no comp data)
| # | Theme | Crowding | Verdict (provisional) |
|---|---|---|---|
| 1 | Adult Scripture and Peace | INFERRED crowded at the top (Paige Tate and others exist), but autocomplete shows steady typed demand | GO WITH CHANGES: needs a narrow hook (one verse per page, public domain text only) and single-sided pages |
| 2 | Adult Veteran Decompress | Only one autocomplete echo, so demand is thin or phrased differently. Fits Zac's brand and audience | GO WITH CHANGES: test with eagles, mountains, flag; no medical words; check 12 comps first |
| 3 | Kids 4 to 8 Bible Heroes | Autocomplete has "bible coloring book for kids" | GO WITH CHANGES: big simple outlines; avoid look-alike art of licensed characters |
| 4 | Kids brave animals vs second Bible set | "animal coloring book for kids 4-8 color by number" exists; animals are the larger general market (INFERRED) and also more crowded | Not decidable without comps. Lean Bible set 2 for brand fit, animals for reach |
Provisional build order (INFERENCE, rerun after the comp pull): 3, 1, 2, 4. Reason: kids Bible and adult Scripture share the same public domain text and audience, and one pipeline serves both; veteran is lowest evidence. Do not treat this as measured.

## RULES (retrieved 2026-12-11 from KDP help pages)

### (a) AI-generated content and low-content
- Page: https://kdp.amazon.com/en_US/help/topic/G200672390 (Content Guidelines, contains the AI section). Retrieved: you must tell KDP about AI-generated content (text, images, translations) when you publish a new book or republish an edit. AI-generated images include cover and interior images and artwork. Content that is AI-generated stays AI-generated even after substantial edits. AI-assisted (you made the work and used AI to edit, refine, brainstorm) does not need disclosure. You stay responsible for the content guidelines and IP. The page sets no cap on titles. So: coloring pages made by an image model are AI-generated and MUST be disclosed.
- Page: https://kdp.amazon.com/en_US/help/topic/GGE5T76TWKA85DJM (Low-content). Retrieved: coloring books are listed under "Not Generally Low-Content." Low-content books are not eligible for the free KDP ISBN. So a coloring book is NOT low-content, and it CAN get the free KDP ISBN (paperback). Exceptions may exist per the page. Also https://kdp.amazon.com/en_US/help/topic/G201834170: free ISBN is paperback and hardcover only, usable only on KDP.

### (b) Interior and print
- Page: https://kdp.amazon.com/en_US/help/topic/G201834170 is the ISBN page; print options page is https://kdp.amazon.com/en_US/help/topic/G201834180 (fetched as "Print Options"). Retrieved: paperback black ink on cream, white or groundwood; premium and standard color on white. Ink type is locked after publication. Paperback custom trim width 4 to 8.5 in, height 6 to 11.69 in. Groundwood costs about 5 percent less per page.
- Margins and page limits: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 and https://kdp.amazon.com/en_US/help/topic/G201857950. Retrieved: 24 to 150 pages: inside margin 0.375 in; outside, top and bottom at least 0.25 in without bleed, 0.375 in with bleed. 151 to 300 pages: inside 0.5 in. Minimum 24 pages. Black ink white paper maximum is 590 pages for 8.5x8.5 and 8.5x11.
- Bleed: https://kdp.amazon.com/en_US/help/topic/G201834260. Interior bleed is optional; with bleed add 0.125 in to width and 0.25 in to height, art must extend 0.125 in past trim. Cover always needs bleed.
- Images: https://kdp.amazon.com/en_US/help/topic/G202169030. Minimum 300 DPI at 100 percent size; below 200 DPI counts as low resolution; flatten to one layer; black and white images print black and white in either ink choice.
- Gray fill: the 10 percent minimum gray fill figure came from search result text attributed to KDP guidance (not on the images page I fetched); third-party inkfluenceai.com also says 10 percent. Treat as likely but confirm on KDP's page. Line weight 0.75 pt minimum is third-party only.
- Single-sided: KDP has no single-sided print option; the common method is a blank page behind each design (third party: inkfluenceai.com/kdp-coloring-book-requirements, page count = 2 + 2 x designs; no more than 4 blank pages in a row mid-book and 10 at the end, third-party, verify).
- Most coloring books use no bleed and the exact trim size (third party).

### (c) Bible text
- Public domain in the US (Bible Gateway and the WEB FAQ at ebible.org, via search summary): KJV, ASV, WEB (World English Bible, dedicated to public domain; the name WEB is a trademark), Darby, Douay-Rheims 1899, Young's Literal. KJV is under a Crown patent in the UK only. Sources: https://www.biblegateway.com/support/KA-01477, https://ebible.org/web/webfaq.htm (search result pages, not fully read).
- Copyrighted: NIV, ESV, NLT, and others. Commonly cited allowances (secondary, not verified from publisher pages): NIV and NLT 500 verses if under 25 percent of the work; ESV one source says 1,000 verses and bars use of a complete book. A coloring book of verses is mostly Bible text, so use KJV, WEB or ASV only. Check the publisher page if you ever want a copyrighted translation.
- KDP side: https://kdp.amazon.com/en_US/help/topic/G200672390 says public domain content is allowed, but undifferentiated copies of public domain titles are not allowed if a free version is already in the store. A coloring book with original art plus verse text is not an undifferentiated copy. Say so in the listing.

### (d) Characters, trademarks, health claims
- Same Content Guidelines page G200672390: content must not violate copyright, trademark, brand, privacy, publicity or other rights; the guidelines apply to title, cover and description; "descriptive content meant to mislead customers" is not allowed. Characters and brands are only covered by those general lines.
- Health claims: the KDP page I fetched has NO line on health or medical claims. NOT RETRIEVED from KDP. Policy answer: avoid "treats", "cures", "PTSD", "anxiety therapy" in title, subtitle and description; use "relaxing", "calm", "unwind". This is a safe-practice rule, not a KDP-quoted rule. Amazon's separate product-detail-page rules were not fetched.

### (e) Titles, keywords, categories
- Page: https://kdp.amazon.com/en_US/help/topic/G201097560. Retrieved: the title field holds only the real title as on the cover; title plus subtitle under 200 characters; no repeated generic keywords like "gifts" or "books", no "bestselling" or "free", no reference to other titles or authors; keywords 2 to 3 word phrases, no other authors, no sales rank, no misleading terms; up to three categories; cover title, subtitle and author must match metadata; covers that closely copy another book's layout or color scheme are listed as misleading.
- Categories: https://kdp.amazon.com/en_US/help/topic/G200652170. Up to three categories. Coloring-book browse paths for adult, kids, religious and military are NOT listed on that page and I could not retrieve them (Amazon blocked). Children's categories use reading ages 0 to 2, 3 to 5, 6 to 8, 9 to 12. Pick from the live category list in the KDP dashboard.

## NOT RETRIEVED (checklist)
Top-20 competitor counts, 8 to 12 comps per theme, prices, page counts, trims, review counts, ratings, BSR, publication dates, price bands, one-sided vs two-sided shares, cover and A+ patterns, 1 to 3 star complaint patterns, AI-art complaint patterns, coloring browse paths, KDP health-claim line, KDP gray-fill page.

## Sources
KDP help pages listed above (retrieved 2026-12-11). Amazon autocomplete, 2026-12-11. Secondary: penguinrandomhouse.com Beauty in the Bible listing; kdpbuilder.com, kdpeasy.com, inkfluenceai.com, bookcoverslab.com (vendor blogs, unverified); biblegateway.com, ebible.org.
