---
name: manimgx
description: Render 3D and 2D math animation clips to MP4 with manimgx (Manim-style Python API, Rust engine) installed at D:\Tools\manimgx. Use for math game and KDP promo clips, faceless channel maps, timelines, charts and clean 3D diagram elements. Free, no keys. Not for WWD.
---

# manimgx (installed 2026-11-29)

Source: `D:\WKP\research\ai-video-repos-2026-11-29.md` section 3. Paths also in `D:\WKP\LOCAL-PATHS.md` (Tools).

- Tool: `D:\Tools\manimgx` (wheel manimgx 0.1.1 in `.venv`, own Python 3.13 in `_python\`; reference source commit 1fb4dd73 in `src\`). License MIT. The wheel bundles x264 (GPL-2.0-or-later) and FFmpeg (LGPL): rendering videos is fine, do not redistribute the wheel inside a product.
- Run (from the report, do not change the flags):
  1. `cd /d D:\WKP\scratch\mywork`, write `scene.py` using the Manim CE style API.
  2. `D:\Tools\manimgx\.venv\Scripts\manimgx.exe render scene.py` writes `SceneName.mp4` and a storyboard PNG beside it.
- Verified example: `D:\WKP\scratch\manimgx-test\scene.py` (class MathTest, a ThreeDScene with a Cube and ambient camera rotation). Smoke result in the report: 6.0 s, 1920x1080, 60 fps, rendered in 5.2 s, 389 KB, ffprobe 6.02 s.
- Known limit: the wheel is early (0.1.1). `say()` voice sync was NOT tested. Do not use the optional fal.ai audio (needs a paid key).

## Guardrails
- Free only. No keys, no accounts, no installs, no pip or uv changes. Never touch `.venv` or `_python`.
- Work in `D:\WKP\scratch\<job>\`. Finished clips go to the requesting agent's normal output folder. View a frame (the storyboard PNG or an ffmpeg grab) before handing back.
- Output is a draft asset. Never post. Public copy around it goes through the writing room and marketing gates.
