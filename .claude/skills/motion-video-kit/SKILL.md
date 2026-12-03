---
name: motion-video-kit
description: Review and measure video with the motion-video-kit guides and ffmpeg scripts at D:\Tools\motion-video-kit (review loop, motion rules, quality bar, audio rules, loudness, frozen-frame and contact-sheet checks). A reference kit, not an app. Use for edit review, pacing notes and technical checks on promo, faceless channel and Post-Production video.
---

# motion-video-kit (installed 2026-11-29, reference kit)

Source: `D:\WKP\research\ai-video-repos-2026-11-29.md` section 4. Paths in `D:\WKP\LOCAL-PATHS.md`.

- Tool: `D:\Tools\motion-video-kit\src` (commit e4b1c000, MIT, 68 KB). The kit itself is `src\business-motion-film\`. This WKP skill is the only wrapper: do NOT copy `business-motion-film` into any `.claude\skills\`.
- Guides, in `D:\Tools\motion-video-kit\src\business-motion-film\references\`: `gauntlet.md` (review loop), `critic-prompts.md`, `motion-grammar.md`, `quality-bar.md`, `audio.md`, `launch-film-notes.md`. `business-offers.md` and the case studies are about selling videos to businesses and do not fit WKP: skip them.
- Scripts, in `...\business-motion-film\scripts\` (ffmpeg and numpy only, no network): `loudness.sh`, `contact-sheet.sh`, `frozen-time.sh`, `soften-sfx.sh`, `backtime-music.py`, `offline-mix.py`, `sfx-candidates.py`, `solve-sfx-gains.py`.
- Run (from the report):
  - `bash D:\Tools\motion-video-kit\src\business-motion-film\scripts\loudness.sh <file.mp4>`
  - `bash D:\Tools\motion-video-kit\src\business-motion-film\scripts\contact-sheet.sh <file.mp4>`
- `loudness.sh` prints I, LRA, Peak and short-term loudness per second through ffmpeg ebur128 (read from the script header). WKP standard is -14 LUFS, -1 dBTP. The report only confirmed the scripts are present and ffmpeg is on PATH; a run on a real file was NOT recorded. For the other scripts read the script header before use, do not guess flags.
- Optional HyperFrames rendering is not installed and not approved.

## Guardrails
- Never overwrite a source video. Write outputs to `D:\WKP\scratch\<job>\` or the agent's output folder.
- Free only, no network, no installs. Findings are advice: the editor or Zac decides. Never post.
