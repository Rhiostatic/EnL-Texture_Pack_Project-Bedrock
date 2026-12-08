# Changelog

## v26.12.08 — manifest 1.0.29

Gap fill from the official Faithful 64x Release 16 Bedrock pack (CurseForge file `10144190`, `Faithful-64x-Release-16.mcpack`). Display name stays `v26.12.08 Choice Textures`. Header and module `1.0.28` → `1.0.29`. UUIDs unchanged. `pbr` kept. No existing Choice color texture was replaced. `ui/panoramahdr_*` was not added.

- 114 color textures Choice did not have. 103 are vanilla 26.70 paths at 4× the sample-pack size. 11 are Music on the Move paths that are not in bedrock-samples `v1.26.70.26-preview` (disc press block, blank disc, track disc, dyed track disc, three empty disc-press slots).
- 28 texture sets and `*_mers.tga` maps for the new block, item, entity, and `particle/shelf_mushroom_particle` colors. `format_version` `1.21.30`. UI, GUI, and map icons have no sets. 27 MERS maps were 24-bit and were rewritten as uncompressed 32-bit with alpha 0. `dummy_mers.tga` was already 32-bit and was copied unchanged.
- `textures_list.json` gained 142 rows (114 colors and 28 MERS paths).
- Choice's `terrain_texture.json` already had the Deep Freeze keys. No new vanilla key was missing from that partial override. Music on the Move keys are not in the 1.26.70 samples atlas.

## v26.12.08 — manifest 1.0.28

Display name dropped the `a` (`v26.12.08a` → `v26.12.08 Choice Textures`). Header and module version `1.0.27` → `1.0.28` so Minecraft treats it as a new revision. UUIDs unchanged. No texture changes.

## v26.12.08a — manifest 1.0.27

Merged main after Deep Freeze (#88, `82dcd83d`). Main was `1.0.26` and `v26.12.08 Choice Textures`. This fork is `1.0.27` / `v26.12.08a Choice Textures`. UUIDs unchanged. `pbr` and `min_engine_version` `[1, 21, 120]` kept. The only manifest conflict was the patch number (`1.0.25` vs `1.0.26`).

- 36 Faithful 64x Release 16 texture sets plus their `*_mers.tga` maps, from commit `db131873`. `format_version` `1.21.30`, color pointed at Choice's file, no heightmap or normal. UI and panoramas excluded. `textures/particle/freezing` included.
- Jukebox side and top replaced the old uniform-MERS sets. The uniform generator now reports 1,284 sets; those two are hand-authored image MERS and are left alone on re-run.
- Ten MERS maps were 24-bit. They were saved as 32-bit with alpha 0 so the MERS layer is 4-channel. RGB is Faithful's. Listed in `credits/SOURCE_TRACKING.md`.
- `textures_list.json` lists each new `*_mers` path.

## v26.11.13 — manifest 1.0.25

Vibrant Visuals phases 1 and 2, merged with main after #80 (`4c3c6e7f`, torches and flipbooks) and #83 (`db0651c6`, suspicious gravel). Main was `1.0.24`. This branch is `1.0.25`. No `.mcpack` is committed.

- Manifest: `capabilities` `pbr`, `min_engine_version` `[1, 21, 120]`, header and module version `[1, 0, 25]`. UUIDs unchanged. `product_type` stays `addon`.
- `pack.name` stays `v26.11.13 Choice Textures`. Description unchanged. Main already used that display name, so the lang file did not conflict.
- `pbr/global.json` fallback MERS `[0, 0, 255, 0]` for blocks, actors, particles, and items.
- 1,286 block texture sets so VV samples Choice colors, including torches (`copper_torch` and `soul_torch` are the 64×64 sheets from #80) and `suspicious_gravel_0`–`3`. Uniform MERS matches the global fallback. `suspicious_gravel_0_v3` has no vanilla texture set, so none was generated.
- Overworld lighting copied from bedrock-samples v1.26.60.5. Noon sun only: `[255, 227, 215]` → `[255, 223, 204]`. 78 client biomes retargeted. Nether, End, ice spikes, mushroom fields, and pale garden stay on vanilla lighting.
- Policy: `CHOICE_PACK.md` rule 2 and `credits/SOURCE_TRACKING.md` allow VV in phases. PBR map images still need a phase and a provenance entry.
