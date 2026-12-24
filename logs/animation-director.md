# animation-director log

2026-10-31: department created (Zac). Director, 3 Blender benches, 2 Unreal benches. Skills in training. See ANIMATION\CLAUDE.md.

2026-11-05: Zac (via Jarvis) uploaded starterKit (8 files, extracted to ANIMATION\training\starterKit-2026-11-05\). Read all images. Wrote new skill blender-planar-head-modeling (chosen over extending blender-character-craft: that file is already long, this is a narrow drillable method). Settings from the 2.92 screenshot transcribed, 5.2.4 equivalents UNVERIFIED. Logged in animation-asset-log.csv as internal reference only (3D Total copyright). Plaster Head drill proposed, NOT run (no Blender work, Zac 2026-11-01). Benches used: none. Gate: n/a (training, no asset). Queued ANIM-2026-11-05-01 (training folder is in the repo and not gitignored). Files: .claude\skills\blender-planar-head-modeling\SKILL.md, ANIMATION\CLAUDE.md, data\assets\animation-asset-log.csv.

2026-11-13: job from Jarvis (Zac's answers ANIM-2026-11-05-02). No benches used, director did the research itself. Pulled caption text for S2, L1, B1, U1, U2 (H1 blocked, HTTP 429), tagged versions, wrote delta sheets (Blender checks headless 5.2.4 because the MCP link was down, Unreal docs only), wrote ANIMATION\VERSION-GAP-METHOD.md and the docx. Files: research\animation\2026-11-13-version-tags-and-delta-sheets.md, ANIMATION\VERSION-GAP-METHOD.md, D:\WKP Reports\Animation Tutorial Picks\2026-11-13 - Animation Training Version Tags.docx. Gate: research job, no asset, STANDARDS G.1 and G.2 applied (unverified items listed). S1 and R1 not processed, not on yes list.

## 2026-11-13 | Boat and sci-fi ship tags and delta sheets | asked by Jarvis for Zac (ANIM-2026-11-05-02)
Benches: none (done by the director, headless Blender only). Zac approved BH1, BH2, SF1, SF2, SF3, rejected BH3, SF4, SF5. Captions pulled for the five, H1 retry still HTTP 429 (not worked around). Tags and delta sheets in researchnimation6-11-13-version-tags-and-delta-sheets.md section 5. Flags: Hard Ops, Mesh Machine, Dream UV paid third-party (native routes written), Ucupaint on profile but not in asset log, BH2 version corrected to 4.4 or 4.5. Gate: research only, no asset produced, STANDARDS not applicable. Skills not written yet, as ordered.

## 2026-11-24 | Previs method (free Blender previs for any shot) | asked by Zac via Jarvis
Benches: none (director built it, headless Blender 5.2.4 only, Blender MCP down). Files: D:\WKP\ANIMATION\previs\ (HOWTO.md, CHECKLIST.md, cards, renders), D:\Blender Projects\Previs Template v1.blend, D:\WKP Reports\Previs Method\2026-11-24 - Previs Method.docx. Proof: Ian garage wrench hand-off (2 runs, first staging failed hands-only, free third hand caught) and WWD cold open shot 1 (hand over face caught, shelf tangent seen by eye and left). Gate: STANDARDS A applies to assets, not to layout stand-ins, so G1 to G3 used (numbers read, images looked at, spend none). Open: engine adherence UNTESTED (T6), no qa-director pass.

## 2026-11-29 | B-17 taxi animation (order from Zac via Jarvis, RUBY TWO tie-in)
- Benches: blender-asset-scout (found CC0 B-17G GLB, row logged in animation-asset-log.csv). Build, rig split, animation, render done by animation-director headless (no MCP, no live Blender).
- Method: glTF split by loose parts into 4 props + 3 wheels, taxi path 41.6 m, props spin with motion blur, 313 frames Cycles OptiX 48 spl 1920x1080 24 fps.
- Files: D:\Blender Projects\B17\B-17 Flying Fortress v8.blend (v1 to v7 are test builds), B-17 Animation v2.mp4, 3 stills v2; copy D:\WKP Reports\B-17 Animation\2026-11-29 - B-17 Animation.mp4 plus credits txt. Scripts D:\WKP\scratch\b17\scripts\.
- Gate: looked at frames from 4 sides; wheels and props verified moving. Weak: model is mgg8's approximate-markings procedural B-17, 229k tris, no flaps/rudder motion, taxiway/trees are simple, prop disc is a faint added translucent disc. qa-media pending.

## 2026-12-07 | Wolfie Awards 2026 3D plan (asked by wwd-director, plan only)
- Benches: none. web-fetch agent for Meshy terms.
- Output: D:\WKP\WWD\reports\Award-Show-2026-3D-Plan.md. Trophy: reuse mesh, replace surface. Puppet: 2D. Unreal: no. Gate: not applicable, nothing built.
- Open: Zac's Meshy plan unknown (credit line covers it under current terms); asset log row due at first build session.

## 2026-12-07 | ai-filmmaker | FrostCast opening build package
Delivered to D:\WKP Reports\WWD FrostCast Opening\ (docx and prompts txt). Source and internal notes in WWD\reports\. Prompt checker PASS. No qa-director pass. Nothing generated, spent, posted or committed. Open: WWD-2026-12-07-01 (ReelDon likeness, not blocking).

## 2026-12-09 | WWD (Zac order) | Frozen Wolfie 3D trophy v1
Benches: none called, built headless by animation-director (Blender MCP down). Reused Meshy sculpt (log row added), crystal material, rebuilt base. Audit: fig 119.9k tris, 22 and 42 non-manifold edges at chest fur tufts, no loose, UV density spread wide (Meshy atlas). Gate notes in the report. Files in D:\Blender Projects\. No qa-director pass, no UE import test, nothing spent or posted.

## 2026-12-09 | WWD (Zac) | Trophy v2 crystal
Re-material clear faceted glass, v2 blend, renders and exports overwritten same names, neutral and head close-up added. Not re-audited, no second QA, no Unreal import. Floor still a soft pale pool.
2026-12-17 ai-filmmaker: FrostCast cold open rework (boards, look canon, video prompts, shot-to-board map). See agent-runs.md.
- 2026-12-22 | Firefly Graph research and training (asked by Zac). Benches: web-fetch for research. Gate: STANDARDS.md not applicable (no 3D asset). Files: D:\WKP Reports\Firefly Graph\2026-12-22 - Firefly Graph.docx, ANIMATION\Firefly-Graph-2026-12-22.md, lessons in 7 agent files. No login, no credits.

## 2026-12-23 | ai-filmmaker | FrostCast opening, 30 seconds
Same files in the FrostCast Opening reports folder updated. Benches: graphic-design (stills), ai-video-prompt-checker (PASS). Nothing generated, spent or posted.
