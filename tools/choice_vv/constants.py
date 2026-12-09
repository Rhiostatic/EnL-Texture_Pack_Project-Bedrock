"""Shared constants for Choice Vibrant Visuals.

Vanilla baseline: Mojang bedrock-samples tag v1.26.60.5 (latest stable on 2026-11-13).
The 1.0.30 lighting test changes sun illuminance, sunrise and sunset sun color,
and the moon on top of that baseline. See docs/vibrant-visuals/lighting-test-1.0.30.md.
"""

VANILLA_TAG = "v1.26.60.5"

# Noon sun color on the shared overworld palette.
# Vanilla key "1.000000" is [255, 227, 215]. Choice pulls a little green and
# blue out of that one key. Other sun-color keys are listed below.
VANILLA_NOON_SUN = [255, 227, 215]
CHOICE_NOON_SUN = [255, 223, 204]

# Sun color keys shared by every shipped overworld lighting file.
# Pink keys and noon stay at the phase 2 values. Orange and gold keys move
# to peach for the 1.0.30 lighting test.
VANILLA_SUN_COLORS = {
    "0.140811": [255, 173, 81],
    "0.216944": [255, 155, 82],
    "0.242908": [255, 127, 0],
    "0.269504": [255, 127, 0],
    "0.314561": [255, 154, 154],
    "0.506998": [255, 105, 0],
    "0.717949": [255, 133, 133],
    "0.801062": [255, 173, 81],
    "1.000000": [255, 227, 215],
}
CHOICE_SUN_COLORS = {
    "0.140811": [255, 220, 186],
    "0.216944": [255, 214, 176],
    "0.242908": [255, 208, 170],
    "0.269504": [255, 208, 170],
    "0.314561": [255, 154, 154],
    "0.506998": [255, 196, 158],
    "0.717949": [255, 133, 133],
    "0.801062": [255, 220, 186],
    "1.000000": [255, 223, 204],
}

# Peak sun illuminance keys. Vanilla is 100, roofed forest is 70.
# The test uses 75, and 52.5 on roofed forest (70 * 75/100).
SUN_PEAK_KEYS = ("0.000000", "0.050000", "0.950000", "1.000000")
VANILLA_SUN_PEAK = 100.0
CHOICE_SUN_PEAK = 75.0
VANILLA_ROOFED_SUN_PEAK = 70.0
CHOICE_ROOFED_SUN_PEAK = 52.5
# Near-horizon sun illuminance. Unchanged from vanilla.
SUN_LOW_ILLUMINANCE = {
    "0.282000": 1.0,
    "0.291500": 0.01,
    "0.292000": 0.0,
    "0.709000": 0.0,
    "0.719000": 1.0,
}

# Moon. Peak keys were 0.4 on every shipped file. Color differed by file.
MOON_PEAK_KEYS = ("0.225000", "0.735000")
VANILLA_MOON_PEAK = 0.4
CHOICE_MOON_PEAK = 1.2
MOON_OFF_ILLUMINANCE = {
    "0.000000": 0.0,
    "0.200000": 0.0,
    "0.750000": 0.0,
    "1.000000": 0.0,
}
VANILLA_MOON_COLOR = {
    "global.json": [163, 182, 255],
    "swampland_lighting.json": [163, 182, 255],
    "roofed_forest_lighting.json": [163, 182, 255],
    "warmish_lighting.json": [88, 129, 255],
    "mesa_lighting.json": [88, 129, 255],
    "mangrove_swamp_lighting.json": [88, 129, 255],
    "desert_lighting.json": [62, 108, 255],
}
CHOICE_MOON_COLOR = [190, 200, 225]

# One color grade for the lighting test. Filename color_grading.json is the
# reserved default. Biomes in this pack point at the choice: identifier.
COLOR_GRADING_FILE = "color_grading.json"
COLOR_GRADING_ID = "choice:default_color_grading"
COLOR_GRADING_FORMAT = "1.21.90"
TONE_MAP_OPERATOR = "hable"
MIDTONE_SATURATION = 0.88
MIDTONE_CONTRAST = 1.0
MIDTONE_GAIN = 1.0
MIDTONE_GAMMA = 2.2
MIDTONE_OFFSET = 0.0
SHADOW_OFFSET = 0.03
SHADOWS_MAX = 0.5
COLOR_TEMPERATURE = 6500.0
COLOR_TEMPERATURE_TYPE = "color_temperature"

# Nether client biomes that vanilla points at minecraft:default_color_grading.
# Phase 2 did not copy them (their lighting is minecraft:nether_lighting).
# The lighting test copies them so crimson nylium gets this color grade.
# Lighting identifier on these files stays vanilla.
NETHER_GRADING_BIOMES = (
    "basalt_deltas.client_biome.json",
    "crimson_forest.client_biome.json",
    "hell.client_biome.json",
    "soulsand_valley.client_biome.json",
    "warped_forest.client_biome.json",
)
NETHER_LIGHTING_ID = "minecraft:nether_lighting"

# Uniform MERS written into generated block texture sets and pbr/global.json.
# Microsoft's documented fallback example: metal 0, emissive 0, roughness 255,
# subsurface 0. Roughness 255 is fully rough (matte). Channels are 0-255.
UNIFORM_MERS = [0, 0, 255, 0]

# Vanilla lighting files whose noon sun uses VANILLA_NOON_SUN, and the Choice
# identifier that replaces the minecraft: one. Filenames stay vanilla so a
# diff against bedrock-samples is readable. lighting/global.json is the
# reserved default filename; its identifier is still choice:default_lighting.
LIGHTING_FILES = {
    "global.json": ("minecraft:default_lighting", "choice:default_lighting"),
    "warmish_lighting.json": ("minecraft:warmish_lighting", "choice:warmish_lighting"),
    "mesa_lighting.json": ("minecraft:mesa_lighting", "choice:mesa_lighting"),
    "desert_lighting.json": ("minecraft:desert_lighting", "choice:desert_lighting"),
    "roofed_forest_lighting.json": (
        "minecraft:roofed_forest_lighting",
        "choice:roofed_forest_lighting",
    ),
    "swampland_lighting.json": ("minecraft:swampland_lighting", "choice:swampland_lighting"),
    "mangrove_swamp_lighting.json": (
        "minecraft:mangrove_swamp_lighting",
        "choice:mangrove_swamp_lighting",
    ),
}

COLOR_EXTENSIONS = (".png", ".tga", ".jpg", ".jpeg")
