# Message brief: warriorkingproductions.com redesign

From marketing-director to web-director, 2026-12-15. Source: Zac's own words on the first local build, research\business-rebuild-2026-12-14.md, research\devils-advocate-website-2026-12-15.md, the old sports page offer shape, ME.md, REFERENCE\PROJECT-BOARD.md. This is a brief, not final copy. The writing room (script-room, copywriting desk) writes the words, then slop_check, my judgment pass, qa-director. Nothing is posted or sent.

Zac's verdict on the first build: it looks AI-made. The cause is on the page level too: a plain editing-shop voice, one generic offer, no point of view. The fix is a company with a face, a crown, and something to see.

## The concept in one line
Warrior King Productions is a creativity company. Video, audio, animation, and whatever comes next. You are looking at the factory floor, and the gate is open.

Zac's words, kept as the north star: "We want to be the new Royalty on the Block. Make them know they are choosing us, and we knew that before they clicked on our site." "A look into our factory without giving away our secrets. A golden ticket to who we are. The future is now and we are going to produce it."

What that means for every page:
- The visitor should feel chosen the moment the page lands. The site speaks as if it expected them.
- The company is bigger than one service. Editing is the first room open, not the whole house.
- Show the work and the feel of the work. Never show how it is made.
- Royal and futuristic. Crown, sword, steel, gold on black, red ring. Motion on arrival, then stillness. The golden ticket is a feel only: one gold ticket-shaped element that opens the way in. No chocolate, no film name, no film quotes, no factory-tour jokes.

## Brand source
Zac's three logos are the whole visual brand. The writing room names no colors or marks that are not in them.
- Red and black camera-aperture ring with the WKP letters.
- A Blender render of a sword in stone wearing a gold crown of thorns, mountains behind it.
- A steel-lettered banner over a stormy castle bridge.
Reading: red and black for the ring and the signal, gold for the crown and the ticket, steel for the lettering and the bridge. Copy can lean on crown, sword, gate, bridge, forge. Use these as sparing images, not a costume. One metaphor per page at most.

## Voice guide
Royal, plain, short, confident. Not hype.
- Sound like a person who owns the room and is not shouting. Calm certainty. Short sentences. Verbs first.
- Royal means bearing, not costume. No "kingdom of", no "noble", no "thou". Crown and sword imagery may appear as a word or two, never as a theme-park voice.
- Futuristic means forward motion and plain confidence about what is coming. Say what is being made. Never use hype adjectives for the work, and nothing on the no-ai-slop list (see the slop list, not repeated here).
- Name things. Episode, sermon, highlight reel, play, clip, mix, cut. Not "content" or "solutions".
- First person plural for the company ("we make"), first person singular only where Zac is the person ("I edit your episode"). Pick per page and hold it. Do not slide between the two inside one paragraph.
- Never apologize, never plead, never discount. Veteran-owned is a fact stated once on About and once in the Home footer line, not a hook.
- Never reveal the how: no prompts, tool names or settings, no pipelines, no client names. Say what goes in and what comes out.
- No em dashes. No kicker lines above headings. No section numbers. Headings say the thing.
- Every line must be unusable on another company's site. If it fits any editor's page unchanged, rewrite it.

## Page set
Six core pages and three room pages, nine files in all.

| Page | Job | Always on |
|---|---|---|
| Home | Arrival, one promise, the factory glimpse | yes |
| Services | Editing and sports editing, packages, price slots | yes |
| Rooms | The hub that lists every venture that is switched on | yes |
| About | Who is behind the crown | yes |
| Contact | One way in | yes |
| Books room | Zac's books | switch, off by default |
| FrostCast room | The show and the last five episodes | switch, on |
| Latest room | The newest thing out of the factory | switch, off by default |

Room switches live in ventures.json, one entry per room: `"enabled": true or false`, plus `title`, `one_line`, `link_out`, and the room's own fields. When a room is off, it does not build, its link vanishes from the menu and from the Rooms hub, and the Rooms hub never shows an empty slot or a "coming soon". A room turns on by editing one line. Web-director owns the schema. The Rooms hub reads the file, so a new room is a new entry and a new page, not a redesign.

### Home
Arrival: the logo ring or crown resolves on load, then the headline lands. Motion once, then it holds.
- Headline direction: say who we are and that the visitor was expected. Writing room finds the words. Angles to try: the gate is open; you picked the right door; we made this before you knocked.
- The one promise: a creativity company that makes video, audio and animation, and is building what comes after. Do not list services in the hero.
- The factory glimpse: three to four short panels showing what goes in and what comes out (a raw recording becomes a finished episode; a stack of game footage becomes a highlight reel; an idea becomes an animated piece; a spoken hour becomes six clips). Each panel is a picture or a still frame plus one plain sentence. No steps, no tools.
- The golden ticket: one gold ticket-shaped element, once, that carries the visitor from Home into Rooms. Its text is the invitation, for example "Come inside." No numbering, no serial, no "admit one", no film language.
- Footer line: veteran-owned, Grovetown and Augusta, Georgia area.

### Services
Two lanes with equal weight: Editing and Sports editing. Lead with the person who is buying, not the process.
- Editing for podcasters and YouTubers: Podcast Starter (a clean edit of each episode), Podcast Plus (the edit plus three short vertical clips per episode). Church Weekly (the sermon edit plus four short vertical clips for the month). Single episode edit as the first step. All keep the package jobs from the first brief. Prices come from prices.json slots: starter, plus, church, single.
- Sports editing: for recruits, parents, coaches and teams. The offer shape from the old site, rebuilt in plain words and without any old price or any DVD claim:
  - A starter highlight edit: the customer supplies footage and picks the plays, a set number of plays in the finished reel. Price slot: sports_starter.
  - A larger highlight edit: more plays, a digital copy. Price slot: sports_redshirt. Writing room may rename the package (the old name was Redshirt; Zac decides whether to keep the old names).
  - Add-ons, each its own slot: extra plays, a rush edit, a footage review where we pick the plays for the customer, extra revisions.
  - Number of included revisions: not stated on the page until Zac sets it. The old site said five; do not carry it over unconfirmed.
  - Videography (we film the game) appears only if Zac confirms he is offering it again. See "Zac must supply". Default is off.
  - The reason a recruiting video matters can be one short paragraph in our own words. Do not copy the old page text.
- Every package: the job it does, what the customer sends, what comes back. Price slot rendered visibly as a placeholder in the build, never a number the page invented.
- prices.json grows to: starter, plus, church, single, sports_starter, sports_redshirt, plus one slot per sports add-on. All stay empty strings until Zac fills them.
- One action: email Zac with the package named in the subject line.

### Rooms
The hub. A short intro line, then one card per enabled room, each card a glimpse (a picture, a title, one sentence, a link in). Order: FrostCast, Books, Latest, then any future room. A card shows only if the room is switched on. If none are on beyond FrostCast, the page still reads as finished with one card.
- Intro line direction: the factory has more than one room, and these are the doors that are open. Writing room finds the words.
- One action: open a room.

### About
Short. Who is behind the crown.
- Zac, US Army veteran, veteran-owned, Grovetown and Augusta, Georgia. One plain line on each.
- The company is a creativity company. Say what is in the house today: editing, sports editing, FrostCast, books. Say what is coming only as a direction ("animation and what comes after"), never as a date or a promise.
- Zac edits his own weekly show himself, week after week. That is the proof of practice and can sit here.
- No service stories, no Iraq, no VA rating, no certification claim.
- One action: email Zac.

### Contact
One way in: mailto:zac@warriorkingproductions.com. No form, no phone, no Fiverr link, no reply-time promise, no hours.
- Direction: tell us what you have and what you need. Two or three plain prompts for the email (what the project is, what you will send, when you need it back). Prompts are suggestions in the page text, not a form.
- One action: email Zac.

## Room pages
Each room is a glimpse of the factory. Process feel, one real sample, no secrets.

### FrostCast room (on)
Real facts available:
- FrostCast is a weekly podcast and YouTube show.
- It is recorded Wednesday nights.
- Zac edits it himself.
- Board (2026-12-15, stale after 12-14, verify): EP 124 was recorded 2026-12-09 and its YouTube ID is NOT KNOWN. EP 125 records 2026-12-16 at 9 PM. Known IDs held in the library: EP 123 hU3iGCwiaWg, EP 122 zzNH6ZbC8u8, EP 121 JmPNdwy7hR4, EP 120 RSr9ArupH2o, EP 119 VevRb1Ep9Wc.
- The show lives inside The Winter Wolf's Den channel. Spelling is FrostCast, one word, capital C.
Page shape: a short line on what the show is, one line on the Wednesday-night routine, then the latest five episodes as embeds or title cards with link out to YouTube. ventures.json carries the five: `episode_number`, `title`, `youtube_id`. The room can go live with the four IDs the library holds plus a fifth once Zac pastes EP 124's link. Until then it shows four, not five, and not an empty slot.
Factory glimpse here: what the weekly rhythm looks like from the editing side in one or two plain sentences (record on Wednesday, cut and out on the next days). Say nothing about tools, cuts counts or how clips are made. No numbers the library cannot back. "Every week" is allowed. A raw episode count is allowed only if confirmed from the library at build time.
One action: watch the latest episode (link to YouTube).
Not named: Matt. Not named: sponsors, monetization, any viewer number.

### Books room (off until Zac supplies)
Zac's books may be listed only with real titles and real links Zac supplies. None is verified for this room yet. Do not write a blurb, a genre, a word count, or a series description from memory. What the room needs per book:
- exact title and exact spelling
- the link where a reader can buy it or read about it
- the cover image file, or permission to use the one on the listing
- a one-to-two sentence description Zac approves or writes himself
- price or "free", only if Zac wants it shown
Board facts for orientation only: Shattered Empire Book 1 is in its third draft and is not published; no published title of Zac's own is verified for this site. A friend's book listing on file is not Zac's and stays off the page. The KDP puzzle books in review are a different shelf and are not claimed here.
Page shape once data exists: one card per book (cover, title, one line, link). Factory glimpse: one line on how a book gets written is optional, only in Zac's own words.
One action: open the book's page.

### Latest room (off until something ships)
Empty until something ships. When it turns on, the room shows the newest finished thing from any venture, one item at a time, newest first. Each item: a still or short clip, a title, one plain sentence, a link. No "coming soon", no placeholders, no countdown, no teaser for work that is not finished. The room's data lives in ventures.json (`items`: `title`, `date`, `blurb`, `image`, `link`). Turn it on when the first real item exists.
One action: open the latest item.

## One action per page
| Page | Single action | Where it points |
|---|---|---|
| Home | Come inside | the ticket element leads to Rooms; the only text link out of Home is the email in the footer |
| Services | Pick a package, then email | mailto:zac@warriorkingproductions.com, subject names the package |
| Rooms | Open a room | the room page |
| About | Email Zac | same mailto |
| Contact | Email Zac | same mailto |
| FrostCast | Watch the latest episode | YouTube link |
| Books | Open the book's page | link Zac supplies |
| Latest | Open the latest item | link Zac supplies |

## What proof can honestly be claimed
Allowed:
- Zac is a US Army veteran. The business is veteran-owned, in those plain words.
- Based in Grovetown, Georgia, near Augusta.
- Zac edits a weekly podcast and YouTube show (FrostCast) himself, every week. Show it through the FrostCast room's real episodes.
- The factory glimpse panels show what goes in and what comes out. Real before and after only if Zac supplies a clip he owns the rights to.
- Package jobs: what is sent and what comes back.
Not allowed: testimonials, reviews, client names or logos, "trusted by", results of any kind (growth, views, downloads, recruiting offers, attendance), turnaround claims, any count of clients, any rate not in prices.json, any claim of work done for a church or a sports program unless Zac supplies a real sample he is cleared to show.
The old site had named sports clients and a sample; none of that is carried over without Zac clearing it.

## Forbidden on every page
Testimonials, client names, Ian or Wrench Turner, the Fiverr earnings figure, Iraq, the VA rating percentage, SDVOSB, any phone number, any reply-time promise, any LLC claim, Etsy, shop, actor reels, anything that reveals prompts, tool settings, pipelines or client names, private ventures (trading, Fawn Forest, PAWS), invented rates, results or numbers, and the old 2020 prices and DVD claims. Also no Wonka name, no chocolate, no film quotes. No Fiverr link, no form. Matt's name stays off the site.

## What copy each page needs
Writing room delivers, per page: page title and meta description (one line each, no kicker); one H1; body in short blocks; one visible call to action. Specifically:
- Home: H1, one promise paragraph, three to four factory-glimpse sentences (one per panel), the ticket text, the footer line.
- Services: intro line, one block per package (job, what you send, what you get back, price slot), sports add-on lines, one closing line before the email action.
- Rooms: one intro line, one sentence per room card.
- About: four to six short sentences covering who, where, what is in the house, what is coming as a direction.
- Contact: one intro line, two or three plain prompts for the email.
- FrostCast room: intro line, the Wednesday routine line, a caption per episode only from the title on file.
- Books room: nothing written until Zac supplies titles and links; the room stays off.
- Latest room: nothing written until something ships; the room stays off.

## Gates before anything is final
Writing room writes, slop_check.py exit 0 on the assembled file, my judgment pass, qa-director. Zac reads and approves, and Zac publishes. Nothing deploys from here.

## What Zac must supply
1. Prices for every slot: starter, plus, church, single, sports_starter, sports_redshirt, and each sports add-on.
2. Whether to keep the old sports package names (Starter and Redshirt) or rename them.
3. How many plays each sports package includes, and how many revisions are included.
4. Whether videography (filming the game) is offered again. If yes: what he covers, what he will not shoot, and prices. If no, the page leaves it out.
5. Whether he has cleared any sample (church, sports or podcast) to show as before and after. If none, the panels use stills and sentences only.
6. Books: exact titles, buy or info links, covers, and a short description in his own words for each. Until he supplies these the Books room stays off.
7. The YouTube link for FrostCast EP 124 (ID not on file), so the room can show five episodes instead of four.
8. A confirmed count of FrostCast episodes if he wants a number on the page; otherwise the page says "every week".
9. His yes on how much of the three logos can go on the site: ring, crown render, banner, and whether the crown render can be used as a hero image.
10. Motion call: crown or ring as the arrival element, and whether sound is ever allowed on load (default: silent).
11. The registrar and mail host check from the business rebuild file, before anything moves. The same email address is the KDP login.
12. Whether Latest turns on at launch or waits for the first finished piece.
