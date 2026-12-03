# AI video repos from the Instagram list: research, safety pass, install (2026-11-29)

Method: facts retrieved from the GitHub API (stars, license, push date, owner age), the repo files at the cloned commit, PyPI/npm metadata, and the weights license text on Hugging Face. Code read by grep for network hosts, exec/eval, credential reads, telemetry, install scripts. Counts are as of 2026-11-29. Nothing posted, no accounts, nothing spent, no key entered. Existing OpenMontage untouched.

## Name check (read from screenshots)
- `academia-labs/manimgx` does NOT exist. Real repo: **academa-labs/manimgx** (one "i" fewer, org "Academa, Inc."), 2,938 stars, MIT.
- All other 8 names and owners exist exactly as given.

## Summary table
| Repo | Stars | License | Verdict |
|---|---|---|---|
| FlashML-org/FreeVideo | 5,267 | Apache-2.0 code, MiniMax H3 weights license EXCLUDES the USA | SKIPPED |
| Vincentwei1021/anything2explainer | 3,716 | PolyForm Noncommercial 1.0.0 | SKIPPED |
| academa-labs/manimgx | 2,938 | MIT (plus bundled GPL/LGPL parts, see below) | INSTALLED |
| echris6/motion-video-kit | 1,477 | MIT | INSTALLED |
| Vincentwei1021/video-talkcraft | 2,589 | PolyForm Noncommercial 1.0.0 | SKIPPED |
| Tejashmakwana/motionmaxxing | 1,891 | Apache-2.0 | INSTALLED |
| alchaincyf/huashu-motion | 3,312 | MIT (GSAP Standard License, OFL fonts bundled) | INSTALLED |
| openfilm/openfilm | 9,728 | MIT | INSTALLED |
| lemomo-ai/lemo-opuscar | 22,516 | Custom multi-license (MIT code, CC BY-NC docs with explicit commercial-film permission) | NEEDS ZAC |

Issue search for malware/virus/stolen keywords: 0 hits on FreeVideo, anything2explainer, manimgx (malware and virus only). FreeVideo "telemetry" 4 hits (not read). Rate limit hit before the other repos: issue search NOT RETRIEVED for motion-video-kit, motionmaxxing, huashu-motion, openfilm, video-talkcraft, lemo-opuscar. Owner ages: FlashML-org account created 2026-05-20 (repo 2026-09-13); Vincentwei1021 2016, 1,079 followers; academa-labs org 2025; echris6 2025; Tejashmakwana 2021; alchaincyf 2023, 13,565 followers; openfilm org created 2026-10-02; lemomo-ai 2022. Most repos are 2 to 3 months old (created Aug to Oct 2026).

## 1. FreeVideo (FlashML-org/FreeVideo): SKIPPED
- Commit read: 7bf9ba59c9bcc6dd5057de398c3a0f301006d1ad. Last push 2026-11-29. 74 MB, 967 open issues.
- What it is: ComfyUI plugin running MiniMax H3 (VDN-H3) text/image to video locally, 8 GB VRAM and 16 GB RAM minimum. Code is Apache-2.0.
- Code read: hosts are GitHub, Hugging Face, ModelScope, PyPI and mirror sites (Tsinghua, NJU, ghfast.top as an optional GitHub mirror), NVIDIA, PyTorch. No credential reads, no obfuscation found. It has its own self-bootstrapper (downloads uv, MinGit, SageAttention wheel, CUDA parts with sha256 pins) and an ed25519-signed update path. Code itself did not fail the safety read.
- Blocker: the model weights use the **MiniMax H3 Community License** (read on Hugging Face). "Applicable Territory" is worldwide EXCLUDING the European Union, United Kingdom, South Korea and the **United States**. Section V.4 and the AUP forbid using the weights or any Output outside the territory. Zac is in Georgia, USA, and the Etsy, WWD and channel work is US-based. Using the weights would violate the license, and the engine is useless without them. Weights are several 4.5 to 4.9 GB int8 files plus encoder, so the size rule was never the issue.
- Perf from its own docs: 10 s clip at 1344x768 takes about 10 minutes on an RTX 4060 Ti 8 GB (community report). Not tested here.
- Not installed, no folder in D:\Tools. If MiniMax later opens the US, revisit.

## 2. anything2explainer (Vincentwei1021): SKIPPED
- Commit read: ddf03a5f2b920526a7460a6d1a35fb94dfcbc15d. 3,716 stars, pushed 2026-11-29.
- License is **PolyForm Noncommercial 1.0.0**: "any commercial use of the toolkit requires prior authorization from the author." Zac's channel and shop are commercial, so this is a custom non-open license. Skip under the install rule. Videos made belong to the creator, but the toolkit use is the problem. Remotion (a dependency) also has its own company-use license terms, not checked.
- Not installed.

## 3. manimgx (academa-labs/manimgx): INSTALLED
- Pinned repo commit (reference source): 1fb4dd7327bf5ed7d0c40d022c05cb816455ae1d at D:\Tools\manimgx\src. Last push 2026-11-23. 2,938 stars, MIT, org Academa, Inc.
- Installed the published wheel **manimgx==0.1.1** (PyPI, Oct 7 2026, Rust wgpu engine, Windows amd64) in its own venv. The repo is newer than the 0.1.1 wheel; building from source needs Rust, not done.
- Needs Python 3.13+. Zac's system Python is 3.12, so Python 3.13.18 was fetched by uv into D:\Tools\manimgx\_python (no PATH change, no admin). No GPU weights, no keys. Venv size small, wheel 35 MB. Disk used by the folder: see LOCAL-PATHS.
- License note: the wheel bundles x264 (GPL-2.0-or-later) and FFmpeg (LGPL). Rendering videos with it is fine. Do not redistribute the wheel inside a product without honoring those.
- Code read: only network call is optional `audio/fal.py` (fal.ai TTS, needs a paid fal key, not used, no key set). No telemetry, no credential reads. `subprocess` only in the preview window.
- Smoke test (D:\WKP\scratch\manimgx-test): 3D cube scene, 6.0 s 1920x1080 60 fps MP4, "rendered in 5.2 s", file 389 KB, ffprobe confirmed 6.02 s. VRAM peak sampled 1,726 MiB vs 1,260 MiB idle, so about 470 MiB.
- For Zac: math game (animated puzzle explainers, number-line and equation clips for the Math Mystery game and KDP/Etsy promo), faceless channel (3Blue1Brown-style maps, timelines and charts, no stock footage), Post-Production (clean 3D title and diagram elements as MP4). Not for WWD.
- Run:
  - `cd /d D:\WKP\scratch\mywork` then write `scene.py` (Manim CE API)
  - `D:\Tools\manimgx\.venv\Scripts\manimgx.exe render scene.py` (writes `SceneName.mp4` and a storyboard PNG beside it)
- Quality verdict: strong and fast; Manim-style API is documented and the render was clean. Caveat: wheel is 0.1.1, early, and `say()` voice sync was not tested.

## 4. motion-video-kit (echris6): INSTALLED (reference kit, not an app)
- Commit e4b1c0004080fe6a0deb883631bad5eba1e5f339 at D:\Tools\motion-video-kit\src. 1,477 stars, MIT, last push 2026-10-14. 68 KB repo.
- What it is: a Claude Code skill (`business-motion-film`) plus written guides: a review loop ("Gauntlet"), motion rules, quality bar, audio rules, and ffmpeg/numpy scripts (frozen-time check, loudness, contact sheet, SFX softening, back-timing music). Scripts only call ffmpeg/ffprobe; no network, no credentials. Optional HyperFrames for rendering (not installed).
- NOT enabled as a Claude skill. To enable it for one project, copy `business-motion-film` into that project's `.claude\skills\` (do not put it in the user-level folder). Some of its guidance is about selling videos to businesses, which does not fit WKP.
- Smoke: scripts present; ffmpeg 9.0 on PATH covers its needs. Useful scripts (loudness, frozen-time) match the WKP -14 LUFS checks.
- For Zac: Post-Production QA checklists, loudness and frozen-frame checks, audio mixing rules for the faceless channel.
- Run: `bash D:\Tools\motion-video-kit\src\business-motion-film\scripts\loudness.sh <file.mp4>` and `...\contact-sheet.sh <file.mp4>`.
- Quality verdict: good written craft material, light on tooling.

## 5. video-talkcraft (Vincentwei1021): SKIPPED
- Commit read: 57300498a46db6e55a3d824f5555265da1e5c9cd. 2,589 stars, same author and the same **PolyForm Noncommercial** license as anything2explainer. Skipped for the same reason. Not installed.

## 6. motionmaxxing (Tejashmakwana): INSTALLED
- Commit 8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c at D:\Tools\motionmaxxing\src. 1,891 stars, Apache-2.0, last push 2026-10-06. "Early release" per its own README.
- What it is: an agent skill plus Node scripts (render.mjs, lint.mjs, look.py, mix.py) that build motion graphics as HTML/GSAP and render them frame by frame through Chrome to ffmpeg. No npm dependencies (bundled gsap.min.js).
- Code read: no postinstall; `install.sh` only checks requirements and symlinks into a skills folder (not run, by design). Network: optional ElevenLabs voice (`api.elevenlabs.io`, needs a key, none set), logo fetch from a URL you give it, `api.svgl.app` for logos, cdn.jsdelivr.net references. `imagegen.py` shells out to `codex exec` (needs a ChatGPT login, not used). No credential reads, no obfuscation.
- Smoke test: rendered its `examples/selftest` for 6 s to 1920x1080 30 fps H.264, 24 events written, took 26 s wall (about 7 to 8 fps frame rendering), VRAM peak sampled 1,375 MiB vs 1,260 idle. Output at D:\WKP\scratch\mm-test\out.mp4.
- For Zac: titles, lower thirds and chart cards for the faceless channel and Post-Production, and a quality "mog check" lint for motion; WWD kit cards if wwd-vfx wants an HTML route.
- Run: `set CHROME_PATH=C:\Program Files (x86)\Google\Chrome\Application\chrome.exe` then `node D:\Tools\motionmaxxing\src\scripts\render.mjs <index.html> <out.mp4> --to 6`
- Not enabled as a Claude skill. To use as one, copy the folder into a project `.claude\skills\motionmaxxing` (its install.sh with `--dir` does this).
- Quality verdict: solid engine, good measurement ideas, but few templates (one film.html), so you author each film.

## 7. huashu-motion (alchaincyf): INSTALLED
- Commit f4f38bfe295a3f768753857be9236cc3277c7dad at D:\Tools\huashu-motion\src. 3,312 stars, MIT, last push 2026-11-23. Author has 13,565 followers.
- What it is: `om` CLI plus a skill for motion-graphic and launch films, 12 templates (math-3b1b, kinetic-type, kurzgesagt-style, finance-chart, keynote-ui, object-3d, talking-head, etc.), a local Studio editor, music from synths and optional CC0/CC-BY samples. Zero npm dependencies. Bundles GSAP (Standard License, free) and OFL fonts.
- Code read: no install scripts; network only to GitHub/Hugging Face for optional downloads you must trigger (`om samples build` about 55 MB; whisper model for word timing, Kokoro voice about 325 MB). No credential reads. The studio runs a local server with a CSRF token. README says tested on macOS only, but the Windows smoke test passed.
- Smoke test: `om new` (template math-3b1b) then `om render --silent`: 10.0 s, 1920x1080, 30 fps, H.264, about 10 s wall time. VRAM peak sampled 3,197 MiB vs 1,260 idle (about 1.9 GB, Chrome rendering). Frame viewed and looks right; template text is Chinese sample copy, so Zac swaps in his own. A default "Made with huashu-motion" signature appears in the last 1.2 s (turn off with `data-om-signature="off"`).
- For Zac: faceless channel explainers and maps, Math Mystery game promo clips, Etsy/KDP product teaser loops, Post-Production titles and talking-head packaging (9:16 shorts overlay as transparent ProRes).
- Run:
  - `cd /d D:\WKP\scratch\mywork` then `node D:\Tools\huashu-motion\src\cli\om.js new myfilm --template math-3b1b`
  - `cd myfilm` then `node D:\Tools\huashu-motion\src\cli\om.js render --silent` (output in `out\`)
- Quality verdict: best of the lot for ready-made looks; clean render in one command.

## 8. openfilm (openfilm/openfilm): INSTALLED (CLI only, not the desktop app)
- Repo commit c386aeb789f32e065f988eeb47fb7615cee07619 at D:\Tools\openfilm\src (reference). Installed from npm: **openfilm@0.4.1** (published 2026-11-20, maintainer animspark, integrity sha512-Lk+ZaiKN...ZTQ==) at D:\Tools\openfilm\app with `npm install --ignore-scripts --save-exact`. 9,728 stars, MIT, org created 2026-10-02 (youngest account on the list).
- What it is: films as web pages (film.html with iframe shots), `openfilm render` makes an MP4, plus Studio editor and "get" for music and sound effects from its free library. Only 3 runtime npm packages (playwright-core, onnxruntime-web, mediapipe).
- Code read: it talks to openfilm.dev (its own service: library search, anonymous community install counts, account/agent relay), plus optional provider hosts (OpenAI, OpenRouter, fal, ElevenLabs, DeepSeek) only when you connect keys. No keys entered. I set OPENFILM_NO_STATS=1 and OPENFILM_NO_UPDATE_CHECK=1 and OPENFILM_HOME=D:\Tools\openfilm\home in the smoke test; use the same each time. The first render downloaded Playwright's Chromium to `C:\Users\kingz\AppData\Local\ms-playwright` (274 MB, user level, Microsoft CDN) which is outside D:\Tools. The desktop app and `openfilm update` (self-updater) were NOT used.
- Smoke test: 4 s 1920x1080 30 fps film (a text slide I wrote), 120 frames, 5.9 to 6.4 s render, h264_nvenc, 2 browser workers, output ffprobe-confirmed 4.0 s. VRAM peak sampled 1,576 MiB vs 1,262 idle.
- For Zac: possible agent-edited video builder with a timeline editor and Premiere/Resolve export, useful for Post-Production promos and Ian-style trailers' title cards. Free library music/sfx licenses not audited, check before use. The repo's `skills\openfilm` is NOT enabled; to use with Claude Code run it in a project folder only.
- Run (use bash or set the env vars first):
  - `set OPENFILM_HOME=D:\Tools\openfilm\home & set OPENFILM_NO_STATS=1 & set OPENFILM_NO_UPDATE_CHECK=1`
  - `cd /d <film folder>` then `node D:\Tools\openfilm\app\node_modules\openfilm\bin\openfilm.mjs render`
- Quality verdict: capable and polished, but the biggest surface area (service calls, accounts, auto-update). Fine for local renders, treat `open`, `update` and any account sign-in as off limits without Zac's yes.

## 9. lemo-opuscar (lemomo-ai): NEEDS ZAC
- Commit read at vet time: 439b98af08b04400f8fd8a8dd19cd773c0c96532. 22,516 stars, last push 2026-11-26, 254 MB. Not installed, no D:\Tools folder.
- What it is: 99 film-style prompts for Claude Code (each a style prompt plus a demo film built in code), with tooling.
- License is custom (LICENSE plus REUSE.toml): code MIT; Markdown docs and the image prompts CC BY-NC 4.0; demo films CC BY 4.0; third-party fonts, music and footage keep their own licenses. It states "Films you make with the library are yours, commercial films included, and need no credit" and grants a commercial permission to follow and adapt the docs for your own films, but selling the docs or embedding them in a product needs a commercial license. Under the install rule (none or custom license = do not install) it was skipped. On my read the terms fit Zac's use, but it is his call. Code beyond the license file was not read; it also ships voice and music requirement files.
- To install if Zac agrees: clone at the SHA above into D:\Tools\lemo-opuscar, `npm ci --ignore-scripts`, read `requirements*.txt` before any pip.

## Skills or MCP servers
No repo here shipped an MCP server. Skills shipped: motion-video-kit (`business-motion-film`), motionmaxxing (SKILL.md), huashu-motion (`skills/huashu-motion`), openfilm (`skills/openfilm`). None enabled globally. Enable per project by copying the skill folder into that project's `.claude\skills\`.

## Disk and safety notes
- D:\Tools new folders: manimgx, motion-video-kit, motionmaxxing, huashu-motion, openfilm. Sizes measured: manimgx 710 MB (repo clone 418 MB plus Python 3.13 and venv), huashu-motion 96 MB, motionmaxxing 47 MB, openfilm 452 MB (repo clone, npm app, home), motion-video-kit 1 MB. Chromium for openfilm 274 MB in the user AppData.
- Nothing needed admin, no PATH or startup change. The uv-fetched Python 3.13 lives only in D:\Tools\manimgx\_python.
- Smoke test outputs and test projects are in D:\WKP\scratch (gitignored). Shallow read-only vet clones of all 9 repos (about 1.1 GB, never executed) remain in D:\WKP\scratch\vet; deleting them was blocked by the permission classifier, so Zac or Jarvis can delete that folder. Installed copies are the pinned ones in D:\Tools.
- Not verified: GPU weights for any repo (none downloaded), voice sync in manimgx, openfilm Studio and library license terms, FreeVideo performance, issue search for 6 repos (rate limit), VRAM readings are nvidia-smi samples at half-second intervals so true peaks may be higher.
