# Site terms check: Forex Factory, Capitol Trades, "Liquid trading"

Ordered by trading-director for Zac. All pages read or attempted 2026-12-08. Free routes only, no sign-ups, no logins, no spoofed user agents. This is a plain-words reading, not legal advice.

## Bottom line

| Site | What it is | Person reading it in a browser | Our code or agents pulling from it | Reuse or republish |
|---|---|---|---|---|
| Forex Factory | Information (calendar, news, forum) | Free to view | Do not. Terms page blocked us (403); no permission found | Reported as prohibited without written consent |
| Capitol Trades | Information (Congress trades, run by 2iQ Research) | Free to view | Do not. Site blocked us (429, then 403) | NOT RETRIEVED. Treat as not allowed |
| House Clerk files | Official source | Allowed | Existing skill reads them; legal use limits apply | No commercial use (federal law, news media excepted) |
| Senate eFD | Official source | Person must tick the agreement | Do not automate the agreement | Same federal limits |
| Liquid (liquid.trade) | Trading app, front end to Hyperliquid and other venues | Personal viewing allowed | Banned: no automated access | Banned |
| Hyperliquid (app.hyperliquid.xyz) | Exchange interface, not a news source | US persons are barred from accessing or using it | Do not | Not an option for Zac |

## 1. Forex Factory (forexfactory.com)

**Free offering:** economic calendar, news, forum, market data pages. Seen only through search listings. Field list from the live site: NOT RETRIEVED.

**Terms page:** https://www.forexfactory.com/notices. **NOT RETRIEVED.** WebFetch returned 403. One plain curl returned 403 with a "Just a moment..." bot challenge. robots.txt loaded (200) and holds only a sitemap line, so it grants nothing.

**What search results report the page says (secondhand, wording NOT verified):** content belongs to Fair Economy, Inc.; copying, republication or redistribution of it, including calendar schedules and specs, is prohibited without prior written consent; the calendar database is named as protected. No exact sentence can be quoted. Whether it says anything about private automated reading: NOT RETRIEVED.

**Weekly export:** forum posts and third-party tools describe a weekly file named ff_calendar_thisweek (JSON, XML, CSV, ICS) hosted on nfs.faireconomy.media. A forum post (August 2024, via search) reports a limit of 2 downloads per 5 minutes. No official documentation page and no terms attached to the export were found. I did not download it, because the terms that appear to govern it could not be read.

- Cost: viewing is free. Paid options: NOT RETRIEVED.
- Rate limit: only the forum figure above, unverified.
- Freshness and reliability: NOT AVAILABLE (nothing pulled).
- Sample: NOT AVAILABLE.

**The way through:** Zac reads the calendar in his own browser. He can open the notices page himself and paste the text, or ask Fair Economy for written permission to use the weekly file. For code, use official publishers instead:

| Official source | Result today | Sample retrieved |
|---|---|---|
| Federal Reserve FOMC calendar, https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm | 200 | "2026 FOMC Meetings January 27-28 ... March 17-18*" |
| BEA release schedule, https://www.bea.gov/news/schedule | 200 | "December 23 8:30 AM ... GDP (Third Estimate), Industries, Corporate Profits ... 3rd Quarter 2026" |
| BLS schedule file, https://www.bls.gov/schedule/news_release/bls.ics | 403 to our script | NOT AVAILABLE; open in a browser |

Their terms of use were not read in this job; read them before building on them. They give US release times only, not Forex Factory's forecasts or impact ratings.

## 2. Capitol Trades (capitoltrades.com)

**Free offering:** 2iQ Research describes it as a free platform tracking politicians' trades, with website history limited to the past three years (search results of 2iQ pages). Field list from the live site: NOT RETRIEVED.

**Terms:** NOT RETRIEVED. https://www.capitoltrades.com/terms-of-use returned 429 to WebFetch, then 403 to curl; robots.txt also 403. The real address of its terms page was not confirmed.

**Related only:** 2iQ Research's own website terms, https://www.2iqresearch.com/terms-of-use (read 2026-12-08 through WebFetch's reader, undated). They list as restricted: "Accessing the Content of our Service systematically and/or automatically", and say the customer agrees "to not provide any part of our Content or sections of our Service to others." The page does **not** name capitoltrades.com, so it is a warning sign, not proof.

- Official free API or export: none found (third-party articles say there is no public API).
- Cost: free to view. Rate limits, freshness: NOT AVAILABLE.
- Reliability: the repo's trader-pelosi skill records that Capitol Trades showed Pelosi trade dates one day earlier than her filings. Not rechecked here.
- Sample: NOT AVAILABLE.

### Clean official alternative

**House Clerk:** https://disclosures-clerk.house.gov/FinancialDisclosure (200).
- Access: yearly index ZIP at `https://disclosures-clerk.house.gov/public_disc/financial-pdfs/<YEAR>FD.zip`, each report a PDF at `.../public_disc/ptr-pdfs/<YEAR>/<DocID>.pdf`. Free, no key. No published rate limit seen.
- Fields in the index: name, district, filing type, year, filing date, document ID. Trade details (owner, asset, ticker, buy or sell, trade date, amount range) are inside each PDF.
- Freshness: reports may be up to 45 days after the trade. Index rebuilt about daily (skill's note of 2026-10-13).
- Reliability: it is the source filing. Parsing PDFs can miss rows; scanned paper filings need reading by eye.
- Sample retrieved (one download of 2026FD.zip, 67,323 bytes):

```
2026-12-04  Hon. Mike Kelly       PA16  P  doc 20037961
2026-12-04  Hon. Lloyd Doggett    TX37  P  doc 20037960
2026-12-04  Hon. Greg Steube      FL17  P  doc 20035057
2026-12-03  Hon. Sam T. Liccardo  CA16  P  doc 20037958
```

**Senate eFD:** https://efdsearch.senate.gov/search/home/ (200, home page only; agreement not accepted, no reports searched). Quoted from that page:

> "It shall be unlawful for any person to obtain or use a report: for any unlawful purpose; for any commercial purpose, other than by news and communications media for dissemination to the general public; for determining or establishing the credit rating of any individual; or for use, directly or indirectly, in the solicitation of money for any political, charitable, or other purpose."

The page states a civil penalty of up to $10,000. The same rule is in current law at 5 U.S.C. 13107(c), https://www.law.cornell.edu/uscode/text/5/13107 (read as a summary), and as I read it covers these disclosure reports generally, House included.

**Flag for trading-director:** whether using these reports to pick one's own trades counts as "commercial purpose" was not determined. Selling alerts or a feed built on them clearly needs a lawyer first. The trader-pelosi SKILL.md mentions the Senate agreement but does not state this limit. Skill read, not changed.

## 3. "Liquid trading"

| Candidate | Confidence it is what Zac meant | Note |
|---|---|---|
| Liquid, https://www.liquid.trade (tryliquid.xyz was the address I tried; it redirected here) | Medium to high | Page title "Liquid Trading". Trading app built on Hyperliquid, fits the Hyperliquid-branded screenshots |
| Hyperliquid, https://app.hyperliquid.xyz | Medium to low as the name he meant; it is the exchange underneath | Brand on his screenshots |
| Former Liquid exchange (liquid.com), Liquid Brokers, liquidmarkets.org | Low | Liquid's footer says it is not affiliated with any of these three. Not checked further |

I did not see Zac's screenshots or the Instagram post. **Next step:** trading-director checks the screenshots or post for the app name, logo or address. Only if that does not settle it, queue the question in logs\DECISIONS.md.

### Liquid (liquid.trade)

Terms: https://www.liquid.trade/termsofservice, "Last updated: 09/17/2026". Operator in the page footer: LiquidX AI, Inc., Jersey City, NJ. Footer says crypto perpetuals support up to 40x multipliers.

- **Information or exchange:** a trading front end. "We do not operate any exchange, designated contract market, swap execution facility, broker-dealer, introducing broker, futures commission merchant, clearing organization, sportsbook, gaming platform, or prediction-market venue." Orders go to outside venues.
- **Automated access:** banned. "You may not “screen scrape” or otherwise use any automated means to access the Services or collect any information from the services, except to index the public-facing portions of the Services for a search engine."
- **Reuse:** "You may view content in the Services for your own personal use subject to restrictions set in these terms and conditions." and "You may not redistribute content from the services unless such content is specifically designated for redistribution." Copying and republishing are also barred.
- **US residents:** the eligibility list I found does not name the United States (it names Crimea, Cuba, Iran, North Korea, Syria and other embargoed places; age 18 or over). That is **not** a clearance. The terms also say third-party venues apply their own eligibility rules, bar use where it would break local law, and ban VPNs used to get around restrictions. Its Hyperliquid route points at a venue whose own interface bars US persons. Whether a US resident may lawfully trade perpetuals through it: NOT DETERMINED.
- Free access: the site shows Learn, Events Calendar, Docs and market pages. Their contents, trading fees, API and rate limits: NOT RETRIEVED. robots.txt disallows /api/.
- Sample: only the page description, "Trade crypto, stocks, indices, commodities, FX, pre-IPO markets, and prediction markets from one non-custodial app." No market data pulled. Freshness and reliability: NOT AVAILABLE.
- Honest note: I made curl requests for robots.txt, the home page and the terms page before I had read the automated-access ban. No further requests. Do not build anything against this site.

### Hyperliquid (app.hyperliquid.xyz)

Terms: https://app.hyperliquid.xyz/terms, "Last updated on June 15, 2026". The page is script-rendered, so the text was read from the script file the page itself loads.

- **US residents:** barred. "1.6 The Interface is not available to “Restricted Persons.” For the purposes of these Terms, Restricted Persons include: (a) persons or entities who reside in, are located in, are incorporated in, or have a registered office in the United States of America or Ontario, Canada;" and, closing that clause, "Restricted Persons are strictly prohibited from accessing or using the Interface described herein."
- **VPN:** banned. Section 3.1.5 bars "using technologies such as VPNs, proxies, or other methods to conceal your location" and misstating residency.
- **Automation:** 3.1.8 bars bots and scripts used "in ways that exceed reasonable usage, bypass rate limits, cause denial-of-service conditions, or disrupt the normal functioning". This does not lift the US bar.
- **Information or exchange:** a perpetual futures trading venue, not an information site.
- Honest note: to read the terms I fetched robots.txt, the terms page and two script files (the main bundle and the terms file) from a US machine, although clause 1.6 bars US access to the Interface. No further requests.
- Data fields, public API, fees, rate limits, freshness: NOT RETRIEVED on purpose. No sample pulled. Whether the underlying protocol or its API is covered separately from the Interface was not determined.

**The way through for Zac (a US resident):** do not open an account or connect a wallet on Hyperliquid, and do not use a VPN. For learning how perpetuals work, use general educational material. For price data and paper trading, stay with the sources already in the repo (see `crypto-api-and-data-sources-2026-11-26.md`). Treat Liquid as "do not fund" unless a lawyer or the venue's own written eligibility rules clear it.

## What was not done

- Forex Factory and Capitol Trades terms: not read. Routes tried: WebFetch, plain curl, web search. A further command that included web archive copies of the blocked pages was stopped by the Claude Code permission check; it was dropped and not retried (only an archive availability lookup had been run before that, and no archived page was read).
- Composio fetch tools: not available to this agent.
- No account, login, agreement tick, purchase or order.
