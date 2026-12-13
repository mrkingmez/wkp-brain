# Etsy AI connection: can agents run the Etsy shops? (2026-12-11)

software-director. Research only. Nothing built, spent, signed up, posted or touched on the live shop.

**Short answer:** Yes for drafting, order and favorites reads and DRAFT listings through the official API with a free Seller App. No for traffic stats, buyer messages and review replies (the API has none). Zac publishes.

## 1. Official Etsy Open API v3 (retrieved 2026-12-11)

Sources: developers.etsy.com/documentation (intro, authentication, rate-limits, requests, listings tutorial, webhooks, Dev MCP page), all fetched 2026-12-11. Endpoint list read from Etsy's own OpenAPI file `https://www.etsy.com/openapi/generated/oas/3.0.0.json` (version 3.0.0, 108 operations, fetched 2026-12-11, copy in `scratch\etsyai\oas.json`). API Terms of Use: canonical `https://www.etsy.com/legal/api` returns 403 to automated fetch; read from the Internet Archive capture `https://web.archive.org/web/20261206094423/https://www.etsy.com/legal/api/` (capture 2026-12-06, page says "Last updated on Nov 5, 2026").

### 1.1 What the API can do (scope in brackets)
| Area | Operations found in the spec | Scope |
|---|---|---|
| Listings create | createDraftListing (POST), uploadListingImage, uploadListingVideo, uploadListingFile (digital download file), updateListingInventory, listing properties, translations | listings_w |
| Listings update | updateListing (PATCH): title, description, tags, price, state | listings_w |
| Listings read | getListingsByShop (includes draft, inactive), findAllActiveListingsByShop, inventory, images | listings_r, or none for public active |
| Listings delete | deleteListing | listings_d |
| Orders | getShopReceipts, getShopReceipt, transactions, payments, ledger entries; updateShopReceipt; createReceiptShipment (tracking) | transactions_r, transactions_w |
| Shop | getShop, updateShop, sections, shipping profiles, production partners, return policies | shops_r, shops_w |
| Reviews | getReviewsByShop, getReviewsByListing (READ ONLY) | none |
| Webhooks | event pushes to a public https callback URL (personal and commercial apps) | needs OAuth token |

### 1.2 What the API does NOT do (searched all 108 operation names for conversation, message, stat, reply)
- No buyer messages or conversations endpoint. Buyer messages stay manual.
- No review reply endpoint. Reviews can be read, replies are typed by Zac on Etsy.
- No traffic endpoint. ShopListing has `num_favorers` but no views or visits field (field list read from the spec). Etsy views, visits and conversion stay in the manual Friday file `data\etsy-manual-YYYY-MM-DD.md`, same as root CLAUDE.md says.
- "Shop stats pull" therefore means: orders, revenue (receipts, ledger), favorites per listing, listing inventory and state. Not traffic.
- The spec has no AI-disclosure field. createDraftListing takes `who_made` (i_did, someone_else, collective), `when_made`, `is_supply`, `production_partner_ids`. How Etsy's website AI/creativity disclosure maps to the API is NOT found in the spec; see section 3.
- A draft needs at least one image before it can be set active. Setting a draft to `active` publishes it ("Setting a `draft` listing to `active` will also publish the listing on etsy.com", spec text). A script that only calls createDraftListing and never PATCHes state leaves the listing unpublished.

### 1.3 Getting access (what Etsy requires)
1. Seller App: "Any seller with an active Etsy shop in good standing who doesn't already have an active app." Register via "Create a seller app" in the Developer Portal. "Eligible sellers are approved within minutes, with no manual review queue." (intro page).
2. Seller App access is own-shop only. "It cannot be used to access other sellers' private shop data or to build applications for the broader Etsy seller community." The table says Commercial use "Not permitted" for a Seller App: that row means building an app for other sellers. Running our own shop's tools is exactly what it is for.
3. Personal Apps can no longer be created (intro page). Commercial Access is a manual review and only for developers who already have an approved Personal App. We do not need it.
4. Registering gives a keystring and shared secret ("Your Apps" page). Every request needs header `x-api-key: keystring:shared_secret`. Private or write calls also need an OAuth 2.0 token.
5. OAuth: Authorization Code grant with PKCE (S256). Zac must approve in the browser at etsy.com/oauth/connect, once per scope set. Access token lasts about 1 hour, refresh token 90 days (authentication page). If the refresh lapses (nothing runs for 90 days) Zac re-approves. Scopes are the least needed: listings_r, listings_w, transactions_r, shops_r for our job. Leave out listings_d (delete) and transactions_w.
6. Redirect URI: must be registered exactly, and must be `https://` (docs: "must implement TLS and use an https:// prefix", and http fails to match). The docs do not say whether `https://localhost` is accepted. Open fact to test when Zac registers the app: whether a local script can receive the code. Route if not: register any https page Zac controls and copy the code from the browser address bar after approval (standard OAuth practice, not stated in Etsy docs).
7. Etsy also publishes an API testing policy (`etsy.com/legal/policy/api-testing-policy/169130941112`): returned 200 but not read; read it before any test against the live shop.

### 1.4 Rate limits and fees
- Limits are per API key: queries per second (QPS) and queries per day (QPD, rolling 24 hour window). The docs' header examples show 150 per second and 100,000 per day: these are example values in the documentation, NOT our limits. Our real limits appear in the Developer Portal after the app exists (docs: "You can see your application's current rate limits in the Developer Portal"). Our job (a few dozen calls a day) is tiny either way. 429 means wait for `retry-after`.
- Etsy states no fee for API access in the pages read. Creating "additional API keys to circumvent" limits is prohibited. Etsy "may condition" higher limits on "additional terms and/or charges" (ToU). Listing fees are separate: see section 3.

### 1.5 Etsy API Terms of Use: lines that touch AI agents (quoted from the 2026-12-06 capture, updated Nov 5, 2026)
Under the prohibited uses list, verbatim:
- "Use or promote the use of automated systems or browser extensions to access, analyze, or scrape the Etsy Site, the Etsy API or any Etsy data, including but not limited to Etsy listings, shops, or user profiles, unless expressly authorized in writing by Etsy; or"
- "Use the Etsy API to collect, scan, or otherwise request Etsy content for purposes of analytics, machine learning, training artificial intelligence models, licensing, or content removal, unless expressly authorized in writing by Etsy."
- "Use the Etsy API for purposes of transmitting spam or other unsolicited marketing communications, or to connect with any third-party advertising or marketing platform;"
- "Use the Etsy API for purposes of sending to Etsy Members order, shipping and tracking information, whether via email, text or otherwise, unless expressly authorized in writing by Etsy;"
- "Request more than the minimum amount of data needed from the Etsy API to provide Etsy sellers with the intended Application;"
- "Transfer or commercialize your access to the Etsy API, your API credentials, or Etsy Member content or data to any third party;"
- "Protect your API Credentials" section: the developer is responsible for the keys.
- Also: the Application must show "The term 'Etsy' is a trademark of Etsy, Inc. This Application uses Etsy's API, but is not endorsed or certified by Etsy." (our private tool, display it in the README).

Plain reading, and where the risk is:
- Our own agents calling the API to create drafts and read our own orders is the app's normal purpose (own-shop Seller App).
- The two quoted "automated systems ... analyze" and "analytics, machine learning" lines are broad. A literal reading could cover an AI agent that pulls shop data to analyze it. The same terms also create Seller Apps whose whole purpose is "tools, automations, reports, or workflows for your shop only" (intro page, Etsy's own words). The lines read as aimed at scraping and training data, but they say "analytics". Whether our stats pull falls under it is Etsy's call, not ours. The safe route is a written question to developer@etsy.com (the contact the ToU gives for rate limits and account issues). Only Zac sends it.
- Do not scrape the Etsy site or run browser automation on Etsy pages. The reels that show a browser agent clicking through Etsy are the high-risk kind.
- Do not send customers anything through the API (the ToU bars order and shipping info sends).
- Send Etsy data (orders, buyer names) to a hosted AI only with a minimum fields rule: pull receipts, strip buyer names and addresses before any agent sees them. Local-only storage.

### 1.6 Etsy's own Dev MCP server
`https://mcp.api.etsycloud.com/mcp` (Dev MCP Server page, 2026-12-11). Tools: learn_etsy_api, search_etsy_api, list_endpoints, get_endpoint, get_schema, list_guides, get_guide. The page says: "It does not call the Etsy API directly - it provides the spec knowledge your assistant needs to help you build integrations." No key needed. So it teaches an AI how to write code; it does not run a shop. It is safe to connect (docs only, no shop access). Not yet connected here, connecting is optional.

### 1.6b Our 3 a day, 8 a week cap
No Etsy page read so far publishes a daily listing cap (see section 3 for the Etsy policy search). The 3 a day and 8 a week cap is OUR own anti-suspension rule (ETSY\CLAUDE.md, re-set 2026-11-27 by Zac). Root CLAUDE.md and REFERENCE\LOCKS.md row 17 still say it expired 2026-11-15; ETSY\CLAUDE.md is newer, so the cap stands. LOCKS row 17 is stale: flagged to chief-of-staff. An API script must enforce the cap in code (counter file), because a script creates listings faster than a human can.

## 2. What the reels likely show (retrieved 2026-12-11; the reels themselves were not seen)

| Option | What it is | Cost | Safe? |
|---|---|---|---|
| Etsy Dev MCP server (official) | Teaches an AI the API spec. "It does not call the Etsy API directly." | Free, no key | Yes. Docs only. |
| Composio | Search of Composio tools (5 queries, 2026-12-11): NO native Etsy shop-management toolkit (no listing create, receipts, messages). Only GetAnyAPI read-only public-page tools (ETSY_SEARCH, SHOP, SHOP_LISTINGS from $0.90 per 1,000 requests, PRODUCT $1.87 per 1,000, bills our Composio wallet) and EverBee MCP (research, needs our own EverBee account, price not shown in Composio; roundups say about $29.99 a month, unconfirmed). This account has no Etsy connection (COMPOSIO_MANAGE_CONNECTIONS, 0 active). Side effect: that check may have logged an "initiated" record on the Composio side, nothing was authorized. | GetAnyAPI paid per call, EverBee paid | GetAnyAPI is scraper-style access to public pages, not our private shop. Skip it: the API ToU forbids automated scraping of Etsy data. |
| aserper/etsy-mcp | MIT, 17 stars, last push 2026-12-09, TypeScript. Not read in depth (auth and key storage NOT verified). | Free | Unknown until source is read. |
| BusyBee3333/etsy-mcp-2026-complete | 4 stars, 2 commits, claims 140+ tools, write and delete, official OAuth, plaintext env var tokens, one token covers payouts and deletes. | Free | Not recommended: thin history, broad powers. |
| jeffkimble/etsy-mcp-server | MIT, 0 stars, last push 2025-07-13. createDraftListing (physical only), updateListing, receipts. Image upload is an unimplemented placeholder. Plaintext token file. | Free | Stale, incomplete. |
| administrativetrick/etsy-mcp-server | MIT, 22 stars, read-only (7 tools), API key only. | Free | Read-only so it cannot damage the shop, but README inconsistencies. |
| Paid SaaS (second-hand price roundups, check vendor pages) | Vela about $19.95 a month, Alura about $11.99, eRank free to about $29.99, Marmalead about $19, EverBee about $29.99, ListifyAI about $9. | Paid | Not vetted; none needed for our plan. |
| Zapier, Make, n8n Etsy nodes | NOT researched (not reached). Treat as unknown. | Unknown | Unknown |

Repo facts (stars, license, push date) come from the GitHub API 2026-12-11. Only README level was read; no source was read, nothing cloned or run. Etsy removed the dropshipping integrations AutoDS, ShineOn and CShip because they "allowed sellers to create listings for mass-produced items" (second-hand, valueaddedresource.net).

Verdict: our own small script on the official API (Seller App, narrow scopes, tokens in environment variables, drafts only) is safer than any third-party Etsy MCP, and the Dev MCP helps our software-engineer write it.

## 3. Etsy rules for AI-made art and listings

IMPORTANT: Etsy's own policy pages (etsy.com/legal/creativity-standards and related) returned 403 to every automated route tried (direct, Internet Archive capture had no AI text, help pages). The quotes below are second-hand news summaries (Yahoo, TechCrunch, ppc.land, valueaddedresource.net, Digital Commerce 360) and are labelled (2nd). Etsy's primary text must be read by Zac in a browser before we rely on any line.
- Labels (2nd): Made by, Designed by, Handpicked by, Sourced by. "Designed by" is for "original designs by the seller (including seller-prompted AI art) offered as digital downloads or produced/printed by a third party." That is where our digital printables and Printify products belong.
- Disclosure (2nd): "Sellers must disclose within their listing description if an item is created with the use of AI." Disclosure is needed when AI makes the product itself. All our art is AI generated, so every listing needs the AI line.
- Production partner (2nd): "Sellers must disclose that an item is made by a production partner." Printify is a production partner. The API has `production_partner_ids` on createDraftListing and a getShopProductionPartners endpoint.
- Oct 22, 2026 tightening (2nd, ppc.land): "bot-generated listings without human involvement are not allowed", at least one "unaltered photo of the actual item against a real background" for physical goods, AI-assisted images "must accurately represent the item a buyer will receive", most digital downloads need visual previews, print-on-demand sellers using authorized stock mockups can continue. A Nov 7, 2026 update to Listing Image Requirements and proactive enforcement planned for early 2027 (2nd). Penalties: refunds for "materially different" items, shop removal for repeat violations.
- Cap: no published Etsy daily or weekly listing cap found. Our 3 a day, 8 a week is our own rule.
- Fees (primary, help.etsy.com/hc/en-us/articles/115014483627, 2026-12-11): $0.20 per listing, listings last four months, auto-renewal $0.20, transaction fee 6.5 percent. The $0.20 is charged when a listing is published, so drafts created by API are not published and the spec says activation is the publish step. Whether a draft itself costs anything is not stated; Etsy's page lists the fee per listing.
- Real exposure for our shop: "bot-generated listings without human involvement." A script that publishes AI listings with no human step is exactly the thing Etsy says it removes. Zac reviewing and clicking publish is the human involvement. Keep it.
- Not found: any Etsy statement about AI agents managing a shop through the API, beyond the Sept 2025 Instant Checkout in ChatGPT (2nd).

## 4. Risk and who does what

Suspension risk (honest): the risk is not the API; Etsy built it for seller tools. The risk is (1) AI listings published with no human check, (2) breaking the AI and production partner disclosure rules, (3) scraping or browser automation on Etsy, (4) misreading the "analytics, machine learning" and "automated systems" lines in the API terms, (5) a leaked token from a plaintext config.

| Agents can do (no Etsy login) | Zac only |
|---|---|
| Draft titles, descriptions, tags, AI and production partner lines | Create the Seller App on etsy.com/developers (about 10 minutes, $0) |
| Weekly batch plan inside 3 a day, 8 a week | Approve OAuth in the browser (once, and again if 90 days pass) |
| Build files and a draft-ready listing sheet | Publish every listing (click active) |
| (After yes) create DRAFT listings through the API, never active | Reply to reviews and buyer messages |
| (After yes) read orders and favorites into a local file, buyer names removed | Send the written question to developer@etsy.com |
| Draft review reply text for Zac to paste | Check the Etsy policy pages in a browser |
| Tell Zac when a token is about to lapse | Any paid tool |

## 5. Warrant-officer answer

Yes we can, in a smaller shape than the reels sell. The route that works:
1. Step 0 now, $0, no Etsy: agents keep drafting and Zac keeps uploading. This already works.
2. Step 1, Zac, about 10 minutes, $0: create a Seller App at etsy.com/developers (own shop, approved in minutes), copy the keystring and shared secret into Windows user environment variables. Tell us the redirect URL he registered.
3. Step 2, build, $0, about one session of software-director time: a small local Python tool on the official API v3: read active listings, orders and favorites into a local file, and create DRAFT listings with the AI line and production partner set. Tokens only in environment variables, scopes listings_r, listings_w, transactions_r, shops_r. Enforces the 3 a day cap in code. Never sets state active. Etsy's Dev MCP can be connected to help build it (docs only).
4. Step 3, Zac: reviews drafts on Etsy and clicks publish.
Time to first draft through the API: about two sessions after Zac creates the app. Money: $0 for the tool, normal $0.20 listing fees apply as now.
What does not work through the API: traffic stats, buyer messages, review replies. Those stay manual.
Do not use: third-party Etsy MCP repos with write access, GetAnyAPI scraping, any browser agent on Etsy.
Kingdom Planners: no shop exists yet, so nothing to connect. Whether one Seller App can cover a second shop is not verified.
Before step 3 builds anything: Zac reads Etsy's own policy pages (Creativity Standards, AI creations policy, Listing Image Requirements) in a browser, and optionally asks developer@etsy.com in writing whether an AI agent reading our own shop data and creating drafts is allowed under the Terms.

## Open items and limits
- Etsy primary AI policy text not retrieved (403). Section 3 AI lines are second-hand.
- Zapier, Make, n8n not researched. aserper/etsy-mcp not read.
- Redirect URI: localhost acceptance not documented, test at registration.
- Real rate limits appear only in the Developer Portal after the app exists.
- API testing policy page not read.
- LOCKS.md row 17 says the cap expired 2026-11-15; ETSY\CLAUDE.md (re-set 2026-11-27) is newer. Stale LOCKS row flagged to chief-of-staff.
