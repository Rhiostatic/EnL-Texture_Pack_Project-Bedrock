#!/usr/bin/env python3
"""Copy vanilla overworld lighting into Choice and apply the 1.0.30 test.

Reads Mojang bedrock-samples lighting JSON and client biomes, then writes:

- lighting/*.json with a choice: identifier, the warmed noon sun, the peach
  sunrise and sunset colors, the lower peak sun illuminance, and the paler
  brighter moon from docs/vibrant-visuals/lighting-test-1.0.30.md
- biomes/*.client_biome.json copied in full, with lighting_identifier
  retargeted at those choice: ids, color_grading_identifier set to
  choice:default_color_grading, and overworld atmosphere_identifier set to
  choice:default_atmospherics

Biomes on ice, mushroom, pale garden, or end lighting are not copied.
Nether biomes that use minecraft:default_color_grading are copied with only
the color grading identifier changed. Their lighting stays
minecraft:nether_lighting and their atmosphere stays the vanilla Nether sky.

The script checks that each written biome differs from vanilla only in those
identifiers. It refuses to write if that check fails.

    python3 tools/choice_vv/apply_overworld_lighting.py \\
        --lighting-dir /path/to/bedrock-samples/resource_pack/lighting \\
        --biomes-dir /path/to/bedrock-samples/resource_pack/biomes

The script checks that each written biome differs from vanilla only in the
lighting identifier. It refuses to write if that check fails.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from constants import (
    ATMOSPHERE_ID,
    CHOICE_MOON_COLOR,
    CHOICE_NOON_SUN,
    CHOICE_SUN_COLORS,
    COLOR_GRADING_ID,
    LIGHTING_FILES,
    VANILLA_MOON_COLOR,
    VANILLA_NOON_SUN,
    VANILLA_SUN_COLORS,
    VANILLA_TAG,
)

REPO = Path(__file__).resolve().parents[2]
PACK = REPO / "development_resource_packs" / "Choice Textures_rp"


def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one {old!r}, found {count}")
    return text.replace(old, new, 1)


def array_forms(rgb: list) -> tuple[str, str]:
    tight = "[" + ", ".join(str(n) for n in rgb) + "]"
    spaced = "[ " + ", ".join(str(n) for n in rgb) + " ]"
    return tight, spaced


def replace_color_array(text: str, old: list, new: list, label: str, expected: int) -> str:
    old_tight, old_spaced = array_forms(old)
    new_tight, new_spaced = array_forms(new)
    found = text.count(old_tight) + text.count(old_spaced)
    if found != expected:
        raise SystemExit(f"{label}: expected {expected} of {old}, found {found}")
    return text.replace(old_spaced, new_spaced).replace(old_tight, new_tight)


def apply_lighting_test(text: str, filename: str) -> str:
    """Apply the 1.0.30 sun, sunrise, and moon edits on top of a vanilla file."""
    if filename == "roofed_forest_lighting.json":
        if text.count("70.0") != 4:
            raise SystemExit(f"{filename}: expected four 70.0 sun peaks")
        text = text.replace("70.0", "52.5")
    else:
        if text.count("100.0") != 4:
            raise SystemExit(f"{filename}: expected four 100.0 sun peaks")
        text = text.replace("100.0", "75.0")
    # 1.0.32 moon curve: off through sunset (0.25), peak 0.9, off again by 0.75.
    moon_keys = (
        ('"0.200000": 0.0', '"0.255000": 0.0', 1),
        ('"0.225000": 0.4', '"0.285000": 0.65', 1),
        ('"0.735000": 0.4', '"0.725000": 0.65', 1),
    )
    for old, new, expected in moon_keys:
        found = text.count(old)
        if found != expected:
            raise SystemExit(f"{filename}: expected {expected} of {old}, found {found}")
        text = text.replace(old, new)
    # 1.0.33 twilight: a short fade instead of the hard sun cutoff.
    twilight = (
        ('"0.282000": 1.0', '"0.282000": 1.2', 1),
        ('"0.291500": 0.01', '"0.295000": 0.35', 1),
        ('"0.292000": 0.0', '"0.305000": 0.0', 1),
        ('"0.719000": 1.0', '"0.719000": 1.2', 1),
    )
    for old, new, expected in twilight:
        found = text.count(old)
        if found != expected:
            raise SystemExit(f"{filename}: expected {expected} of {old}, found {found}")
        text = text.replace(old, new)
    def predawn(match: re.Match) -> str:
        indent = match.group(1)
        return f'{indent}"0.695000": 0.0,\n{indent}"0.708000": 0.35,'
    text, predawn_count = re.subn(r'^([ \t]*)"0.709000": 0.0,', predawn, text, count=1, flags=re.M)
    if predawn_count != 1:
        raise SystemExit(f"{filename}: expected one 0.709000 sun key, found {predawn_count}")
    for key, vanilla in VANILLA_SUN_COLORS.items():
        choice = CHOICE_SUN_COLORS[key]
        if vanilla == choice or vanilla == VANILLA_NOON_SUN:
            continue
        # Each replaced color occurs once or twice. Count is checked inside.
        expected = sum(1 for item in VANILLA_SUN_COLORS.values() if item == vanilla)
        # Only replace the first time we see this vanilla color.
        if text.count(array_forms(vanilla)[0]) + text.count(array_forms(vanilla)[1]) == 0:
            continue
        text = replace_color_array(text, vanilla, choice, f"{filename} sun {key}", expected)
    text = replace_color_array(text, VANILLA_MOON_COLOR[filename], CHOICE_MOON_COLOR, f"{filename} moon", 2)
    return text


def warm_noon_color(text: str, label: str) -> str:
    old_spaced = "[ " + ", ".join(str(n) for n in VANILLA_NOON_SUN) + " ]"
    new_spaced = "[ " + ", ".join(str(n) for n in CHOICE_NOON_SUN) + " ]"
    old_tight = "[" + ", ".join(str(n) for n in VANILLA_NOON_SUN) + "]"
    new_tight = "[" + ", ".join(str(n) for n in CHOICE_NOON_SUN) + "]"
    spaced = text.count(old_spaced)
    tight = text.count(old_tight)
    if spaced + tight != 1:
        raise SystemExit(f"{label}: expected one noon color, found spaced={spaced} tight={tight}")
    if spaced:
        return text.replace(old_spaced, new_spaced, 1)
    return text.replace(old_tight, new_tight, 1)


def sun_color_at_noon(data: dict) -> list:
    lights = data["minecraft:lighting_settings"]["directional_lights"]
    sun = lights.get("sun")
    if sun is None:
        sun = lights["orbital"]["sun"]
    color = sun["color"]
    if isinstance(color, dict):
        return color["1.000000"]
    return color


def apply_lighting(lighting_dir: Path, dest_dir: Path) -> list[str]:
    dest_dir.mkdir(parents=True, exist_ok=True)
    written = []
    id_map = {}
    for filename, (old_id, new_id) in LIGHTING_FILES.items():
        id_map[old_id] = new_id
        source = lighting_dir / filename
        if not source.exists():
            raise SystemExit(f"missing vanilla lighting file: {source}")
        text = source.read_text(encoding="utf-8")
        text = replace_once(text, f'"identifier": "{old_id}"', f'"identifier": "{new_id}"', filename)
        text = warm_noon_color(text, filename)
        text = apply_lighting_test(text, filename)
        data = json.loads(text)
        if data["minecraft:lighting_settings"]["description"]["identifier"] != new_id:
            raise SystemExit(f"{filename}: identifier was not updated")
        noon = sun_color_at_noon(data)
        if noon != CHOICE_NOON_SUN:
            raise SystemExit(f"{filename}: noon sun is {noon}, expected {CHOICE_NOON_SUN}")
        (dest_dir / filename).write_text(text, encoding="utf-8")
        written.append(filename)
    return written


def component_id(data: dict, component: str, field: str) -> str | None:
    components = data["minecraft:client_biome"]["components"]
    block = components.get(component)
    if not block:
        return None
    return block.get(field)


def lighting_id(data: dict) -> str | None:
    return component_id(data, "minecraft:lighting_identifier", "lighting_identifier")


def color_grading_id(data: dict) -> str | None:
    return component_id(data, "minecraft:color_grading_identifier", "color_grading_identifier")


def atmosphere_id(data: dict) -> str | None:
    return component_id(data, "minecraft:atmosphere_identifier", "atmosphere_identifier")


GRADING_VALUE = re.compile(r'("color_grading_identifier": ")minecraft:[A-Za-z0-9_]+(")')
ATMOSPHERE_VALUE = re.compile(r'("atmosphere_identifier": ")minecraft:[A-Za-z0-9_]+(")')


def retarget_color_grading(text: str, label: str) -> str:
    found = GRADING_VALUE.findall(text)
    if len(found) != 1:
        raise SystemExit(f"{label}: expected one color grading value, found {len(found)}")
    return GRADING_VALUE.sub(rf'\1{COLOR_GRADING_ID}\2', text, count=1)


def retarget_atmosphere(text: str, label: str) -> str:
    found = ATMOSPHERE_VALUE.findall(text)
    if len(found) != 1:
        raise SystemExit(f"{label}: expected one atmosphere value, found {len(found)}")
    return ATMOSPHERE_VALUE.sub(rf'\1{ATMOSPHERE_ID}\2', text, count=1)


def apply_biomes(biomes_dir: Path, dest_dir: Path) -> list[str]:
    dest_dir.mkdir(parents=True, exist_ok=True)
    id_map = {old: new for old, new in LIGHTING_FILES.values()}
    written = []
    for source in sorted(biomes_dir.glob("*.client_biome.json")):
        original = source.read_text(encoding="utf-8")
        data = json.loads(original)
        current = lighting_id(data)
        grading = color_grading_id(data)
        atmosphere = atmosphere_id(data)
        text = original
        new_lighting = None
        if current in id_map:
            new_lighting = id_map[current]
            needle = f'"lighting_identifier": "{current}"'
            text = replace_once(text, needle, f'"lighting_identifier": "{new_lighting}"', source.name)
        elif grading != "minecraft:default_color_grading":
            continue
        grading_changed = bool(grading and grading.startswith("minecraft:"))
        if grading_changed:
            text = retarget_color_grading(text, source.name)
        # Overworld copies get the desaturated default sky. Nether keeps its own.
        atmosphere_changed = bool(
            new_lighting is not None and atmosphere and atmosphere.startswith("minecraft:")
        )
        if atmosphere_changed:
            text = retarget_atmosphere(text, source.name)
        updated = json.loads(text)
        check = json.loads(text)
        components = check["minecraft:client_biome"]["components"]
        if new_lighting is not None:
            components["minecraft:lighting_identifier"]["lighting_identifier"] = current
        if grading_changed:
            components["minecraft:color_grading_identifier"]["color_grading_identifier"] = grading
        if atmosphere_changed:
            components["minecraft:atmosphere_identifier"]["atmosphere_identifier"] = atmosphere
        if check != data:
            raise SystemExit(
                f"{source.name}: biome JSON changed besides lighting, color grading, and atmosphere"
            )
        if new_lighting is not None and lighting_id(updated) != new_lighting:
            raise SystemExit(f"{source.name}: lighting identifier was not updated")
        if grading_changed and color_grading_id(updated) != COLOR_GRADING_ID:
            raise SystemExit(f"{source.name}: color grading identifier was not updated")
        if atmosphere_changed and atmosphere_id(updated) != ATMOSPHERE_ID:
            raise SystemExit(f"{source.name}: atmosphere identifier was not updated")
        (dest_dir / source.name).write_text(text, encoding="utf-8")
        written.append(source.name)
    if not written:
        raise SystemExit("no biomes were retargeted")
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lighting-dir", type=Path, required=True)
    parser.add_argument("--biomes-dir", type=Path, required=True)
    parser.add_argument("--pack", type=Path, default=PACK)
    args = parser.parse_args()

    lighting_written = apply_lighting(args.lighting_dir, args.pack / "lighting")
    biomes_written = apply_biomes(args.biomes_dir, args.pack / "biomes")
    manifest = {
        "vanilla_tag": VANILLA_TAG,
        "noon_sun_vanilla": VANILLA_NOON_SUN,
        "noon_sun_choice": CHOICE_NOON_SUN,
        "lighting_files": lighting_written,
        "biome_files": biomes_written,
    }
    out = Path(__file__).resolve().parent / "phase2_lighting_report.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"lighting files: {len(lighting_written)}")
    print(f"biomes retargeted: {len(biomes_written)}")
    print(f"report: {out}")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    raise SystemExit(main())
