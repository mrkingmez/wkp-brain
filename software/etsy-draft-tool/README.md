# Etsy draft-only tool (offline skeleton)

The term "Etsy" is a trademark of Etsy, Inc. This Application uses Etsy's API, but is not endorsed or certified by Etsy.

Status 2026-12-12: built and tested OFFLINE only. It has never contacted Etsy. No app, key or token exists yet.

## What it does
- Creates DRAFT listings (never active, never deleted), reads draft listings, reads orders with buyer names, emails and addresses removed.
- Enforces 3 new drafts a day and 8 in any 7 days, counted in `cap-counter.json` (no secrets in it).
- Requires the AI disclosure line in every description, 140 character titles, 13 tags of 20 characters, no em dashes.
- Scopes: listings_r, listings_w, transactions_r, shops_r. Nothing else.

## Run it (dry run, fake answers, safe)
1. Open PowerShell. Type: `cd D:\WKP\software\etsy-draft-tool`
2. Tests: `C:\Users\kingz\AppData\Local\Programs\Python\Python312\python.exe -m unittest -v`
3. Fake draft: write a JSON file with title, description (must contain the AI line from `etsy_draft_tool.py`), price, quantity, taxonomy_id, tags, then run `python etsy_draft_tool.py create --file draft.json`
4. Check the cap: `python etsy_draft_tool.py cap`

## Going live (only after Zac does his steps; not done)
1. Zac creates the Seller App under kingzpotus@gmail.com and approves OAuth (ETSY-2026-12-11-01).
2. Zac says yes to drafts (ETSY-2026-12-11-02).
3. Set user environment variables ETSY_KEYSTRING, ETSY_SHARED_SECRET, ETSY_ACCESS_TOKEN, ETSY_SHOP_ID and ETSY_ALLOW_LIVE=1. Then run with `--live`.

## Known limits
- Access token lasts 1 hour. Token refresh and the OAuth sign-in step are NOT built (needs the real app and the redirect address).
- Image and digital file upload are NOT built. A draft needs an image before Zac can publish it, so Zac adds the image on Etsy.
- Live request code (`LiveTransport`) is written from the docs and never run. Field names for createDraftListing come from Etsy's OpenAPI file of 2026-12-11.
- Whether Etsy's API terms allow an AI agent to read shop data is the open question in the draft email.
- Cost to run: $0. Normal $0.20 listing fee applies only when Zac publishes.
