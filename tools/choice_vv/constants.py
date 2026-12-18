"""Shared constants for Choice Vibrant Visuals.

Vanilla baseline: Mojang bedrock-samples tag v1.26.60.5 (latest stable on 2026-11-13).
The 1.0.30 lighting test changes sun illuminance, sunrise and sunset sun color,
and the moon. 1.0.31 warms the low sun, nudges the grade, and desaturates
blue sky colors. See docs/vibrant-visuals/lighting-test-1.0.30.md.
"""

VANILLA_TAG = "v1.26.60.5"

# Noon sun color on the shared overworld palette.
# Vanilla key "1.000000" is [255, 227, 215]. Choice pulls a little green and
# blue out of that one key. Other sun-color keys are listed below.
VANILLA_NOON_SUN = [255, 227, 215]
CHOICE_NOON_SUN = [255, 223, 204]

# Sun color keys shared by every shipped overworld lighting file.
# Pink keys and noon stay at the phase 2 values. 1.0.30 moved orange and
# gold to peach. 1.0.31 moves those low-sun keys to one golden color.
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
    "0.140811": [255, 214, 165],
    "0.216944": [255, 214, 165],
    "0.242908": [255, 214, 165],
    "0.269504": [255, 214, 165],
    "0.314561": [255, 154, 154],
    "0.506998": [255, 214, 165],
    "0.717949": [255, 133, 133],
    "0.801062": [255, 214, 165],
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
# Twilight taper. 1.0.33 replaces the hard dusk cutoff and the hard pre-dawn
# onset with a short warm fade. Daytime peaks are unchanged.
SUN_LOW_ILLUMINANCE = {
    "0.282000": 1.2,
    "0.295000": 0.35,
    "0.305000": 0.0,
    "0.695000": 0.0,
    "0.708000": 0.35,
    "0.719000": 1.2,
}

# Moon. Vanilla peaks were 0.4 at 0.225 and 0.735. 1.0.30 used 1.2 on those
# keys. 1.0.32 uses 0.9 and holds the moon off through sunset (0.25).
VANILLA_MOON_PEAK = 0.4
CHOICE_MOON_PEAK = 0.65
CHOICE_MOON_ILLUMINANCE = {
    "0.000000": 0.0,
    "0.255000": 0.0,
    "0.285000": 0.65,
    "0.725000": 0.65,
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
CHOICE_MOON_COLOR = [225, 225, 232]

# One color grade for the lighting test. Filename color_grading.json is the
# reserved default. Biomes in this pack point at the choice: identifier.
COLOR_GRADING_FILE = "color_grading.json"
COLOR_GRADING_ID = "choice:default_color_grading"
COLOR_GRADING_FORMAT = "1.21.90"
TONE_MAP_OPERATOR = "hable"
MIDTONE_SATURATION = 0.92
MIDTONE_CONTRAST = 1.05
MIDTONE_GAIN = 1.0
MIDTONE_GAMMA = 2.2
MIDTONE_OFFSET = 0.0
# Shadow band stays at the 1.0.30 values. 1.0.31 only moves midtones.
SHADOW_SATURATION = 0.88
SHADOW_CONTRAST = 1.0
SHADOW_OFFSET = 0.015
SHADOWS_MAX = 0.5
# type color_temperature: higher Kelvin is warmer, lower Kelvin is cooler.
# 6500 stays. Dropping to 6000 would cool the image further.
COLOR_TEMPERATURE = 6500.0
COLOR_TEMPERATURE_TYPE = "color_temperature"

# Default atmosphere, copied from bedrock-samples v1.26.60.5 except the
# identifier and blue-dominant sky colors. Those colors move halfway toward
# their own channel average. Warm horizon keys are unchanged.
ATMOSPHERE_FILE = "atmospherics.json"
ATMOSPHERE_ID = "choice:default_atmospherics"
ATMOSPHERE_FORMAT = "1.21.40"
VANILLA_SKY_ZENITH = {
    "0.000000": [103, 130, 170],
    "0.199685": [103, 130, 170],
    "0.352560": [40, 40, 40],
    "0.644880": [40, 40, 40],
    "0.800315": [103, 130, 170],
}
CHOICE_SKY_ZENITH = {
    "0.000000": [119, 132, 152],
    "0.199685": [119, 132, 152],
    "0.352560": [20, 22, 26],
    "0.644880": [20, 22, 26],
    "0.800315": [119, 132, 152],
}
VANILLA_SKY_HORIZON = {
    "0.000000": [183, 189, 198],
    "0.167053": [183, 189, 198],
    "0.217114": [243, 184, 149],
    "0.239274": [255, 187, 163],
    "0.276382": [136, 108, 108],
    "0.361464": [168, 168, 238],
    "0.401799": [83, 117, 157],
    "0.616996": [83, 117, 157],
    "0.654508": [144, 144, 238],
    "0.706861": [223, 187, 237],
    "0.748744": [255, 211, 179],
    "0.786432": [226, 213, 191],
    "0.830049": [183, 189, 198],
}
CHOICE_SKY_HORIZON = {
    "0.000000": [187, 190, 194],
    "0.167053": [187, 190, 194],
    "0.217114": [243, 184, 149],
    "0.239274": [255, 187, 163],
    "0.276382": [136, 108, 108],
    "0.361464": [175, 175, 184],
    "0.401799": [72, 75, 82],
    "0.616996": [72, 75, 82],
    "0.654508": [162, 162, 172],
    "0.706861": [216, 208, 214],
    "0.748744": [255, 211, 179],
    "0.786432": [226, 213, 191],
    "0.830049": [187, 190, 194],
}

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
