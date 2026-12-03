---
name: huashu-motion
description: Build motion-graphic and launch films with the huashu-motion om CLI (12 templates incl. math-3b1b, kinetic-type, kurzgesagt-style, finance-chart) installed at D:\Tools\huashu-motion. Use for faceless channel explainers and maps, Math Mystery and Etsy/KDP teaser loops, promo titles. Free, no keys.
---

# huashu-motion (installed 2026-11-29)

Source: `D:\WKP\research\ai-video-repos-2026-11-29.md` section 7. Paths in `D:\WKP\LOCAL-PATHS.md`.

- Tool: `D:\Tools\huashu-motion\src` (commit f4f38bfe, MIT, zero npm deps, bundles GSAP Standard License and OFL fonts).
- Run (from the report):
  1. `cd /d D:\WKP\scratch\mywork` then `node D:\Tools\huashu-motion\src\cli\om.js new myfilm --template math-3b1b`
  2. `cd myfilm` then `node D:\Tools\huashu-motion\src\cli\om.js render --silent` (output in `out\`)
- Verified example: those two commands with template math-3b1b gave 10.0 s, 1920x1080, 30 fps, H.264 in about 10 s wall time. A frame was viewed and looked right.
- Template text is Chinese sample copy: swap in real text before any use.
- A "Made with huashu-motion" signature shows in the last 1.2 s by default. Turn it off with `data-om-signature="off"` unless Zac wants it.
- Optional downloads (`om samples build` about 55 MB, whisper model, Kokoro voice about 325 MB) are NOT approved: do not trigger them. Silent renders only. The README says macOS tested; the Windows smoke test passed.
- Not enabled as a Claude skill beyond this wrapper. Do not start the local Studio server unless Zac asks.

## Guardrails
- Free only. No keys, no sign-in, no installs, no downloads.
- Work in `D:\WKP\scratch\<job>\`, finished files to the requesting agent's normal output folder. View frames before handing back.
- WWD look and branding are Matt and Zac decisions: do not use it for WWD reviews. Never post.
