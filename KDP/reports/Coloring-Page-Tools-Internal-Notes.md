# Coloring Page Tools: internal notes (2026-12-23, market-research)

Not for Zac. Beside `Coloring-Page-Tools.md`.

## Tool problem or prompt problem
Inference, not proven. No failed picture was found on disk (Downloads, D:, P:, Drive searched by name and date), and we do not know which panel or model settings he used.
- Tool can do it: Zach's AI Books (fNIZ-4sGJcw, 2026-04-16) ranked Nano Banana cleanest of Ideogram, ChatGPT, Nano Banana; Renee Clancy (h8mqGLgLNZI, 2026-01-27) praised it. Both older model versions. Community post with trouble in Firefly (Gemini 3): https://community.adobe.com/questions-404/clear-image-for-adult-coloring-book-1622541
- Our old prompt: never says line drawing before the scene, nothing about closed outlines or empty shapes, ends "Calm, peaceful, hand-drawn look", which may invite sketch texture.
- Google guide: positive description, short clean exclusions allowed. https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana . New prompts stay positive only (house rule R1). Preflight WARN PF01 on the word "left" was a false alarm and the wording was changed. UNTESTED on any model.
- Builder already thresholds (Otsu, clamped 100 to 180), removes specks under 25 px, fits at 300 dpi (software\kdp-puzzle-books\kdp_puzzles\coloring.py). No manual vectorize step needed for the test.

## Why Firefly Image 5 and not the best-reviewed model
Adobe's own model is trained on licensed and public domain content (https://www.adobe.com/products/firefly/features/ai-drawing-generator/coloring-page.html). No head-to-head found that rates Image 5 line art. Self-Publishing 201 (bcHCBht-jvA, 2025-11-04) uses it for KDP. It is a test, not a proven winner.

## Retrieved facts
- Firefly unlimited offer (read in Chrome, updated 2026-12-21, offers as of 12-08): Firefly Pro, Pro Plus, Premium and 4,000 to 50,000 credit plans, 12 months from plan start, firefly.adobe.com and mobile only; list includes Image 5, GPT Image 2 to 2.6, Flux 3, Nano Banana 2 / Pro / 2.1. Which rows each plan ticks did not come through in the page text. Image 4 is unlimited on all plans. https://helpx.adobe.com/firefly/web/get-started/learn-the-basics/current-firefly-promotions.html
- Partner models (effective 2026-12-07): Google and OpenAI image models get Adobe's Base supplemental coverage only if the agreement expressly links the page. Zac's agreement not checked. https://helpx.adobe.com/legal/product-descriptions/partner-model.html
- KDP: AI images must be disclosed. https://kdp.amazon.com/en_US/help/topic/G200672390
- OpenAI terms assign output to the user. https://openai.com/policies/row-terms-of-use/ . ChatGPT Plus about $20 is third-party only; official price not available.
- Ideogram $20 monthly, commercial yes, no free trial. https://ideogram.ai/pricing
- Leonardo Free $0 (150 tokens a day, public, auto model), $12, $30, $60. https://leonardo.ai/pricing . Commercial terms not available.
- Recraft free plan not licensed for commercial use; prices not shown. https://www.recraft.ai/pricing
- Book Bolt $14.99 monthly or $12.49 on annual, 2,000 AI credits. https://bookbolt.io/pricing . Art terms not retrieved.
- LitPal $399.99 a year, 1,800 credits, 3-day trial then billed. https://litpal.ai/pricing . Commercial terms not retrieved. Zach's AI Books links to it with tracking tags, so treat his LitPal ranking as an ad.
- Gemini app subscription price: not available. ElevenLabs image: not researched (costs credits, plan being cancelled).
- Local: RTX 5060 8 GB, no coloring model installed. FLUX.1 schnell is Apache 2.0 (https://huggingface.co/black-forest-labs/FLUX.1-schnell). Coloring Book Flux LoRA is built on FLUX.1 dev (https://civitai.com/models/794953); dev license not checked. Fit on 8 GB not tested.

## YouTube method
yt-dlp search and auto captions (no VidIQ: needs Zac's yes per market-research spec). Also read: Krista Brea rHbodJrgiEg (2026-09-15, ChatGPT and Codex), StackinProfit 6R3HTqcmwn4 (2026-12-12, Nano Banana 3), JeffSetLife y01pcGu8Qb0 (2026-10-04, ChatGPT), Smart Vision rPYPrwBpTSs (2025-12-07, ComfyUI). Transcripts skimmed by keyword, videos not watched.

No qa-director pass.
