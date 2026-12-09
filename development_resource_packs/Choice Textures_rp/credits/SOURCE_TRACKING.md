# Choice Textures — texture source ledger

Running list of **where files came from**.
We cannot retroactively tag every PNG already in the pack. New fills **must** get a dated entry here. Known buckets from earlier sessions are recorded below so we stop guessing.

Pack path: `development_resource_packs/Choice Textures_rp/`

## How to log a fill

1. Fill **holes only**. If the file already exists in Choice, do not replace it and do not claim it in a new source row.
2. Add a dated section with: Minecraft version, source pack + version, rule used, file list.
3. Credit licenses stay under `credits/` (do not edit Faithful `LICENSE.txt`).
4. Vibrant Visuals PBR maps (`_mer` / `_mers` / `_normal` / `_heightmap`) are added only in the phase that calls for them, and that phase must log source and provenance here. Do not import those maps while filling color holes. Education Edition stays out. Generated block `.texture_set.json` files are pack config, not art imports; see 2026-11-13.

## 2026-12-09 — Vibrant Visuals lighting test 1.0.31 (no art)

- **Not an art fill.** No color PNG/TGA was replaced. No PBR map images were added.
- **Pack rev:** display stays `v26.12.08 Choice Textures`. Manifest header and module `1.0.30` → `1.0.31`. UUIDs unchanged. `pbr` kept.
- **JSON:** midtone saturation `0.88` → `0.92`, midtone contrast `1.0` → `1.05`. Temperature stays `6500` / `color_temperature` (higher Kelvin is warmer on that type). Low-sun colors → `[255, 214, 165]`. Noon sun stays `[255, 223, 204]`. `atmospherics/atmospherics.json` is the v1.26.60.5 default with identifier `choice:default_atmospherics` and blue-dominant sky colors moved halfway toward gray. The 78 overworld client biomes point at it. Nether atmospheres stay vanilla.
- **Docs:** `docs/vibrant-visuals/lighting-test-1.0.30.md`. Outside the pack. Not in the `.mcpack`.

## 2026-12-09 — Vibrant Visuals lighting test (no art)

- **Not an art fill.** No color PNG/TGA was replaced. No `_mer` / `_mers` / `_normal` / `_heightmap` images were added. No atmospherics, fog, water, or cubemap JSON.
- **Pack rev:** display stays `v26.12.08 Choice Textures`. Manifest header and module `1.0.29` → `1.0.30`. UUIDs unchanged. `pbr` kept. `min_engine_version` stays `[1, 21, 120]`.
- **JSON:** `color_grading/color_grading.json` (`format_version` `1.21.90`, identifier `choice:default_color_grading`, tone map `hable`). Sun peak illuminance `100` → `75` (`roofed_forest` `70` → `52.5`). Sunrise and sunset sun colors move to peach. Moon peak `0.4` → `1.2`, color `[190, 200, 225]`. The 78 phase 2 client biomes point at the new grade. Five Nether client biomes are copied from bedrock-samples `v1.26.60.5` with only `color_grading_identifier` changed; their lighting stays `minecraft:nether_lighting`.
- **Docs:** `docs/vibrant-visuals/lighting-test-1.0.30.md`. Those files are outside the pack and are not in the `.mcpack`.

## 2026-12-08 — Bedrock 26.70 gap fill from Faithful 64x Release 16 (official)

- **Rule:** holes only. If Choice already had the color file, it stayed, including where Faithful R16 changed the art. Education Edition stays out (`border`, `build_allow`, `build_deny`, `book_portfolio`, chalkboards, `spawn_egg_agent`, `entity/agent`, NPC sheets). The legacy `spawn_egg.png` / `spawn_egg_overlay.png` pair removed on 2026-09-30 stays removed. No `ui/panoramahdr_*` and no `environment/sun_vv`.
- **Vanilla:** Mojang `bedrock-samples` tag `v1.26.70.26-preview` (`5da555cd`, 2026-11-20). That is still the latest 1.26.70 tag. No stable 1.26.70 tag was published. Choice was missing 811 vanilla color stems (372 named by sample JSON, 439 present in the pack but not named there).
- **Source:** CurseForge file `10144190`, `Faithful-64x-Release-16.mcpack` (uploaded 2026-12-08, header name `Faithful 64x - Release 16`, version `[15, 0, 0]`, `min_engine_version` `[1, 26, 70]`). Color sheets copied from that archive are 4× the vanilla pixel size. GitHub `Faithful-Resource-Pack/Faithful-64x-Bedrock` `@bedrock-latest` moved the same day to `e5068d9051fa8c757b00ef50fec97860e9480b9e` (2026-12-08 22:04 +0100, message `MERS`). Its color PNGs match the mcpack. Fourteen spear `*_mers.tga` files differ; Choice already had the spear color sheets, so those maps were not imported. The earlier Deep Freeze import used `db131873`.
- **Copied color (114):** Music on the Move: `blocks/disc_press_arm`, `disc_press_base_bottom`, `disc_press_base_side`, `disc_press_base_top`, `disc_press_disc`, `items/blank_disc`, `items/track_disc`, `items/track_disc_dyed`, `ui/disc_press_block_empty`, `ui/disc_press_disc_empty`, `ui/disc_press_dye_empty`. Entities: sixteen `entity/cushion/*_cushion`, `entity/dummy`, `entity/poplar_sign`, `entity/poplar_hanging_sign`. Particle: `particle/shelf_mushroom_particle`. Map icons: `abandoned_camp`, `ancient_city`, `desert_pyramid`, `mineshaft`, `warm_ocean_ruins`. GUI: `gui/gui`, the `gui/controls/*` touch buttons (including pressed states), `gui/newgui/X`, `XHover`, `XPress`, and the three filled-checkbox sheets. UI: Add-Ons icons, achievements and marketplace pause icons, armor and smithing and template slot overlays, bundle background, category icons, effect backgrounds, nautilus armor slot, furnace toggles, world-template glyphs, locator bar dots and arrows, party glyphs, perspective, pick block, social icons, ride/exit buttons, and `breath_of_the_nautilus_effect`.
- **PBR:** 28 `.texture_set.json` files plus `*_mers.tga`, for every new block, item, and entity color, and for `shelf_mushroom_particle`. `format_version` `1.21.30`. `color` is the same-folder stem. `metalness_emissive_roughness_subsurface` names the matching `*_mers` image. No heightmap and no normal. UI, GUI, and map icons have no sets. Twenty-seven MERS maps were 24-bit RLE TGA. They were rewritten as uncompressed 32-bit TGA with Faithful's RGB and alpha 0. `entity/dummy_mers.tga` was already 32-bit and was copied unchanged. Each new color and MERS path was inserted into `textures/textures_list.json` (142 rows).
- **Not wired into `terrain_texture.json`:** Choice's file is a partial override (54 keys) and already contains the Deep Freeze keys from #88. The other vanilla keys merge. `v1.26.70.26-preview` has no disc-press keys. The add-on supplies those, and these PNGs use the paths Faithful ships. `flipbook_textures.json` was not edited.
- **Spawn eggs:** the only vanilla `spawn_egg_*` icon Choice lacked is `spawn_egg_agent` (Education). It was not added. Frostbite was already in the pack.
- **Faithful had a file but not at 4×, left as vanilla:** `entity/horse2/horse_markings_none`, `entity/iron_golem/cracked_none`, `entity/llama/decor/decor_none`, `entity/wolf/wolf_armor_cracked_none` (still 16×16), `ui/Envelope` and `ui/pointer` and `ui/friendsbutton/navbar-friends-icon` (2×), `ui/locator_bg` (728×20 against vanilla 12×5).
- **Faithful had no file (still vanilla), among paths sample JSON names:** camera block `camera_front`, `camera_back`, `camera_side`, `camera_top`, `entity/camera_tripod`, particles `ominous_spawning`, `pixel`, `vault_connection`, horse-armor and horse-markings `none` sheets under `entity/horse/` and `entity/horse2/armor/`, plus the UI icons Choice still does not override. `entity/frostbite/baby_frostbite.png` is still absent from Faithful; #88 left it out because it matches `frostbite_baby`. No pocket-jukebox texture was in this Faithful pack.
- **Pack rev:** display stays `v26.12.08 Choice Textures`. Manifest header and module `1.0.28` → `1.0.29`. UUIDs unchanged. `pbr` kept. `min_engine_version` stays `[1, 21, 120]`.

## 2026-12-08 — Display name, no art

- **Pack rev:** display `v26.12.08a Choice Textures` → `v26.12.08 Choice Textures`. Manifest header and module `1.0.27` → `1.0.28`. UUIDs unchanged. No texture files changed.

## 2026-12-08 — Deep Freeze Vibrant Visuals maps (Faithful 64x Release 16)

- **Follows** the color import in the section below (PR #88, now on main). This entry is the MERS half that #88 left for this fork.
- **Source:** `Faithful-Resource-Pack/Faithful-64x-Bedrock` `@bedrock-latest` commit `db13187357bd0cc35e1f0f9a5d25a60899d31be2` (Faithful 64x - Release 16, 2026-12-07). Same commit as the color PNGs. License file under `credits/faithful64/` was not edited.
- **Copied:** 36 `.texture_set.json` files and 36 `*_mers.tga` maps. `format_version` `1.21.30`. Each set's `color` is the Choice filename stem in the same folder. `metalness_emissive_roughness_subsurface` names the matching `*_mers` image. No heightmap and no normal, which matches both Faithful's files and the sets already in this fork.
- **Blocks (24):** `brittle_ice_0`–`3`, `icicle_base`, `icicle_middle`, `icicle_tip`, `icicle_tip_merge`, `icicle_frustrum`, `icicle_side`, `icicle_top`, `ice_crystal`, `packed_ice_bricks`, `chiseled_packed_ice`, `snow_bricks`, `calcite_pillar_side`, `calcite_pillar_top`, `polished_calcite`, `polished_calcite_bricks`, `polished_calcite_slab_side`, `chiseled_soulshale`, `jukebox_bottom`, `jukebox_side`, `jukebox_top`. Jukebox side and top replace the earlier uniform-MERS sets.
- **Entity (2):** `textures/entity/frostbite/frostbite`, `frostbite_baby`.
- **Items (9):** `ice_ball`, `icicle`, `ice_crystal`, `music_disc_flurry`, `potion_bottle_freezing`, `potion_bottle_splash_freezing`, `potion_bottle_lingering_freezing`, `tipped_arrow_freezing`, `spawn_eggs/spawn_egg_frostbite`.
- **Particle (1):** `textures/particle/freezing`. Not UI. Panoramas and UI icons have no sets.
- **Channel fix:** Faithful's MERS for `brittle_ice_0`–`3`, `chiseled_packed_ice`, `ice_crystal` (block and item), `packed_ice_bricks`, `spawn_egg_frostbite`, and `particle/freezing` are 24-bit RLE TGA (RGB only). A MERS image has to be 4-channel or the set is invalid. Those ten were rewritten as uncompressed 32-bit TGA with the same RGB and alpha 0 (subsurface 0). The other 26 maps were already 32-bit and were copied unchanged.
- **Preload:** each `*_mers` path was added to `textures/textures_list.json` directly under its color row.
- **Pack rev:** display `v26.12.08a Choice Textures`; manifest `1.0.26` on main → `1.0.27` here. UUIDs unchanged. `pbr` kept. `min_engine_version` stays `[1, 21, 120]`.

## 2026-11-13 — Vibrant Visuals phases 1 and 2 (no PBR map art)

- **Not an art fill.** No color PNG/TGA was replaced. No `_mer` / `_mers` / `_normal` / `_heightmap` images were added.
- **Pack rev:** display `v26.11.13 Choice Textures`; manifest header+module is `1.0.25` after merging main (`1.0.24` from #80 and #83). UUIDs unchanged; `pack.description` unchanged. `min_engine_version` `[1, 21, 30]` → `[1, 21, 120]`. `capabilities`: `pbr`. `metadata.product_type` stays `addon`.
- **Block texture sets:** generated by `tools/choice_vv/generate_block_texture_sets.py` for Choice block colors that vanilla `bedrock-samples` **v1.26.60.5** already locks with a texture set (1,286 files, including torches and `suspicious_gravel_0`–`3` once #80 and #83 were on main). Each set points `color` at the Choice file in the same folder and sets uniform MERS `[0, 0, 255, 0]` (the documented fully-rough fallback). `suspicious_gravel_0_v3` has no vanilla texture set, so none was generated.
- **Lighting:** copied from that same vanilla tag and retargeted to `choice:` identifiers. The only numeric change is the shared overworld noon sun, `[255, 227, 215]` → `[255, 223, 204]`. Ice spikes, mushroom fields, pale garden, Nether, and End stay on vanilla lighting. Client biome copies change only `lighting_identifier`.
- **Docs:** `docs/vibrant-visuals/`. Those files are outside the pack and are not in the `.mcpack`.

## 2026-12-08 — Bedrock 26.70 Deep Freeze from Faithful 64x Release 16

- **Branch:** `cursor/choice-deep-freeze-26-70-8b33`
- **Rule:** new and changed Deep Freeze textures only. Existing Choice art for older blocks and items stays, except the jukebox side/top (vanilla changed those too) and `ui/panorama_0`–`5` (Choice already overrides panoramas, so the old sheets would hide the new menu).
- **Vanilla diff:** Mojang `bedrock-samples` `v1.26.70.26-preview` vs `v1.26.60.5`. No stable 1.26.70 tag was published yet. Terrain atlas gained 19 keys and no old keys changed. Item atlas gained `ice_ball`, `ice_crystal`, `icicle`, `record_flurry`, and `spawn_egg_frostbite`, and appended freezing to the drinkable, splash, lingering, and tipped-arrow arrays. `flipbook_textures.json` did not change. The only changed color PNGs were `jukebox_side`, `jukebox_top`, and `ui/panorama_0`–`5` (plus `ui/panoramahdr_*`, which Choice does not override).
- **Source:** Faithful 64x - Release 16, `Faithful-Resource-Pack/Faithful-64x-Bedrock` `@bedrock-latest` (`db13187357bd0cc35e1f0f9a5d25a60899d31be2`, 2026-12-07). Header name on that commit is `Faithful 64x - Release 16`, `min_engine_version` `[1, 26, 70]`. Color PNGs only. Every copied sheet is 4× the vanilla 26.70 pixel size, except the panoramas, which Faithful also ships at vanilla's 1024×1024.
- **Skipped:** `*.texture_set.json`, `*_mers.tga`, and the `pbr` capability (those stay for the Vibrant Visuals fork, PR #85). `textures/entity/frostbite/baby_frostbite.png` (vanilla ships it byte-identical to `frostbite_baby.png`; the frostbite entity uses `frostbite_baby`, and Faithful only has that file). `ui/panoramahdr_*`.
- **Choice does not ship `item_texture.json`.** No partial item atlas was added. Vanilla 26.70 keys pick up the new item PNGs: `ice_ball`, `ice_crystal`, `icicle`, `record_flurry` → `textures/items/music_disc_flurry`, `spawn_egg_frostbite` → `textures/items/spawn_eggs/spawn_egg_frostbite`, and the new last entries of `potion_bottle_drinkable` (index 31), `potion_bottle_splash` (30), `potion_bottle_lingering` (21), and `tipped_arrow` (21). The legacy `spawn_egg` array does not include frostbite.
- **Follow-up, same pack rev `1.0.26`:** after the first in-game test, Erik asked for the frostbite spawn egg. Copied Faithful's color PNG only, `textures/items/spawn_eggs/spawn_egg_frostbite.png` (64×64, 4× vanilla's 16×16), and listed it in `textures_list.json` between `spawn_egg_frog` and `spawn_egg_ghast`. Same wiring as the other dedicated `spawn_egg_<mob>` icons: Choice has no `item_texture.json`, and vanilla's `spawn_egg_frostbite` key already points at that path. Did not copy `spawn_egg_frostbite.texture_set.json` or `spawn_egg_frostbite_mers.tga`. Manifest was not bumped again.
- **Terrain keys added** to Choice `textures/terrain_texture.json`, matching vanilla 26.70 (indexed array for `brittle_ice`, not random variations). `polished_calcite_side` points at `textures/blocks/polished_calcite_slab_side`. `flipbook_textures.json` was left as-is.
- **Pack rev:** display `v26.12.08 Choice Textures`; manifest header and module `1.0.24` → `1.0.26` (draft PR #85 already uses `1.0.25`). UUIDs unchanged. `pack.description` unchanged. `min_engine_version` stays `[1, 21, 30]`: the new files are ordinary PNGs and terrain keys, and the blocks themselves exist only in game 1.26.70, which already has the atlas keys.
- **Mob variants:** the 26.70 vs 26.60 texture diff adds one mob, the frostbite. Textures used: `textures/entity/frostbite/frostbite.png` and `frostbite_baby.png`. No other new mob sheets in vanilla or in Faithful's branch.
- **Faithful had no 64× file for** these vanilla item PNGs, and vanilla `item_texture.json` does not reference them (the block items use the terrain keys above): `items/chiseled_packed_ice.png`, `items/chiseled_soulshale.png`, `items/packed_ice_bricks.png`, `items/polished_calcite_bricks.png`, `items/polished_calcite_slab_side.png`, `items/snow_bricks.png`.
- **UI:** Faithful has 4× sheets for every new UI texture (`c_active_hover`, `c_inactive`, `c_inactive_hover`, `c_inactivehover`, `shield`, `shield_pressed`, `freezing_effect`). No UI gap. `c_*` is referenced from vanilla `ui/inventory_screen.json`.

## 2026-10-12 — Revert Natural chicken and sea turtle sheets (#81)

- **Issue:** #81. Players disliked the Natural Texture chicken and turtle sheets that landed in #76 and #78.
- **Restored from** `a4250912` (parent of #76 / `2aaec2ad`), the Choice bytes from before that import. Every path already existed, so nothing was deleted.
- **Chicken (changed in #76 / `2aaec2ad`):** `textures/entity/chicken.png`, `textures/entity/chicken/chicken.png`, `chicken_cold.png`, `chicken_cold_baby.png`, `chicken_temperate_baby.png`, `chicken_warm.png`, `chicken_warm_baby.png`. There is no separate `chicken_temperate.png`; the temperate adult is `chicken.png` (the folder copy is the same blob).
- **Turtle:** `textures/entity/turtle/sea_turtle_baby.png` (changed in #76). Adult `textures/entity/sea_turtle.png` was still the old sheet after #76 and was replaced in #78 / `bd2bb102`; that file is restored from the same `a4250912` blob, which #76 did not touch.
- **References:** this pack has no entity or client-entity JSON. `textures_list.json` already lists these paths, so the preload rows stay.
- **Left alone:** every other Natural animal sheet from #76 and #78, plus chicken and turtle items, spawn eggs, eggs, potions, and turtle armor.
- **Pack rev:** display `v26.10.12 Choice Textures`; manifest header+module `1.0.21` → `1.0.22`; UUIDs unchanged; `pack.description` unchanged.

## 2026-10-04 — Tame cats and wolves, leftover adults → Natural Texture Pack 1.0.89

- **Branch:** `choice/natural-tame`
- **Issue:** #75 follow-up. Erik approved this Marketplace art in Choice.
- **Source:** Natural Texture Pack 1.0.89, pack path `Packs Used to Build EnL from/32x/Natural_1.0.89`. Files came from the attached export (pack-relative paths), not a fresh clone. Credit: Natural Texture Pack by Mojang / Marketplace.
- **Scope:** Choice Textures entity textures only. Animation Essentials, Animation Extended, and spawn eggs were not changed. Display name stays `v26.10.04 Choice Textures`. Manifest header and module `1.0.19` → `1.0.20`. UUIDs and `pack.description` unchanged.
- **Converted:** seven baby-cat `.tga` files in the export are PNG data (`persian`, `ragdoll`, `redtabby`, `siamese`, `tabby`, `tuxedo`, `white` tame babies). Choice’s copies were real TGA, so those seven were rewritten as uncompressed 32-bit TGA (RGBA, bottom-up, alpha kept) before they replaced Choice. The other tame sheets were already real TGA and were copied as bytes.
- **Replaced tame sheets (23):** the nine cat and fourteen wolf tame / tame-baby files listed in the 2026-10-04 animal entry as still on the previous art. Each Natural sheet is exactly half the previous Choice size on both axes (same aspect) and still has an alpha channel.
- **Replaced adults that still differed:** `dolphin.png`, `polarbear.png`, `polar_bear.png`, `sea_turtle.png`, `squid.png`. Same half-size, same aspect, alpha kept. Natural’s `polarbear.png` and `polar_bear.png` are the same bytes, so both Choice paths now share that sheet.
- **Already identical to this Natural build, left as-is:** `glow_squid/glow_squid.tga`, all `fish/tropical_a` / `tropical_b` body and pattern sheets, `cat/allblackcat.png`, `cat/allblackcat_tame.tga`, `cat/redtabby.png`, `cat/redtabby_tame.tga`, `cat/siamesecat.png`, `cat/siamesecat_tame.tga`.
- **Left alone:** `cat/blackcat.png`, `cat/red.png`, `cat/siamese.png`. Choice has no entity or client-entity JSON. The only mention is a preload row in `textures_list.json`, so they were not remapped onto `allblackcat` / `redtabby` / `siamesecat`. `fish/clownfish.png` and `fish/fish.png` stay, because Natural has no entity sheet for them.
- **Odd:** Natural’s adult wolf tame sheets, including ashen, black, and chestnut from the earlier copy, are a collar only: 108 opaque pixels in a 16×14 block at the top, and the rest is fully transparent. Adult cat tame sheets (`tuxedo_tame`, `white_tame`, and the persian / ragdoll / other tame adults already in Choice) keep a body, but almost all of those pixels are alpha 1–16. About 96 collar pixels sit above alpha 16. Baby wolf tame sheets are the same idea at half size: a faint body (alpha 1–16) plus a small solid mark. That mark’s alpha mask still lines up with the previous baby (IoU about 0.96). Baby cat tame sheets are fully opaque and match the wild baby silhouette already taken from Natural. The previous Choice baby-cat tame sheets were a small mark, and `tabby_tame_baby.tga` had only 120 opaque pixels. Dolphin, polar bear, sea turtle, and squid alpha masks match the previous sheets (IoU 0.98–1.00) at half the old size. Natural’s `polarbear.png` and `polar_bear.png` are the same file.

## 2026-10-04 — Animal entities → Natural Texture Pack 1.0.89

- **Branch:** `choice/natural-animals`
- **Issue:** #75. Erik approved replacing existing Choice animal entity art (rule 4 exception).
- **Source:** Natural Texture Pack 1.0.89, Minecraft Marketplace (Mojang). Reference path `Packs Used to Build EnL from/32x/Natural_1.0.89`. The pack has no custom entity models; these sheets use vanilla UVs. Credit: Natural Texture Pack by Mojang / Marketplace.
- **Scope:** Choice Textures entity textures only. Animation Essentials and Animation Extended were not changed. Spawn eggs were not changed. Zombie, villager, creeper, dragon, and allay were not changed. Hoglin, strider, ghast, and happy ghast were not changed.
- **Resolution:** Natural is the 32× pack. 246 sheets are exactly half Choice’s previous size on both axes (same aspect). 29 sheets were already the same pixel size. Two differ from that 2× pattern and were still copied because the aspect and UV silhouette match: `bat_v2.png` (Choice 32×32 → Natural 64×64) and `sheep/sheep_baby.tga` (Choice 128×128 → Natural 32×32).
- **Copied:** 277 entity files whose path matched. 259 of those bytes changed. The legacy `textures/entity/horse/` set (18 files, including donkey, mule, markings, and horse armor) was already byte-identical to this Natural build, so those files are unchanged. Live horse skins are `textures/entity/horse2/`.
- **Follow-up:** 27 more Natural 1.0.89 sheets (7 cat baby PNGs, 18 wolf PNGs, 2 horse2 baby PNGs) copied at the same paths. Each is half the previous Choice size on both axes, same aspect. `horse2/horse_skeleton_baby.png` is more transparent than the old sheet (bone gaps); its opaque bounds still scale 2×, so the UV layout matches.
- **Left on the previous art:** 23 tame / tame-baby `.tga` files that are still unavailable. Cat: `persian_tame_baby.tga`, `ragdoll_tame_baby.tga`, `redtabby_tame_baby.tga`, `siamese_tame_baby.tga`, `tabby_tame_baby.tga`, `tuxedo_tame.tga`, `tuxedo_tame_baby.tga`, `white_tame.tga`, `white_tame_baby.tga`. Wolf: `wolf_tame.tga`, `wolf_tame_baby.tga`, `wolf_black_tame_baby.tga`, `wolf_chestnut_tame_baby.tga`, and the tame plus tame-baby sheets for rusty, snowy, spotted, striped, and woods. Also left because Natural had no matching path: `dolphin.png`, `polarbear.png`, `polar_bear.png`, `sea_turtle.png`, `squid.png`, `cat/blackcat.png`, `cat/red.png`, `cat/siamese.png`, `fish/clownfish.png`, `fish/fish.png`. Zombie horse, zombie nautilus, and zombified piglin sheets were not touched.
- **In Natural, not added** (Choice has no file at that path): `redcow.png`, `sheep/sheep_fur.png`, `rabbit/black.png`, `rabbit/caerbannog.png`, `wolf/wolf_collar.png`, `horse/armor/horse_armor_leather.png` (Choice keeps the `.tga`, which already matched Natural’s `.tga`).
- **Pack rev:** display `v26.10.04 Choice Textures`; manifest header+module `1.0.19`; UUIDs unchanged; `pack.description` unchanged. The follow-up did not bump the manifest again.

## 2026-09-30 — Spawn eggs → Faithful 64x r14, legacy egg icons removed

- **Branch:** `cursor/choice-faithful-spawn-eggs-1216`
- **Rule exception:** Erik explicitly approved replacing five existing Choice spawn eggs (rule 4). Everything else in `textures/items/spawn_eggs/` was already byte-identical to Faithful 64x Release 14 and was left as-is.
- **Source:** Faithful 64x Release 14 (`Add_Faithful64-14`), PNGs only. Replaced: `spawn_egg_allay`, `spawn_egg_bee`, `spawn_egg_chicken`, `spawn_egg_parrot`, `spawn_egg_rabbit`.
- **Check:** all 88 Choice `textures/items/spawn_eggs/*.png` match that Faithful tree. `spawn_egg_agent` stays out (Education).
- **Removed legacy system** (not used by current `spawn_egg_<mob>` keys in bedrock-samples v1.26.50.4): 57 `textures/items/egg_*.png` files (including `egg_null`; `egg_bee` is only the leftover atlas key, live bee egg is `spawn_egg_bee`; `egg_fish`, `egg_glow_squid`, and `egg_wanderingtrader` are not in that item atlas), plus `textures/items/spawn_egg.png` and `textures/items/spawn_egg_overlay.png`. Dropped the matching `textures_list.json` rows.
- **Restored from `main` (unchanged Faithful 64x r14 copies):** `egg_villager.png`, `egg_zombievillager.png`, `egg_evoker.png`, `egg_vex.png`. In-game these four still take their icon from the legacy `spawn_egg` array (indices 14, 42, 40, 41), even though `spawn_egg_villager` / `spawn_egg_zombie_villager` / `spawn_egg_evoker` / `spawn_egg_vex` keys also exist. Every other legacy-array mob has a dedicated `spawn_egg_<mob>` key (renames included: mooshroom, zombified piglin, magma cube, elder guardian, polar bear, skeleton horse, zombie horse, tropical fish). `egg_npc` / `egg_mask` / `egg_agent` were never in Choice (Education). `egg_null` is a placeholder, not a mob, and stays deleted.
- **Kept:** those four legacy icons, throwable `egg` / `blue_egg` / `brown_egg`, and carried `sniffer_egg` / `turtle_egg` item icons. No other packs touched.
- **Pack rev:** display `v26.09.30b Choice Textures`; manifest header+module `1.0.19`; UUIDs unchanged; `pack.description` unchanged.

## 2026-09-21 — Choice boat/raft **item** icons → Faithful 32x 26.x

- **Branch:** `cursor/choice-faithful-boat-item-icons-7dc4`
- **Rule:** replace inventory/item boat icons only (`textures/items/*boat*` / `*raft*`). Do **not** touch `textures/entity/boat/` (already handled in #47).
- **Intended source:** `https://github.com/Rhiostatic/EnL-Texture-References`
  `Packs Used to Build EnL from/32x/Faithful/Faithful 32x - 26.x/textures/items/`
- **Access note:** GitHub App token still cannot read the private reference repo (404). Fallback is the same Faithful 32x 26.x line as #47: `Faithful-Resource-Pack/Faithful-32x-Bedrock` `@bedrock-latest` (`7ceeb1ecf18e`, 2026-09-21 autopush). PNGs only; ignored `.texture_set.json` / `_mers`.
- **Matching filenames copied:** acacia/birch/cherry/jungle/mangrove/oak/pale_oak/spruce/dark_oak chest boats; bamboo raft + chest raft; cherry/mangrove/pale_oak boats; `boat.png`; `boat_oak` / `boat_spruce` / `boat_birch` / `boat_jungle` / `boat_acacia` / `boat_darkoak` / `boat_dark_oak`.
- **Verified Bedrock aliases** (vanilla `item_texture.json` `boat` atlas uses `boat_oak`, not `oak_boat`; Choice also keeps the Java-style names): `oak_boat` ← `boat_oak`, `acacia_boat` ← `boat_acacia`, `birch_boat` ← `boat_birch`, `spruce_boat` ← `boat_spruce`, `jungle_boat` ← `boat_jungle`, `dark_oak_boat` ← `boat_darkoak`.
- **Poplar:** Faithful-32x-Bedrock already has `poplar_boat.png` / `poplar_chest_boat.png` byte-identical to Choice; left in place (no visual change).
- **Pack rev:** display `v26.09.21 Choice Textures`; manifest header+module `1.0.16`; UUIDs unchanged; `pack.description` unchanged.

## 2026-09-20 — Dark-oak mash mask applied to other woods (#47)

- **Branch:** `cursor/choice-faithful-boat-hulls-5c6f`
- **Method:** coordinate mask from Erik’s `ad46e2a7` dark oak mash vs plain
  Faithful dark oak at `c53fd415`. Regular boats use `boat_darkoak` mask
  (7894 px). Chest boats use `chest_boat_darkoak` mask (7661 px). At those
  coordinates only, copy RGBA from Conquest_Lite_RP (main) onto the current
  Faithful hull. Dark oak files left as Erik’s mash.
- **Poplar:** Conquest has no poplar boats. Base = Faithful poplar from
  `c53fd415`; donor = `main` Choice `poplar_boat.png` / `chest_boat_poplar.png`.
- **Footer leftovers:** Conquest unused fill bars that sit on masked
  coordinates (e.g. spruce/cherry/poplar bottom strips) come through by
  design — the mask is a raw RGBA inequality, not a rope-only paint.

## 2026-09-19 — Choice boats: plain Faithful 32x 26.x entity hulls (#46 / #47)

- **Branch:** `cursor/choice-faithful-boat-hulls-5c6f`
- **Issue:** #46 Choice boat colors did not match Faithful wood (Conquest palette).
- **Course correction:** Erik will snip rope in Blockbench himself. Do **not**
  composite Choice/Conquest rope onto Faithful hulls. Entity sheets are
  unmodified Faithful hull PNGs only.
- **Intended source:** `https://github.com/Rhiostatic/EnL-Texture-References`
  `Packs Used to Build EnL from/32x/Faithful/Faithful 32x - 26.x/textures/entity/boat/`
- **Access note:** the Cloud Agent GitHub App installation only includes
  `EnL-Texture_Pack_Project-Bedrock`. Clone of `EnL-Texture-References` returned
  404. Used the same Faithful 32x 26.x / September 2026 pack from
  `Faithful-Resource-Pack/Faithful-32x-Bedrock` `@bedrock-latest`
  (`da7460bb4f99`, 2026-09-17). PNGs only; ignored `.texture_set.json` / `_mers`.
- **Rule:** replace Choice `textures/entity/boat/*.png` with Faithful hulls.
  Keep Choice `models/entity/boat.geo.json` / `chest_boat.geo.json` (128×64 UV,
  256×128 sheets). Do not modify Animation Essentials, els_bb, or Conquest_Lite_RP.
- **Item icons:** restored to `main` (pre-PR Conquest/Choice icons). Entity sheets
  only.
- **Also:** listed missing `poplar_boat` / `chest_boat_poplar` (entity + items) in
  `textures/textures_list.json`.
- **Deleted unused aliases** (not in vanilla/Faithful/Conquest entity paths;
  were byte-identical to the canonical sheets): `oak.png`, `acacia.png`,
  `birch.png`, `spruce.png`, `jungle.png`, `dark_oak.png`, `mangrove.png`,
  and leftover `boat.png`. Dropped matching `textures_list.json` rows.
- **Imperfect / skipped:**
  - Private reference repo not readable this run; confirm hashes against
    EnL-Texture-References when that repo is in the installation.
  - Faithful chest boats are 256×256 (vanilla chest unwrap). Choice chest-boat
    geo expects 256×128, so `chest_boat_*.png` currently ship the matching
    unmodified Faithful **hull** (same pixels as `boat_oak.png` etc.). No chest
    tiles and no rope — Erik adds both in Blockbench.

## 2026-09-16 — Straw bed (26.50 Wilderness Bound hole)

- **Branch:** `choice-fill-26.50-faithful32-wilderness`
- **Source:** official Faithful 32x Bedrock (`Faithful-Resource-Pack/Faithful-32x-Bedrock`, `bedrock-latest`, September 2026 hotfix lineage)
- **Rule:** holes only. Choice had no `straw_bed` color files yet. Do not overwrite existing Choice hay.
- **Why not the Discord preview:** that attachment is a side-by-side *in-game render* (Faithful look on the left, vanilla on the right), not a UV sheet. Cropping it would smear pixels onto the 26.50 `straw_bed_head` / `straw_bed_foot` geos (`texture_width`/`texture_height` 16).
- **Vanilla sheet sizes (bedrock-samples v1.26.50.4):** block `64x64`, item `16x16`, particle `16x16`.
- **Faithful 32x sheet sizes (2× vanilla):** block `128x128`, item `32x32`, particle `32x32`.
- **Files:**
  - `textures/blocks/straw_bed.png`
  - `textures/items/straw_bed.png`
  - `textures/particle/straw_bed_particle.png`
- **Skipped:** `*.texture_set.json` and `*_mers` (Vibrant Visuals).
- **Note:** GitHub connector cannot ship binary PNGs cleanly from this session. Drop the three files from `artifacts/choice-fill-straw-bed/` onto this branch on Minecraft-DEV, then commit.

## 2026-09-15 — Bedrock 26.50 / Wilderness Bound hole-fill

- **Branch:** `choice-fill-26.50-faithful32-wilderness`
- **Source:** Faithful 32x September 2026
- **Rule:** holes only
- **Count:** 85 color PNG files (uploading in follow-up commits)
