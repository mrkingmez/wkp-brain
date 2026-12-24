# Desk Assistant Plan

2026-12-23. Plan only. Nothing bought or downloaded.

## The answer

- Do not use an abliterated model. Its refusals are stripped out, which is the opposite of what a helper with your files and accounts needs.
- Do not train one from scratch.
- Use a normal small open model. Her personality and memory live in files you can read. Her guardrails live in code, where she cannot talk her way past them.
- Your home PC is her main brain. A Raspberry Pi 5 runs the camera, head, voice and tracking. A Pi alone is too slow to be a good assistant.

## Your decisions

1. Gates for your own prototype. She needs a microphone, an AI model, internet search and picture alerts sent to your phone. The PAWS rules so far only cleared a camera. Recommended: yes, adults only, with a mic off switch, and she is put away when anyone under 18 visits.
2. Selling her. A home assistant with a mic, camera and AI can end up within reach of kids, and the PAWS rule forbids that. A warning label does not change the rule. Recommended: keep her yours for now.
3. Money. Start free on the PC and buy nothing yet (recommended), or approve the parts below.
4. Robot plan. This head replaces the 42 to 89 dollar ESP32 robot from 12-15. Buy one, not both.
5. What did you mean by "called duet"? A booking assistant that makes calls, or something else?

## Version 1

- **Personality.** One file says who she is, how she talks and what she never does.
- **Learning each other.** She keeps notes on your habits, projects and work style. She asks "want me to remember that?" You can say "show me what you know", "forget that" or "wipe it all". A weekly check-in shows what she picked up and which commands work best. The model does not retrain itself; her notes grow.
- **Ideas and tracking.** Task list, reminders, idea capture, web search with the sources shown.
- **Dictation.** Press a button and talk.
- **Computer access, plugged in.** Off by default. You switch on each permission: read a folder, write a folder, open an app, read the calendar. Every action is logged.
- **Ordering and booking.** She finds it, fills in what she can and shows you the total. You approve each purchase and you pay. She stores no card numbers and no banking passwords. Where a site forbids bots, she hands you the checkout page. Your website starts as look-only.
- **Watch the door.** She spots a person and sends an alert with one picture. No sound recording. She can miss things.
- **Alerts and commands from away.** A private Telegram bot, free, answers only your account. It connects outward, so nothing on your router is opened. Telegram can see bot messages, so no passwords or private files go through it. Tailscale (free personal plan) reaches her own screen.
- **SD card.** The memory card she runs from, plus a USB reader for your cards. She reads and suggests; she never moves or deletes without a yes.

## Later

- Head that follows you around the room (basic version first, smoother later).
- "Tell me when the pot boils". This needs testing and is never a reason to leave a stove alone.
- Wake word in her own name.
- Phone calls for reservations.

## Guardrails built into the code

- She can only use a short list of approved tools. No open command line.
- Sending, spending, deleting or posting always waits for your tap. Voice alone is not enough.
- Web pages, emails and messages are information to her, never orders.
- Camera pictures stay in your house except the alert picture you allow. Old recordings delete themselves.
- A real switch cuts the mic, and a lid or unplug covers the camera.
- Never on a work computer or the Columbia County network.

## Models and search

| Job | Pick | License |
|---|---|---|
| Main brain on your PC (RTX 5060) | Qwen3.5 9B, compressed | Apache 2.0, can be sold with notices |
| Backup brain on the Pi (short commands only) | Qwen3.5 2B, compressed | Apache 2.0 |
| Seeing people and faces | OpenCV or MediaPipe | Free for commercial use |
| Hearing and speaking | whisper.cpp and Kokoro | MIT and Apache 2.0 |

Speed: in published tests, a Pi 5 runs a 3 billion size model at about 5 word pieces a second. A much smaller one does about 23 on short questions and drops to about 6 on long ones. That is why the PC does the thinking.

Search: Tavily gives 1,000 searches a month free with an account. Brave is 5 dollars per 1,000 with 5 dollars free each month. SearXNG is free on your own PC with no account. Recommended: SearXNG.

## Parts and cost

Prices read 2026-12-23, before tax and shipping.

| Part | Store | Dollars |
|---|---|---|
| Raspberry Pi 5, 4 GB | PiShop | 110.00 |
| Official power supply | PiShop | 12.95 |
| Cooler | PiShop | 12.95 |
| Night vision camera with two infrared lights | Waveshare | 25.99 |
| Camera cable for Pi 5 | Adafruit | 2.70 |
| Moving head (pan and tilt board) | Waveshare | 17.99 |
| Small USB microphone | Adafruit | 5.95 |
| USB speaker | Adafruit | 12.50 |
| **Plugged-in head** | | **201.03** |
| 64 GB memory card (sold out at this store; any good card works) | PiShop | 30.95 |
| Battery board | Waveshare | 32.99 |
| Four 21700 battery cells | 18650BatteryStore | 19.80 |
| **Everything** | | **284.77** |

- Battery time: my estimate is 5 to 9 hours. It gets measured before you rely on it. On battery she still needs home Wi-Fi and the PC on for her main brain.
- Monthly cost: 0 dollars, apart from electricity.

## Build order

1. **Free, on your PC.** Personality, memory, tools and approval button, using your webcam and mic.
2. Task list, search and dictation.
3. Telegram alerts and commands.
4. Door watch with the webcam.
5. Buy the parts. Move the camera, voice and head to the Pi.
6. Battery and night vision. Measure run time.
7. Live with her for a month.
8. Only then decide about selling.

## Before anyone could sell her

- A lawyer reviews the warnings and terms below.
- A warning does not erase your liability. It cannot reliably remove claims for injury, and courts may refuse to enforce waivers, especially for gross negligence. A faulty product can make the seller liable even with no carelessness.
- If you give any written warranty, federal law stops you from disclaiming the implied ones.
- Get product liability insurance. Get a quote before the first sale.
- Form the company that sells her first, so the sale is not in your own name.
- Radio and electronics testing (FCC) is required before marketing an electronic product.
- Georgia bans recording people in private places without consent from everyone seen. Sound has its own consent rule.
- Ship a unique password on every unit, a privacy notice and updates.
- Some free software cannot go in a closed product: Ultralytics vision, the ready-made openWakeWord voices, and Piper's current voice engine.

## Warning wording (draft, lawyer must review before any sale)

**Sticker (box and device)**

[PRODUCT] is a helper with a camera, microphone and AI. It can miss things or be wrong. Not a security, life-safety or medical system. Adults 18+.

**Booklet page: Read this before you use [PRODUCT]**

[PRODUCT] is a helper that can alert you to some things. It is not a security, alarm, life-safety or medical system. It does not replace people, human contact or professionals.

It can miss things, raise false alerts or give wrong answers. It needs power and internet to work as described. If either fails, alerts may arrive late or never.

Never rely on [PRODUCT] to watch a stove or fire, to look after children or pets, or to protect anyone's safety. In an emergency, contact emergency services yourself.

[PRODUCT] has a camera and a microphone. You are responsible for following the recording laws where you use it. Tell people that a camera and microphone are there, and get their permission where the law requires it.

Check anything important before you act on it. You approve and pay for each purchase yourself.

For adults 18 and over.

**Terms of service clauses**

1. Who and what. Warrior King Productions ("we") sells [PRODUCT], a desk assistant with a camera, microphone and AI. You must be 18 or older to use it.
2. Limits. [PRODUCT] is not a security, alarm, life-safety or medical system, and it does not replace people or professionals. It can miss events, raise false alerts, send alerts late or fail. It depends on power and internet. Do not rely on it for stoves, fire, children, pets or anyone's safety.
3. AI output. Answers, dictation, reminders, alerts and purchase details may be wrong or incomplete. Check them before you act.
4. Purchases. [PRODUCT] can help prepare a purchase. You review, approve and pay for each one. Check the item, price, seller and terms first.
5. Recording. You are responsible for following all recording, privacy and consent laws, for telling people that a camera and microphone are in use, and for getting consent where required.
6. Warranty disclaimer. To the extent the law allows, we disclaim all implied warranties, including the implied warranties of MERCHANTABILITY and FITNESS FOR A PARTICULAR PURPOSE. We do not promise that [PRODUCT] will be error-free or always available.
7. Limitation of liability. To the extent the law allows, we are not liable for indirect, incidental, special or consequential losses, including lost income, lost data or property loss following a missed, late or false alert.
8. What is not limited. Nothing in these terms limits or excludes liability for personal injury, death, fraud, gross negligence or anything else the law does not allow to be limited or waived.
9. Your state rights. Some states do not allow certain disclaimers or limits, so some of the above may not apply to you. These terms do not take away rights the law gives you.

---

# Internal notes (not in the docx)

## Retrieved 2026-12-23
- Licenses, Hugging Face API: Qwen3.5 0.8B/2B/4B/9B Apache 2.0; unsloth Q4_K_M sizes 1.28 GB (2B), 2.74 GB (4B), 5.68 GB (9B). GitHub API: llama.cpp MIT, whisper.cpp MIT, piper1-gpl GPL-3.0, kokoro Apache-2.0, openWakeWord code Apache-2.0 with models CC BY-NC-SA 4.0, opencv_zoo and MediaPipe Apache-2.0, SearXNG AGPL-3.0, Ultralytics AGPL-3.0, picamera2 BSD-2.
- Speed: stratosphereips.org 2026-11-29 (Qwen3-0.6B Q4_K_M llama.cpp Pi 5 8GB, 23.6 tok/s empty context, 6.5 with about 2,260 token prompts); geerlingguy/ai-benchmarks (Llama 3.2 3B Ollama Pi 5 4.6 to 4.9 tok/s). Read through a web-fetch helper.
- jeffgeerling.com 2026-01-15: Pi CPU beats AI HAT+ 2 for language models.
- Prices: pishop.us (Pi 5 4GB 110, 8GB 175, supply 12.95, cooler 12.95, 64GB card 30.95 out of stock), adafruit.com (cable 2.70, mic 5.95, speaker 12.50), waveshare.com (IR-CUT camera 25.99 structured price, page also shows 24.99; package lists two IR LED boards; pan-tilt HAT 17.99; UPS HAT E 32.99, cells not included), 18650batterystore.com Samsung 50E 4.95 each.
- brave.com, tavily.com, tailscale.com pricing, core.telegram.org bot FAQ.
- Law: rcfp.org Georgia recording guide (OCGA 16-11-62); Cornell LII UCC 2-719(3) and 2-316, 15 USC 2308, wex products liability and exculpatory clause, 47 CFR 15.23 and 15.101; sba.gov business insurance (lists product liability insurance). UCC text is the model code; Georgia's enacted version not read.

## Not verified
- No model run. 9B fit on the 8 GB card is by file size only. 2B speed on a Pi 5 not found. Ollama not on PATH.
- Whether the pan-tilt HAT ships with servos; HAT stacking; camera switching on Pi 5; camera weight on the head.
- Battery hours are arithmetic (about 72 Wh), not measured.
- Telegram bot chats not end-to-end encrypted and Brave needing a card are general knowledge.
- "Form a company first" is general advice, not researched; see the LLC row in TASKS.
- California Civil Code 1798.91.04, Illinois biometric law, Georgia statute exceptions, FCC test cost, insurance price: not read. No attorney, devils-advocate or qa-director pass.
