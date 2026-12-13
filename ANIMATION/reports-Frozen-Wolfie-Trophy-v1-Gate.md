# Frozen Wolfie Trophy v1, gate notes (animation-director, 2026-12-09)
Internal. Numbers read from the saved .blend with audit_asset.py (headless Blender 5.2.4) and by re-importing the FBX and GLB.

Reference checklist (two 20251224 crystal stills): upright muscular wolf PASS; clenched fists PASS; bushy tail PASS; round glossy black base PASS; blank front plate PASS (separate metal plate); glowing translucent crystal with inner light PARTIAL (glow, rim and flecks added; surface is smooth glossy, the 2025 stills show a fur-textured crystal; head and fur detail from the Meshy sculpt).

- SM_FrozenWolfie_Trophy: 123,324 tris, 0 loose, 22 non-manifold edges (chest and neck fur tufts, from the Meshy sculpt, NOT repaired, ship in FBX and GLB), UVMap only, 3 materials. Dims 0.300 x 0.314 x 0.482 m, scale 1, rotation 0, origin base centre on Z 0, front faces -Y.
- SM_FrozenWolfie_Trophy_Lite: 29,310 tris, 42 non-manifold edges, same dims and materials.
- A5 reason: main file is the offline render and Nanite candidate (sculpt detail); Lite is the real-time version under 30k.
- UV: figure texel density runs about 7x between 5th and 95th percentile (Meshy atlas, left as is); nameplate density is about 15x higher (plain metal, no texture); cap faces under the base share the atlas (hidden). UV overlap WARN stays for these.
- Texture T_FrozenWolfie_Wolf_BC.png 2048 x 2048, sRGB. GLB carries only the base colour texture; the blue tint, glow, rim and flecks are Blender nodes and do not export. Needs a Unreal material.
- E2 Unreal import: not available, never tested. E3 collision: none made; use simple box or capsule in UE. LODs: Main plus Lite, no auto LODs. Nanite: recommended for Main, not set or tested. E4 texture compression: Default sRGB BC, not set or tested.
- Re-import in Blender: FBX and GLB measure 0.30 x 0.3137 x 0.482 m.
- Angles viewed: front, three-quarter, side, back (stills), turntable frames 0, 30, 60, 90, head close-up.
- Alpha: PNGs are colour type 6 (RGBA). Close-up is composited off-centre low; refine if used.
- Weak: smooth glossy surface rather than fur-textured crystal; stiff legs in side view (Meshy pose); floor pool of light in the turntable; Blender MCP was down so no live `look`.
- License: Meshy plan unproven, credit line required until proof. Logged in animation-asset-log.csv.
- Spend: none.

## v2 update (2026-12-09, Zac: more crystal, less blue ice)
Re-material: clear glass (Principled, transmission 1.0, roughness 0, IOR 1.55, faint cool tint), no glow, no texture. Same sculpt decimated to about 6.9k tris and flat shaded for facets. Non-manifold re-cleaned after decimation (count not re-audited). Saved as `Frozen Wolfie Trophy v2.blend`; v1 kept. Exports and renders overwrote the same names. Blender has no dispersion input on this Principled node, so prismatic colour fringing is NOT present; sparkle comes from facets and refraction. Checked on dark background and on the Hidden Gem 4x5 nominee card (composite, not saved). Floor light pool fixed by lowering floor specular. Not re-audited with audit_asset.py, no second QA, no Unreal import.

Zac approved v2 on 2026-12-09 ("looks sick"). Neutral variants dropped and deleted. Exports re-imported and measured from v2. No further look changes.

## v3 (2026-12-10, Zac: wolf read as a grey blob, add ice-blue diffraction)
Material rebuilt in v3.blend as three Glass BSDFs (R, G, B channels, IOR 1.50, 1.545, 1.60) for rainbow dispersion at cut edges, pale ice-blue tint toward the feet (object Z ramp), small Fresnel rim glow. Same mesh as v2, so exports NOT redone (they carry geometry only; the glass look needs an Unreal material). Stills lit with a dark world, two strip keys, two blue-white back rims, soft backlight. Checked on pure black, the Hidden Gem 4x5 social card and the Winner Video Kit Nominee Card. Floor reflection is only in the turntable (transparent stills have no floor). Top base tier still reads silver from reflected lights. No QA pass.

## v4 (2026-12-10, Zac: legs read as a blob)
v4.blend: v3 material plus Volume Absorption (smoky dark-blue core, density 110), calmer rim glow, less blue at feet, matte dark plinth top (roughness 0.55). Card stills now Front (az 0, el 3) and ThreeQuarter (az 55, el 6) so the tail sits clear of the legs. DarkPreview jpgs on navy (8,14,28) added. Checked at 400 px on navy, the Hidden Gem 4x5 card and the Winner Video Kit Nominee Card. Turntable NOT re-rendered (still v3 look). v3 stills archived in _old3. Exports unchanged. No QA.
