# QA: Frozen Wolfie 3D Trophy v1 (animation-director, 2026-12-09)
Scope: lean pass, STANDARDS.md sections A, E, G. Report only, no edits.

## Verdict: FAIL (fixable by description and one repair, no re-render needed for the report items)

## Blockers
1. G.1 Report lacks the required numbers. Docx and md give "about 123,000 triangles", 0.40 m and 0.48 m. No measured tri count, no texture sizes, no UV status line, no line-by-line checklist, no angles list, no weak-points list. File: `D:\WKP Reports\WWD Award Show\2026-12-09 - Frozen Wolfie Trophy 3D.docx`, `D:\WKP\WWD\reports\Frozen-Wolfie-Trophy-3D.md`.
2. G.2 and E.2 "Unreal-ready" (docx Files section, md Files section) is a claim nothing looked at. Unreal import was not tested (author-confirmed). Fix: say "Unreal import: not available (not tested)".
3. E.3 and E.4 not stated: collision, LODs, Nanite decision, texture compression and sRGB flags are not in the report. Fix: state each one, or "not available".
4. A.4 clean geometry: 22 non-manifold edges at chest fur (author-known) ship in the FBX and GLB. Fix: repair, or report as a miss with the file named.
5. A.5 triangle budget: main file about 123k is over the hero prop band (5k to 30k). The only reason ("offline") is in the author brief, not in the report. Fix: state the reason in the report and name the Lite 29k file as the Unreal-budget option.
6. A.10 four angles are present (front and three-quarter stills, turntable frames at 0, 30, 60, 90 show side, back and three-quarter), but no close-up on the face or the most detailed area was shown. Fix: add one face or crystal close-up render.

## Checked and passing
- Turntable mp4: h264, 1280x720, 24 fps, 120 frames, 5.000 s, yuv420p, no audio stream. Frames t_0000 to t_0119 present (120 PNGs).
- Front and three-quarter PNGs: 2048x2560 RGBA, transparent background, as the docx says.
- Texture T_FrozenWolfie_Wolf_BC.png: 2048x2048 (power of two, A.7).
- Docx: 0 em dashes, 0 en dashes. No tool-setting or button steps. Meshy credit line present and matches asset log row (verdict USABLE WITH CREDIT LINE until plan proof; commercial_ok "LIKELY YES, plan unproven").
- Asset log last row (2026-12-09 Meshy trophy mesh): present, license and credit recorded, price 0.

## Notes (do not block)
- A.1 reference match: the render is smooth and glossy. The reference crystal look (Crystal Wolf Trophy, 2025 image) is textured with fur strands. Only one reference was viewed closely in this pass, so the match call is partial.
- A.6 texel spread (wide, per author) and the rendered chest fur are unresolved; the author already lists both.
- Zac's 2026-11-01 bar: the figure reads as a muscular wolf man with stiff legs and a tail that reads as a stuck-on piece in the side frames. Judge against the bar; the report should say how it was judged.
- Not run (NOT AVAILABLE in this pass): headless Blender scene read (tris, dimensions, UV, non-manifold count), FBX and GLB inspection, Lite file check, Unreal import. Blender MCP status not queried. Numbers above come from the author text and file metadata only.

## Spend
None seen. Asset log says price 0 and no Meshy purchase by this job.
