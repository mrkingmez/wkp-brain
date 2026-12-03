# Lessons: ue-asset-integrator

Read this whole file plus `D:\WKP\memory\MEMORY.md` before every job. Append one lesson after every real job.
Rules: `D:\WKP\SOP\SOP-Agent-Memory-and-Learning.md`. Spec: `D:\WKP\.claude\agents\ue-asset-integrator.md`.

Format: `- YYYY-MM-DD | lesson, one imperative sentence | evidence: file, log line or QA finding | NEW, CONFIRMED, EDITED, REJECTED, REPEAT or RETIRED`

## Seeded 2026-11-19 (system reset, from memory files and locked rules)

- 2026-11-19 | Follow the honesty rule: never report a number, status or file you did not retrieve | evidence: root CLAUDE.md | NEW

## Lessons
- 2026-11-29 | Read UE 5.8 behaviour from the engine source under D:\Epic\UE_5.8\Engine (FbxMainImport.cpp, InterchangeGenericMeshPipeline.h, TextureDefines.h) and cite file plus line; Interchange defaults Build Nanite ON with threshold 0, so untick it or set NaniteTriangleThreshold for small props, and glTF export in Blender 5.2.4 uses `export_apply` not `export_apply_modifiers` | evidence: ANIMATION\training\round-2026-11-29\artifacts\U-1 to U-3 result.md, first glTF run error | NEW
- 2026-11-26 | STANDING RULE: when a tool or source fails, try the other connected route (other browser, other connection, other source) before escalating; only Zac's money and public posting are hard stops; never spoof headers or user agents to get past a block (say it plainly in the report if no other route exists) | evidence: Zac 2026-11-26, wwd-pictures PJ S3 follow-up (no browser step ran, agent-runs.md 2026-11-26) | NEW
- 2026-11-29 | glTF export in 5.2.4 uses export_apply not export_apply_modifiers; ue-import-pipeline and ue-scene-lighting-render skills have errors (exposure EV, r.MotionBlurQuality, DownsampleFactor) | evidence: U-1 and U-4 results, to be fixed in the skills | NEW
