---
name: motionmaxxing
description: Render HTML/GSAP motion graphics to MP4 through Chrome with motionmaxxing (render.mjs, lint.mjs) installed at D:\Tools\motionmaxxing. Use for titles, lower thirds, chart cards and a motion lint check on faceless channel and Post-Production work; WWD kit cards only if wwd-director asks. Free, no keys.
---

# motionmaxxing (installed 2026-11-29)

Source: `D:\WKP\research\ai-video-repos-2026-11-29.md` section 6. Paths in `D:\WKP\LOCAL-PATHS.md`.

- Tool: `D:\Tools\motionmaxxing\src` (commit 8c8ec0f2, Apache-2.0, "early release" per its README, zero npm deps, bundled gsap.min.js).
- Run (from the report):
  1. `set CHROME_PATH=C:\Program Files (x86)\Google\Chrome\Application\chrome.exe`
  2. `node D:\Tools\motionmaxxing\src\scripts\render.mjs <index.html> <out.mp4> --to 6`
- Verified example: its own `examples\selftest` rendered 6 s, 1920x1080, 30 fps H.264, 24 events, 26 s wall time. Output kept at `D:\WKP\scratch\mm-test\out.mp4`.
- Only one template (film.html): each film is authored by hand. Do NOT run `install.sh`. Do NOT use `imagegen.py` (needs a ChatGPT login through `codex exec`) or the ElevenLabs voice (no key set). Do not fetch logos from `api.svgl.app` or any URL.
- Not enabled as a Claude skill beyond this wrapper.

## Guardrails
- Free only. No keys, no sign-in, no installs.
- Work in `D:\WKP\scratch\<job>\`, finished files to the requesting agent's normal output folder. View frames before handing back.
- WWD kit rules still win (no picture twice, handles only, no em dashes in baked text, format changes are joint with Matt). Never post.
