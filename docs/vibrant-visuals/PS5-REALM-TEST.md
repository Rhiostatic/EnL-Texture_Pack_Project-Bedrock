# PS5 / Realm test

`tools/choice_vv/validate_vv.py` only checks JSON. Erik loaded 1.0.30 on PS5. 1.0.31 has not been loaded yet.

## Lighting test — manifest 1.0.31

Pack: manifest `1.0.31`, `pack.name` `v26.12.08 Choice Textures`. Use `Choice-Textures-v26.12.08-1.0.31-lighting-test.mcpack` (not committed). Same setup as the 1.0.30 pass: Realm base pack, Vibrant Visuals, Performance preset, low shadows.

1. **Morning.** Grass should read green, not mint or teal. Nylium should stay red, not dusty mauve. The light should feel like sun, not a flat overcast. Low sun is `[255, 214, 165]`. Noon stays `[255, 223, 204]`.
2. **Deepslate, sun and shade.** Stand by the deepslate on the house in direct sun, then in shade, at noon and in the morning. It should read neutral gray. Choice's deepslate PNGs are already R=G=B, so a remaining blue cast is still the sky. Zenith blue moved from `[103, 130, 170]` to `[119, 132, 152]`. Rayleigh at noon is still `10`, so a little blue scatter can remain.
3. **Noon.** Grass, nylium, browns, water, and wool should stay as good as 1.0.30. Midtone saturation is `0.92` and contrast is `1.05` (were `0.88` and `1.0`).
4. **Ignore the pink smear.** It is a fixed screen-position artifact from before 1.0.30.
5. **Nether sky.** Crimson forest and the other Nether biomes still use vanilla Nether atmospheres. Only the overworld biomes in this pack use the desaturated sky.

The 1.0.30 checklist below still describes that pass. Morning and the blue-gray stone note there are what 1.0.31 is trying to correct.

## Lighting test — manifest 1.0.30

Pack: manifest `1.0.30`, `pack.name` `v26.12.08 Choice Textures`. Use the test archive `Choice-Textures-v26.12.08-1.0.30-lighting-test.mcpack` (zip of the pack folder, not committed). Apply Choice on the Realm as the base pack. Graphics mode Vibrant Visuals, Performance preset, low shadows, same as the 1.0.29 pass. Stand in a plains or forest, then look at the ocean at sunrise, then night near peak moon, then a crimson forest.

What should move, compared with 1.0.29:

- Noon grass and crimson nylium less neon. Block tops less clipped. Stone may still read slightly blue-gray. Ambient is still white; that tint is the sky, and this test does not recolor the sky.
- Sunrise light peach rather than deep orange. Horizon should roll off instead of blowing out to white. Ground and ocean should lift a little and still be darker than noon.
- Night less teal. Moon color is `[190, 200, 225]`, peak illuminance `1.2` (was `0.4`). Clouds are not separately dimmed. Canopies should crush less. Overall night can be a bit brighter than 1.0.29.
- Dark forest sun peak is `52.5`, not `75`. Ice spikes, mushroom fields, pale garden, and the End still use vanilla grading. Crossing into them can pop, because tone map operators do not blend.

The phase 1 and 2 checks below still apply, except step 4's sunrise and night expectations. Those are superseded by this section. Full before/after numbers: [lighting-test-1.0.30.md](lighting-test-1.0.30.md).

## Phases 1 and 2

Pack at that time: manifest `1.0.28`, `pack.name` `v26.12.08 Choice Textures`. Build the mcpack from the branch when you test. Apply Choice on the Realm as the base pack. Other packs can stay above it for the last check.

## First

1. **VV can be selected.** Save and exit, then Settings → Video → Graphics Mode. With Choice active and no other pack that lacks `pbr`, Vibrant Visuals should be available, not greyed out. Help: incompatible worlds or texture packs disable the mode. If it is greyed out, disable packs above Choice one at a time. Split-screen greys it out on purpose (below).
2. **Choice block colors under VV.** Stand somewhere with stone, grass, and a wood plank, then the new Deep Freeze blocks (brittle ice, icicle, packed ice bricks, snow bricks, calcite, jukebox). The art should be Choice, not vanilla. Frostbite, the ice ball, and the flurry disc should be Choice too. If vanilla art shows, the same-pack color rule is still winning.
3. **Fancy looks unchanged.** Switch Graphics Mode to Fancy (exit the world first if the toggle is locked). Grass tint, water color, and fog should match Choice-on-Fancy from before this pack. Classic, if you use it, should too. The color layer is the only one Classic uses; the copied biome files keep vanilla fog and water identifiers.

## Then

4. **Day, sunrise, night.** This bullet is the phase 2 expectation. The 1.0.30 lighting test replaces it: sunrise is peach, the moon is `[190, 200, 225]` at illuminance `1.2`, and dark-forest sun peak is `52.5`. See the section above. Phase 2 itself only warmed noon (`255, 223, 204` vs vanilla `255, 227, 215`) and left sunrise orange and the moon blue. Ice spikes, mushroom fields, pale garden, and the End still use vanilla lighting. Plains or a forest is the right place to judge the noon color.
5. **Caves, torches, gravel, flipbooks.** Deep caves with no torches should stay as dark as vanilla VV (ambient is still white at `0.02`). Torch, soul torch, copper torch (64×64), redstone torch, and suspicious gravel 0–3 should show Choice art under VV. `suspicious_gravel_0_v3` is a Choice-only variation with no vanilla texture set; it should also show the Choice PNG. Glowstone, the lit redstone lamp, seagrass, and the redstone torch should still animate in Fancy and under VV. If VV freezes those frames, that is the untested flipbook-plus-texture-set case. Glowstone and the lit lamp may look less glowy than vanilla VV, because these sets use fully rough, non-emissive MERS. Emissive maps are phase 6.
6. **One mob and one held item.** Vanilla ships entity and item texture sets. Choice did not replace them. A cow, or an apple in hand, may still be vanilla under VV. Expected until phase 11. Fancy should still show Choice art for those.
7. **Fire.** `textures/flame_atlas.png` has no Choice texture set. Flames may still be vanilla under VV. Expected for now.
8. **Performance.** On PS5, walk a forest and a cave with VV on. Favor Performance exists in the video settings if it struggles. This phase adds JSON, not new screen-space effects.

## Expected, not a bug

- A second local player (split-screen) drops the game to Fancy or Simple. [minecraft.net](https://www.minecraft.net/en-us/vibrant-visuals-update) and [Minecraft Help](https://help.minecraft.net/hc/en-us/articles/37413608357773).
- A Realm friend who leaves VV off still plays. Their device does not have to match yours.

## If a pack sits above Choice

Faithful or another pack with its own texture sets replaces Choice's sets for those textures. Judge Choice alone before judging the stack.
