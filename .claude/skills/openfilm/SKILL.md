---
name: openfilm
description: Render a local film.html project to MP4 with the openfilm CLI (0.4.1) installed at D:\Tools\openfilm. Local renders only, for Post-Production promo and trailer title cards. The service, updater, Studio, desktop app and accounts are OFF LIMITS without Zac's yes.
---

# openfilm (installed 2026-11-29, CLI only)

Source: `D:\WKP\research\ai-video-repos-2026-11-29.md` section 8. Paths in `D:\WKP\LOCAL-PATHS.md`.

- Tool: `D:\Tools\openfilm\app` (npm openfilm 0.4.1 installed with `--ignore-scripts`, repo commit c386aeb7 in `src\`, MIT). Youngest account on the vet list and the biggest surface area (talks to openfilm.dev, has a self-updater).
- Run (from the report): set the three variables first, then render from the film folder.
  1. `set OPENFILM_HOME=D:\Tools\openfilm\home & set OPENFILM_NO_STATS=1 & set OPENFILM_NO_UPDATE_CHECK=1`
  2. `cd /d <film folder>` then `node D:\Tools\openfilm\app\node_modules\openfilm\bin\openfilm.mjs render`
  (In bash use `export` for the three variables.)
- Verified example: a 4 s 1920x1080 30 fps text-slide film, 120 frames, 5.9 to 6.4 s render, ffprobe 4.0 s. The first render already downloaded Playwright Chromium (274 MB) to `C:\Users\kingz\AppData\Local\ms-playwright`.
- Its free library music and sound licenses were NOT audited: do not use `openfilm get` assets until the license is recorded.

## Guardrails (hard)
- NEVER run `openfilm open`, `openfilm update`, any account sign-in, the desktop app, Studio, or any provider key (OpenAI, OpenRouter, fal, ElevenLabs, DeepSeek). Those need Zac's yes.
- The three environment variables are set on every run, no exceptions.
- No installs, no spending. Work in `D:\WKP\scratch\<job>\`, finished files to the requesting agent's normal output folder. Never post.
