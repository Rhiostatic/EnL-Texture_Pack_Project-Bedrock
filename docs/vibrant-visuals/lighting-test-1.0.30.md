# Lighting test

Manifest **1.0.33** is the current test. Erik compared 1.0.32 with Vibrant Visuals off. Morning, noon, and sunset stay. Daytime sun peaks and sun colors stay.

## Manifest 1.0.33 — twilight and a dimmer night

Side-by-side with VV off, ticks 47000 (pre-dawn), 49000 (morning), 54000 (noon), 60000 (sunset), 61000 (dusk), and 66000 (midnight). Morning, noon, and sunset looked right. VV is still a little brighter than VV off, and midnight is still too bright. Dusk (`0.2917`) and pre-dawn (`0.7083`) cut the sun off too hard.

Display name stays `v26.12.08 Choice Textures`. Header and module `1.0.32` → `1.0.33`. UUIDs and `pbr` unchanged. Daytime peak keys stay `75.0` (`52.5` in roofed forest). Sun colors, ambient, sky intensity, emissive, midtones, temperature, and tone mapping are unchanged.

### Sun taper

| Key | 1.0.32 | 1.0.33 |
|---|---|---|
| `0.282000` | 1.0 | **1.2** |
| `0.291500` | 0.01 | removed |
| `0.292000` | 0.0 | removed |
| `0.295000` | — | **0.35** |
| `0.305000` | — | **0.0** |
| `0.695000` | — | **0.0** |
| `0.708000` | — | **0.35** |
| `0.709000` | 0.0 | removed |
| `0.719000` | 1.0 | **1.2** |

### Moon and night sky

Moon color stays `[225, 225, 232]`. Off keys stay `0.0`. Peak `0.9` → `0.65` at `0.285000` and `0.725000`.

Night zenith `0.352560` and `0.644880`: `[40, 40, 40]` → `[20, 22, 26]`. Night horizon `0.401799` and `0.616996`: `[108, 111, 118]` → `[72, 75, 82]`. Daytime zenith, daytime horizon, warm sunrise/sunset keys, and Rayleigh are unchanged.

Shadow offset `[0.03, 0.03, 0.03]` → `[0.015, 0.015, 0.015]`. `shadowsMax`, shadow contrast, gain, gamma, and saturation stay.

## Manifest 1.0.32 — dusk and night

Erik loaded this pass. Morning and noon from it are what 1.0.33 keeps.

Wool swatch board, Vibrant Visuals, Performance, low shadows. `/time set` 23000 (pre-dawn), 25000 (morning), 36000 (sunset), 37000 (dusk), 42000 (midnight). Morning and noon looked neutral. Midnight was a bit bright. Dusk, midnight, and pre-dawn washed blue/teal, and sunset cooled early because the moon reached `1.2` while the sun was still up.

Display name stays `v26.12.08 Choice Textures`. Header and module `1.0.31` → `1.0.32`. UUIDs and `pbr` unchanged. Sun illuminance, sun color, ambient, sky intensity, emissive, and `color_grading/color_grading.json` are unchanged. Roofed forest sun peak stays `52.5`.

### Moon

Same curve and color on `global.json` and the six biome lighting files. Peak `1.2` → `0.9` (about a quarter less light, aimed at a small perceived dimming that still leaves a moonlight sheen). The ramp starts after sunset (`0.25`) instead of at `0.225`.

| Key | 1.0.31 | 1.0.32 |
|---|---|---|
| `0.000000` | 0.0 | 0.0 |
| `0.200000` | 0.0 | removed |
| `0.225000` | 1.2 | removed |
| `0.255000` | — | 0.0 |
| `0.285000` | — | 0.9 |
| `0.725000` | — | 0.9 |
| `0.735000` | 1.2 | removed |
| `0.750000` | 0.0 | 0.0 |
| `1.000000` | 0.0 | 0.0 |
| Color at `0.0` and `1.0` | `[190, 200, 225]` | `[225, 225, 232]` |

### Night sky

Daytime zenith, daytime horizon, and warm sunrise/sunset horizon keys are unchanged. Night Rayleigh at `0.330402` and `0.640704` goes from `5.0` to `2.0`. Day Rayleigh stays `10.0`. Sunset and sunrise Rayleigh (`0.250000`, `0.717412`) stay `5.0`.

| Horizon key | 1.0.31 | 1.0.32 |
|---|---|---|
| `0.361464` | 180, 180, 215 | **175, 175, 184** |
| `0.401799`, `0.616996` | 101, 118, 138 | **108, 111, 118** |
| `0.654508` | 160, 160, 207 | **162, 162, 172** |
| `0.706861` | 219, 201, 226 | **216, 208, 214** |

## Manifest 1.0.31 — after the PS5 pass

Erik later loaded this pack. Morning and noon from this pass are what 1.0.32 keeps.

Erik on PS5, Vibrant Visuals, Performance preset, low shadows, pack 1.0.30:

- Noon is much better: natural green grass, red nylium, good browns, water, and wool.
- Morning is too cool. Grass looks mint/teal, nylium looks dusty mauve, and the light reads flat, like an overcast day.
- Deepslate on his house looks blue-gray at every time of day. Every Choice deepslate PNG is neutral gray (R=G=B), so the blue is lighting and sky, not the texture.
- A pink smear at a fixed screen position was already there before 1.0.30. It is not part of this test.

Display name stays `v26.12.08 Choice Textures`. Header and module `1.0.30` → `1.0.31`. UUIDs and `pbr` unchanged. No textures.

### Color grade

`type` is `color_temperature`. On that scale, a higher Kelvin value is warmer and a lower value is cooler. `white_balance` is the inverted scale. Dropping `6500` to `6000` would make the morning cooler, so the temperature stays `6500`.

| Field | 1.0.30 | 1.0.31 |
|---|---|---|
| Midtone saturation | `0.88` | `0.92` |
| Midtone contrast | `1.0` | `1.05` |
| Midtone gain, gamma, offset | `1.0`, `2.2`, `0.0` | unchanged |
| Shadow saturation | `0.88` | unchanged |
| Shadow contrast | `1.0` | unchanged |
| Shadow offset, `shadowsMax` | `0.03`, `0.5` | unchanged |
| Temperature | `6500`, `color_temperature` | unchanged |
| Tone map | `hable` | unchanged |

### Low sun

Noon stays `[255, 223, 204]`. Pink keys stay vanilla. The low-sun keys from 1.0.30 move to one golden color, `[255, 214, 165]`. Same colors on all seven lighting files. Roofed forest sun peaks stay `52.5`.

| Key | 1.0.30 | 1.0.31 |
|---|---|---|
| `0.140811` | 255, 220, 186 | **255, 214, 165** |
| `0.216944` | 255, 214, 176 | **255, 214, 165** |
| `0.242908` | 255, 208, 170 | **255, 214, 165** |
| `0.269504` | 255, 208, 170 | **255, 214, 165** |
| `0.314561` | 255, 154, 154 | unchanged pink |
| `0.506998` | 255, 196, 158 | **255, 214, 165** |
| `0.717949` | 255, 133, 133 | unchanged pink |
| `0.801062` | 255, 220, 186 | **255, 214, 165** |
| `1.000000` | 255, 223, 204 | unchanged noon |

### Sky

New file: `atmospherics/atmospherics.json`. Copied from bedrock-samples **v1.26.60.5** `resource_pack/atmospherics/atmospherics.json`. `format_version` `"1.21.40"`, object `minecraft:atmosphere_settings`, identifier `choice:default_atmospherics` (vanilla was `minecraft:default_atmospherics`).

Schema: [Atmospheric effects](https://learn.microsoft.com/en-us/minecraft/creator/documents/vibrantvisuals/atmosphericscustomization?view=minecraft-bedrock-stable). Fields are horizon blend stops, Rayleigh strength, sun and moon Mie, sun glare shape, sky zenith color, and sky horizon color. There is still no cloud-brightness field.

Only blue-dominant sky colors change. A color changes when blue is strictly the highest channel. Each channel then moves halfway toward that color's own average, so the sky stays blue and warm sunrise colors stay put. Night zenith `[40, 40, 40]` stays. Rayleigh at noon stays `10`. Moon Mie stays `0`.

| Key | Vanilla | 1.0.31 |
|---|---|---|
| Zenith `0.000000`, `0.199685`, `0.800315` | 103, 130, 170 | **119, 132, 152** |
| Zenith `0.352560`, `0.644880` | 40, 40, 40 | unchanged |
| Horizon `0.000000`, `0.167053`, `0.830049` | 183, 189, 198 | **187, 190, 194** |
| Horizon `0.361464` | 168, 168, 238 | **180, 180, 215** |
| Horizon `0.401799`, `0.616996` | 83, 117, 157 | **101, 118, 138** |
| Horizon `0.654508` | 144, 144, 238 | **160, 160, 207** |
| Horizon `0.706861` | 223, 187, 237 | **219, 201, 226** |
| Horizon `0.217114` | 243, 184, 149 | unchanged warm |
| Horizon `0.239274` | 255, 187, 163 | unchanged warm |
| Horizon `0.276382` | 136, 108, 108 | unchanged |
| Horizon `0.748744` | 255, 211, 179 | unchanged warm |
| Horizon `0.786432` | 226, 213, 191 | unchanged |

The 78 overworld client biomes now point `atmosphere_identifier` at `choice:default_atmospherics`. That replaces vanilla desert, warmish, mesa, swamp, mangrove, and roofed-forest skies as well as the default. Those vanilla files are not identical to the default (sky color, and in some cases horizon color and moon Mie). This test uses one sky, the same way 1.0.30 used one color grade.

The five Nether biomes keep `minecraft:crimson_forest_atmospherics`, `warped_forest`, `soulsand_valley`, `basalt_deltas`, and `hell`. Those skies are not the overworld blue that tints deepslate. Pointing them at this file would put an overworld sky in the Nether.

Rayleigh is still `10` at noon. The Learn page says sun and moon colors also feed the scatter. Some blue on shaded gray can remain from that term. This pass only edits the documented sky color keys.

## Manifest 1.0.30

PS5 pass on Choice `1.0.29` with Vibrant Visuals, Performance preset, low shadows:

- Noon: neon lime grass, block tops clipped flat, crimson nylium solid red, stone bricks tinted blue-gray. Browns fine. Sky fine.
- Sunrise: sky and horizon blow out toward white. Ground and ocean stay near black and muddy brown with the sun up. Sunrise light is deep orange.
- Night near peak moon: heavy teal/cyan. Clouds glow bright blue, brighter than the ground. Tree canopies crush to black. Overall darkness is acceptable.

This is a test of sun, moon, and one color grade. It is not phase 5 (per-biome grades) and it does not add atmosphere, fog, water, or cubemaps. Display name stays `v26.12.08 Choice Textures`. Header and module `1.0.29` → `1.0.30`. UUIDs and `pbr` unchanged.

Schema checked against the stable Learn pages on 2026-12-09, and against `bedrock-samples` tag **v1.26.60.5** (the same tag phase 2 copied):

- [Color grading and tone mapping](https://learn.microsoft.com/en-us/minecraft/creator/documents/vibrantvisuals/colorgradingtonemappingcustomization?view=minecraft-bedrock-stable)
- [Biome customization](https://learn.microsoft.com/en-us/minecraft/creator/documents/vibrantvisuals/biomecustomization?view=minecraft-bedrock-stable)
- [Light sources](https://learn.microsoft.com/en-us/minecraft/creator/documents/vibrantvisuals/lightingcustomization?view=minecraft-bedrock-stable)
- [Atmospheric effects](https://learn.microsoft.com/en-us/minecraft/creator/documents/vibrantvisuals/atmosphericscustomization?view=minecraft-bedrock-stable)

This section was written before the PS5 pass. Erik then loaded 1.0.30; the 1.0.31 notes above are the follow-up. `tools/choice_vv/validate_vv.py` only checks JSON.

## Color grading

New file: `color_grading/color_grading.json`.

`format_version` is `"1.21.90"`, object `minecraft:color_grading_settings`, identifier `choice:default_color_grading`. Vanilla's `color_grading/color_grading.json` at v1.26.60.5 uses that same format version and object. The stable page also shows a `"1.21.40"` sample that has no temperature block. Temperature was added in 1.21.90, and this file sets temperature, so 1.21.90 is the matching version. No newer `format_version` is printed on the stable page.

Since Bedrock 1.21.90, a file named `color_grading.json` does **not** replace a biome that already names a color grading identifier. The 78 overworld client biomes from phase 2 all named a `minecraft:` grade. Each of those values is now `choice:default_color_grading`. Atmosphere, fog, and water identifiers were not touched.

Five Nether client biomes were not in the pack. Vanilla points all five at `minecraft:default_color_grading` (crimson forest, warped forest, soul sand valley, basalt deltas, nether wastes / `hell`). They are copied from v1.26.60.5 with only `color_grading_identifier` changed. `lighting_identifier` stays `minecraft:nether_lighting`, so the Nether sun and moon stay vanilla white. Crimson nylium gets this grade. The copy is the whole vanilla file, so a later vanilla biome component stays hidden until these five are recopied. Same caveat phase 2 already has for the overworld copies.

Ice spikes, mushroom fields, pale garden, and the End are still not copied. They keep vanilla grading.

Tone mapping operators do not blend. Every biome this pack ships uses this one operator. Crossing into a biome that still uses vanilla grading is the case the Learn page says will not blend.

### Before (vanilla `minecraft:default_color_grading`)

| Field | Vanilla |
|---|---|
| Midtone contrast | `[1.15, 1.15, 1.15]` |
| Midtone gain | `[1.0, 1.0, 1.0]` |
| Midtone gamma | `[2.2, 2.2, 2.2]` |
| Midtone offset | `[0.0, 0.0, 0.0]` |
| Midtone saturation | `[1.05, 1.05, 1.05]` |
| Shadows | not set |
| Temperature | enabled, `6500`, `color_temperature` |
| Tone map | `generic` |

The other vanilla grade files (warmish, desert, cold, and the rest) use the same midtone numbers and omit `tone_mapping`. They differ by temperature. Desert is `4400`. Warmish is `4800`. Roofed forest matches the default `6500`. Pointing those biomes at this one file drops the warmer temperatures. That is a test tradeoff of a single grade, not a separate artistic pass.

`generic` is the operator the Learn page says keeps more hue in bright pixels. That matches neon grass and solid crimson at noon. `hable` is a filmic curve with a highlight shoulder. The page says creators cannot edit the curve. `aces` is the other filmic option. This test uses `hable`.

### After

| Field | Choice | Why |
|---|---|---|
| Midtone contrast | `[1.0, 1.0, 1.0]` | `1.0` is no contrast change. Vanilla `1.15` brightens highlights and darkens shadows. |
| Midtone gain | `[1.0, 1.0, 1.0]` | Unchanged. Neutral. |
| Midtone gamma | `[2.2, 2.2, 2.2]` | Documented standard gamma. Lower than `2.2` darkens the image, so this stays. |
| Midtone offset | `[0.0, 0.0, 0.0]` | Unchanged. Neutral. |
| Midtone saturation | `[0.88, 0.88, 0.88]` | Inside the requested `0.85–0.9`. Vanilla was `1.05`. |
| Shadows enabled | `true` | Required or the shadow block does nothing. |
| `shadowsMax` | `0.5` | Pixels under half the scene's average luminance. Range on the schema is `0.1–1.0`. |
| Shadow offset | `[0.03, 0.03, 0.03]` | Small additive lift. Stronger on dark pixels than bright ones. |
| Shadow contrast, gain, gamma, saturation | same as midtones | So the shadow band does not re-saturate. |
| Highlights | not set | Rolloff is the tone mapper, not a second grade. |
| Temperature | enabled, `6500`, `color_temperature` | Same as vanilla default. Daylight, not a new tint. |
| Tone map | `hable` | Filmic shoulder, instead of `generic`. |

## Sun illuminance

Peak keys `0.000000`, `0.050000`, `0.950000`, `1.000000`. Near-horizon keys are unchanged (`0.282000` = `1`, `0.291500` = `0.01`, `0.292000` = `0`, `0.709000` = `0`, `0.719000` = `1`).

| File | Before | After |
|---|---|---|
| `global`, `warmish`, `mesa`, `desert`, `swampland`, `mangrove_swamp` | `100` | `75` |
| `roofed_forest` | `70` | `52.5` |

`75` is the middle of the requested `70–80`. Dark forest stays proportional: `70 * 75/100 = 52.5`. These files use a 0–100 curve, not the textbook lux figure. `75` is 75 on that curve.

## Sun color

Noon (`1.000000`) stays the phase 2 value `[255, 223, 204]`. Pink keys stay vanilla. Orange and gold keys move to peach. The gold keys are included because `0.801062` and `0.140811` are the colors sampled while sun illuminance is high around sunrise and late day. Leaving them at `[255, 173, 81]` would keep a deep orange sun after the pure-orange keys were softened.

| Key | Before | After | Left as |
|---|---|---|---|
| `0.140811` | 255, 173, 81 | **255, 220, 186** | morning gold → light peach |
| `0.216944` | 255, 155, 82 | **255, 214, 176** | gold → light peach |
| `0.242908` | 255, 127, 0 | **255, 208, 170** | sunset orange → peach |
| `0.269504` | 255, 127, 0 | **255, 208, 170** | sunset orange → peach |
| `0.314561` | 255, 154, 154 | 255, 154, 154 | pink, unchanged |
| `0.506998` | 255, 105, 0 | **255, 196, 158** | deep orange → peach. Sun illuminance is ~0 here, so this key mainly tints the blend into sunrise. |
| `0.717949` | 255, 133, 133 | 255, 133, 133 | pink, unchanged. The sun turns on just after `0.709`. |
| `0.801062` | 255, 173, 81 | **255, 220, 186** | sunrise gold → light peach |
| `1.000000` | 255, 223, 204 | 255, 223, 204 | noon, unchanged |

Same table on all seven lighting files.

## Moon

Peak keys `0.225000` and `0.735000`. Off keys stay `0` (`0.000000`, `0.200000`, `0.750000`, `1.000000`).

| | Before | After |
|---|---|---|
| Peak illuminance, every file including roofed forest | `0.4` | `1.2` |
| `global`, `swampland`, `roofed_forest` color | 163, 182, 255 | **190, 200, 225** |
| `warmish`, `mesa`, `mangrove_swamp` color | 88, 129, 255 | **190, 200, 225** |
| `desert` color | 62, 108, 255 | **190, 200, 225** |

`1.2` is the middle of the requested `1.0–1.5`. The color is the requested blue-gray. Roofed forest's dimming stays on the sun, not the moon.

## What was not changed

`lighting/global.json` ambient is already `#FFFFFF` at `0.02`. There is no blue ambient tint to remove. `sky.intensity` stays `1.0`. Lowering it darkens shadows, and canopies are already crushed. End flash, emissive desaturation, and orbital offset stay vanilla.

No `atmospherics/` file. The documented fields are horizon blend stops, Rayleigh strength, sun and moon Mie strength, sun glare shape, and sky zenith and horizon colors. There is no cloud-brightness control. Vanilla `moon_mie_strength` is already `0`. Noon sky zenith in the vanilla default atmosphere is `[103, 130, 170]`, which is the likely source of blue-gray stone at noon, but the sky itself was fine, so those colors were left alone. Clouds are cubemaps, a separate folder, and this test does not add one.

## Unsure

- Shadow offset `0.03` and `shadowsMax` `0.5` are inside the documented ranges. Vanilla does not ship a shadows block, and offset is multiplied by average scene luminance before it is added. How large `0.03` looks in game was not measured.
- The prose schema limits `highlightsMin` to `1.0–4.0`. The deferred-rendering reference says `1–20`. This file does not set highlights, so that disagreement is unused.
- Biome-specific vanilla grades omit `tone_mapping`. Whether an omitted operator means `generic` or some other engine default is not stated. This file sets `hable` explicitly.
- A pack file that reused the identifier `minecraft:default_color_grading` might override vanilla's definition without editing biomes. The bedrock.dev color-grading page says the same identifier, highest pack wins. The Learn biome page says a global filename loses to any biome that names its own identifier, and that you assign your own namespace on the client biome. This test follows the Learn page. It is not proven on PS5 which reading the client actually uses.
- `hable` versus `aces` is a choice of two legal filmic operators. Neither has editable parameters.
