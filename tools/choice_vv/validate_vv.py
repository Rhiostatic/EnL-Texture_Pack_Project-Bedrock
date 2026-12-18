#!/usr/bin/env python3
"""Validate Choice Vibrant Visuals JSON against the documented schemas.

Checks the manifest, pbr/global.json, lighting files, generated block texture
sets, and the client biomes this phase ships. Does not claim an in-game pass.

    python3 tools/choice_vv/validate_vv.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from constants import (
    CHOICE_MOON_COLOR,
    CHOICE_MOON_ILLUMINANCE,
    CHOICE_NOON_SUN,
    CHOICE_ROOFED_SUN_PEAK,
    ATMOSPHERE_FILE,
    ATMOSPHERE_FORMAT,
    ATMOSPHERE_ID,
    CHOICE_SKY_HORIZON,
    CHOICE_SKY_ZENITH,
    CHOICE_SUN_COLORS,
    CHOICE_SUN_PEAK,
    COLOR_EXTENSIONS,
    COLOR_GRADING_FILE,
    COLOR_GRADING_FORMAT,
    COLOR_GRADING_ID,
    COLOR_TEMPERATURE,
    COLOR_TEMPERATURE_TYPE,
    LIGHTING_FILES,
    MIDTONE_CONTRAST,
    MIDTONE_GAIN,
    MIDTONE_GAMMA,
    MIDTONE_OFFSET,
    MIDTONE_SATURATION,
    NETHER_GRADING_BIOMES,
    NETHER_LIGHTING_ID,
    SHADOW_CONTRAST,
    SHADOW_OFFSET,
    SHADOW_SATURATION,
    SHADOWS_MAX,
    SUN_LOW_ILLUMINANCE,
    SUN_PEAK_KEYS,
    TONE_MAP_OPERATOR,
    UNIFORM_MERS,
    VANILLA_NOON_SUN,
)

REPO = Path(__file__).resolve().parents[2]
PACK = REPO / "development_resource_packs" / "Choice Textures_rp"
REPORT1 = Path(__file__).resolve().parent / "phase1_block_texture_set_report.json"
REPORT2 = Path(__file__).resolve().parent / "phase2_lighting_report.json"

ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"missing {path}")
    except json.JSONDecodeError as exc:
        fail(f"{path}: {exc}")
    return None


def in_range(value, low, high) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and low <= float(value) <= high


def same_number(value, expected) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and abs(float(value) - float(expected)) <= 1e-6


def expect_vec3(value, number, label: str) -> None:
    if (
        not isinstance(value, list)
        or len(value) != 3
        or any(not same_number(channel, number) for channel in value)
    ):
        fail(f"{label} is {value}, expected {[number, number, number]}")


def expect_number_map(value, expected: dict, label: str) -> None:
    if not isinstance(value, dict):
        fail(f"{label} is not keyframed")
        return
    if set(value) != set(expected):
        fail(f"{label} keys {sorted(value)} != {sorted(expected)}")
        return
    for key, want in expected.items():
        if not same_number(value.get(key), want):
            fail(f"{label} {key} is {value.get(key)}, expected {want}")


def check_color(value, channels: int, label: str) -> None:
    if isinstance(value, str):
        hex_body = value[1:] if value.startswith("#") else value
        if len(hex_body) not in (6, 8) or any(c not in "0123456789abcdefABCDEF" for c in hex_body):
            fail(f"{label}: bad hex color {value}")
        return
    if not isinstance(value, list) or len(value) != channels:
        fail(f"{label}: expected {channels} color numbers, got {value}")
        return
    for channel in value:
        if not in_range(channel, 0, 255):
            fail(f"{label}: color channel out of 0-255: {value}")
            return


def check_keyframes(value, label: str, kind: str) -> None:
    if not isinstance(value, dict):
        if kind == "float" and not in_range(value, 0, 110000):
            fail(f"{label}: illuminance out of range: {value}")
        if kind == "color3":
            check_color(value, 3, label)
        return
    for key, item in value.items():
        try:
            t = float(key)
        except ValueError:
            fail(f"{label}: keyframe key is not a number: {key}")
            continue
        if not 0.0 <= t <= 1.0:
            fail(f"{label}: keyframe {key} outside 0-1")
        if kind == "float" and not in_range(item, 0, 110000):
            fail(f"{label}: keyframe {key} illuminance out of range: {item}")
        if kind == "color3":
            check_color(item, 3, f"{label} @ {key}")


def directional_sun_moon(lights: dict) -> tuple[dict, dict]:
    if "orbital" in lights:
        orbital = lights["orbital"]
        return orbital["sun"], orbital["moon"]
    return lights["sun"], lights["moon"]


def check_manifest() -> None:
    data = load_json(PACK / "manifest.json")
    if not data:
        return
    header = data.get("header", {})
    if header.get("min_engine_version") != [1, 21, 120]:
        fail(f"min_engine_version is {header.get('min_engine_version')}, expected [1, 21, 120]")
    if header.get("version") != [1, 0, 33]:
        fail(f"header version is {header.get('version')}")
    modules = data.get("modules") or []
    if not modules or modules[0].get("version") != [1, 0, 33]:
        fail("module version is not [1, 0, 33]")
    if header.get("uuid") != "c7eb999a-07ec-4fc9-b41a-4bc952734511":
        fail("header uuid changed")
    if modules and modules[0].get("uuid") != "64319acf-204b-4f5c-89ef-38f8d23f2598":
        fail("module uuid changed")
    if data.get("capabilities") != ["pbr"]:
        fail(f"capabilities are {data.get('capabilities')}")
    if data.get("metadata", {}).get("product_type") != "addon":
        fail("product_type is not addon")
    if data.get("format_version") != 2:
        fail("manifest format_version changed")


def check_lang() -> None:
    lang_dir = PACK / "texts"
    found = False
    for path in lang_dir.glob("*.lang"):
        text = path.read_text(encoding="utf-8")
        if "pack.name=" in text:
            found = True
            for line in text.splitlines():
                if line.startswith("pack.name=") and line != "pack.name=v26.12.08 Choice Textures":
                    fail(f"{path.name} pack.name is {line}")
                if line.startswith("pack.description=") and not line.split("=", 1)[1].strip():
                    fail(f"{path.name} pack.description is empty")
    if not found:
        fail("no lang file defines pack.name")


def check_pbr() -> None:
    data = load_json(PACK / "pbr" / "global.json")
    if not data:
        return
    if data.get("format_version") != "1.21.40":
        fail("pbr/global.json format_version is not 1.21.40")
    settings = data.get("minecraft:pbr_fallback_settings")
    if not isinstance(settings, dict):
        fail("pbr/global.json missing minecraft:pbr_fallback_settings")
        return
    for group in ("blocks", "actors", "particles", "items"):
        value = (settings.get(group) or {}).get("global_metalness_emissive_roughness_subsurface")
        if value != UNIFORM_MERS:
            fail(f"pbr/global.json {group} MERS is {value}")


def check_lighting() -> None:
    if CHOICE_SUN_COLORS.get("1.000000") != CHOICE_NOON_SUN:
        fail("CHOICE_SUN_COLORS noon drifted from CHOICE_NOON_SUN")
    lighting_dir = PACK / "lighting"
    expected = set(LIGHTING_FILES)
    present = {path.name for path in lighting_dir.glob("*.json")} if lighting_dir.exists() else set()
    if present != expected:
        fail(f"lighting files {sorted(present)} != {sorted(expected)}")
    for filename, (_old, new_id) in LIGHTING_FILES.items():
        data = load_json(lighting_dir / filename)
        if not data:
            continue
        version = data.get("format_version")
        if filename == "global.json":
            if version != "1.21.80":
                fail("global.json format_version is not 1.21.80")
        elif version != "1.21.70":
            fail(f"{filename} format_version is not 1.21.70")
        settings = data.get("minecraft:lighting_settings") or {}
        ident = (settings.get("description") or {}).get("identifier")
        if ident != new_id or ":" not in (ident or ""):
            fail(f"{filename} identifier is {ident}")
        lights = settings.get("directional_lights") or {}
        try:
            sun, moon = directional_sun_moon(lights)
        except KeyError as exc:
            fail(f"{filename}: missing sun/moon ({exc})")
            continue
        colors = sun.get("color")
        if not isinstance(colors, dict):
            fail(f"{filename}: sun color is not keyframed")
            continue
        if set(colors) != set(CHOICE_SUN_COLORS):
            fail(f"{filename}: sun color keys {sorted(colors)}")
        for key, expected_color in CHOICE_SUN_COLORS.items():
            if colors.get(key) != expected_color:
                fail(f"{filename}: sun {key} is {colors.get(key)}, expected {expected_color}")
        if VANILLA_NOON_SUN in colors.values():
            fail(f"{filename}: vanilla noon sun still present")
        peak = CHOICE_ROOFED_SUN_PEAK if filename == "roofed_forest_lighting.json" else CHOICE_SUN_PEAK
        expect_number_map(
            sun.get("illuminance"),
            {**SUN_LOW_ILLUMINANCE, **{key: peak for key in SUN_PEAK_KEYS}},
            f"{filename} sun illuminance",
        )
        expect_number_map(
            moon.get("illuminance"),
            CHOICE_MOON_ILLUMINANCE,
            f"{filename} moon illuminance",
        )
        moon_colors = moon.get("color")
        if not isinstance(moon_colors, dict) or set(moon_colors) != {"0.000000", "1.000000"}:
            fail(f"{filename}: moon color keys {moon_colors}")
        else:
            for key in ("0.000000", "1.000000"):
                if moon_colors.get(key) != CHOICE_MOON_COLOR:
                    fail(f"{filename}: moon color {key} is {moon_colors.get(key)}")
        check_keyframes(sun.get("illuminance"), f"{filename} sun illuminance", "float")
        check_keyframes(sun.get("color"), f"{filename} sun color", "color3")
        check_keyframes(moon.get("illuminance"), f"{filename} moon illuminance", "float")
        check_keyframes(moon.get("color"), f"{filename} moon color", "color3")
        if filename == "global.json":
            orbital = lights.get("orbital") or {}
            offset = orbital.get("orbital_offset_degrees")
            if offset != 0.0:
                fail(f"orbital_offset_degrees is {offset}")
            flash = lights.get("flash") or {}
            if flash.get("illuminance") != 10.0:
                fail("end flash illuminance changed")
            if flash.get("color") != [228, 93, 255]:
                fail("end flash color changed")
            emissive = settings.get("emissive") or {}
            if emissive.get("desaturation") != 0.0:
                fail("emissive desaturation changed")
            ambient = settings.get("ambient") or {}
            if ambient.get("color") != "#FFFFFF" or ambient.get("illuminance") != 0.02:
                fail(f"ambient changed: {ambient}")
            sky = settings.get("sky") or {}
            if sky.get("intensity") != 1.0:
                fail(f"sky intensity changed: {sky}")
            if not in_range(sky.get("intensity"), 0.1, 1.0):
                fail("sky intensity out of documented 0.1-1.0")
            if not in_range(ambient.get("illuminance"), 0.0, 5.0):
                fail("ambient illuminance out of documented 0-5")
            if not in_range(emissive.get("desaturation"), 0.0, 1.0):
                fail("emissive desaturation out of documented 0-1")


def check_texture_sets() -> None:
    report = load_json(REPORT1)
    textures = PACK / "textures"
    sets = list(textures.rglob("*.texture_set.json")) if textures.exists() else []
    uniform_count = 0
    for path in sets:
        if path.name.replace(".texture_set.json", "") and Path(path.name).stem:
            pass
        data = load_json(path)
        if not data:
            continue
        if data.get("format_version") != "1.21.30":
            fail(f"{path.name}: format_version is not 1.21.30")
            continue
        body = data.get("minecraft:texture_set")
        if not isinstance(body, dict) or "color" not in body:
            fail(f"{path.name}: color layer missing")
            continue
        if "normal" in body and "heightmap" in body:
            fail(f"{path.name}: normal and heightmap both set")
        if "metalness_emissive_roughness" in body and "metalness_emissive_roughness_subsurface" in body:
            fail(f"{path.name}: MER and MERS both set")
        color = body["color"]
        if not isinstance(color, str) or not color or "/" in color or "\\" in color:
            fail(f"{path.name}: color must be a same-folder texture name")
            continue
        parent = path.parent
        matches = [parent / f"{color}{ext}" for ext in COLOR_EXTENSIONS if (parent / f"{color}{ext}").exists()]
        if not matches:
            fail(f"{path.name}: color {color} has no image beside it")
        mers = body.get("metalness_emissive_roughness_subsurface")
        if mers == UNIFORM_MERS:
            uniform_count += 1
        elif isinstance(mers, str) and mers and "/" not in mers and "\\" not in mers:
            mers_images = [parent / f"{mers}{ext}" for ext in COLOR_EXTENSIONS if (parent / f"{mers}{ext}").exists()]
            if not mers_images:
                fail(f"{path.name}: MERS image {mers} is missing")
        else:
            fail(f"{path.name}: MERS is {mers}")
    if report:
        expected = report.get("generated", report.get("written", 0) + report.get("unchanged", 0))
        if uniform_count != expected:
            fail(f"uniform texture set count {uniform_count} != report {expected}")


def check_biomes() -> None:
    report = load_json(REPORT2)
    biome_dir = PACK / "biomes"
    present = sorted(path.name for path in biome_dir.glob("*.client_biome.json")) if biome_dir.exists() else []
    if not report:
        return
    expected = set(report.get("biome_files") or [])
    expected.update(NETHER_GRADING_BIOMES)
    if set(present) != expected:
        missing = sorted(expected - set(present))
        extra = sorted(set(present) - expected)
        fail(f"biome file list drifted (missing {missing}, extra {extra})")
    allowed_lighting = {new for _old, new in LIGHTING_FILES.values()}
    for name in present:
        data = load_json(biome_dir / name)
        if not data:
            continue
        version = data.get("format_version")
        # Versions copied from bedrock-samples v1.26.60.5. 1.26.0 is sulfur_caves only.
        if version not in {"1.21.120", "1.26.0"}:
            fail(f"{name}: unexpected format_version {version}")
        biome = data.get("minecraft:client_biome") or {}
        ident = (biome.get("description") or {}).get("identifier")
        if not ident or ":" not in ident:
            fail(f"{name}: biome identifier missing a namespace")
        lighting = ((biome.get("components") or {}).get("minecraft:lighting_identifier") or {}).get(
            "lighting_identifier"
        )
        if name in NETHER_GRADING_BIOMES:
            if lighting != NETHER_LIGHTING_ID:
                fail(f"{name}: lighting_identifier {lighting}")
        elif lighting not in allowed_lighting:
            fail(f"{name}: lighting_identifier {lighting}")
        # Water and fog stay on vanilla. Color grading and, for overworld
        # biomes, atmosphere point at the test files. Nether keeps its own sky.
        components = biome.get("components") or {}
        grading = (components.get("minecraft:color_grading_identifier") or {}).get("color_grading_identifier")
        if grading != COLOR_GRADING_ID:
            fail(f"{name}: color_grading_identifier {grading}")
        atmosphere = (components.get("minecraft:atmosphere_identifier") or {}).get("atmosphere_identifier")
        if name in NETHER_GRADING_BIOMES:
            if not str(atmosphere).startswith("minecraft:"):
                fail(f"{name}: nether atmosphere is {atmosphere}")
        elif atmosphere != ATMOSPHERE_ID:
            fail(f"{name}: atmosphere_identifier {atmosphere}")
        for key, field in (
            ("minecraft:water_identifier", "water_identifier"),
            ("minecraft:fog_appearance", "fog_identifier"),
        ):
            block = components.get(key)
            if isinstance(block, dict) and field in block and not str(block[field]).startswith("minecraft:"):
                fail(f"{name}: {field} no longer points at vanilla ({block[field]})")


def check_color_grading() -> None:
    directory = PACK / "color_grading"
    if not directory.is_dir():
        fail("color_grading/ is missing")
        return
    names = sorted(path.name for path in directory.iterdir() if path.is_file())
    if names != [COLOR_GRADING_FILE]:
        fail(f"color_grading files {names}")
        return
    data = load_json(directory / COLOR_GRADING_FILE)
    if not data:
        return
    if data.get("format_version") != COLOR_GRADING_FORMAT:
        fail(f"color grading format_version is {data.get('format_version')}")
    settings = data.get("minecraft:color_grading_settings")
    if not isinstance(settings, dict):
        fail("color grading missing minecraft:color_grading_settings")
        return
    ident = (settings.get("description") or {}).get("identifier")
    if ident != COLOR_GRADING_ID:
        fail(f"color grading identifier is {ident}")
    grading = settings.get("color_grading") or {}
    midtones = grading.get("midtones") or {}
    expect_vec3(midtones.get("contrast"), MIDTONE_CONTRAST, "midtone contrast")
    expect_vec3(midtones.get("gain"), MIDTONE_GAIN, "midtone gain")
    expect_vec3(midtones.get("gamma"), MIDTONE_GAMMA, "midtone gamma")
    expect_vec3(midtones.get("offset"), MIDTONE_OFFSET, "midtone offset")
    expect_vec3(midtones.get("saturation"), MIDTONE_SATURATION, "midtone saturation")
    shadows = grading.get("shadows") or {}
    if shadows.get("enabled") is not True:
        fail("shadow grading is not enabled")
    if not same_number(shadows.get("shadowsMax"), SHADOWS_MAX):
        fail(f"shadowsMax is {shadows.get('shadowsMax')}")
    if not in_range(shadows.get("shadowsMax"), 0.1, 1.0):
        fail("shadowsMax out of documented 0.1-1.0")
    expect_vec3(shadows.get("contrast"), SHADOW_CONTRAST, "shadow contrast")
    expect_vec3(shadows.get("gain"), MIDTONE_GAIN, "shadow gain")
    expect_vec3(shadows.get("gamma"), MIDTONE_GAMMA, "shadow gamma")
    expect_vec3(shadows.get("offset"), SHADOW_OFFSET, "shadow offset")
    expect_vec3(shadows.get("saturation"), SHADOW_SATURATION, "shadow saturation")
    for channel in shadows.get("offset") or []:
        if not in_range(channel, -1.0, 1.0):
            fail("shadow offset out of documented -1 to 1")
    if "highlights" in grading:
        fail("highlights grading is set; this test uses the tone mapper for highlight rolloff")
    temperature = grading.get("temperature") or {}
    if temperature.get("enabled") is not True:
        fail("temperature grading is not enabled")
    if not same_number(temperature.get("temperature"), COLOR_TEMPERATURE):
        fail(f"temperature is {temperature.get('temperature')}")
    if not in_range(temperature.get("temperature"), 1000.0, 15000.0):
        fail("temperature out of documented 1000-15000")
    if temperature.get("type") != COLOR_TEMPERATURE_TYPE:
        fail(f"temperature type is {temperature.get('type')}")
    operator = (settings.get("tone_mapping") or {}).get("operator")
    if operator != TONE_MAP_OPERATOR:
        fail(f"tone mapping operator is {operator}")
    if operator not in {"reinhard", "reinhard_luma", "reinhard_luminance", "hable", "aces", "generic"}:
        fail(f"tone mapping operator {operator} is not in the documented enum")
    for channel in midtones.get("saturation") or []:
        if not in_range(channel, 0.0, 10.0):
            fail("saturation out of documented 0-10")


def check_atmospherics() -> None:
    directory = PACK / "atmospherics"
    if not directory.is_dir():
        fail("atmospherics/ is missing")
        return
    names = sorted(path.name for path in directory.iterdir() if path.is_file())
    if names != [ATMOSPHERE_FILE]:
        fail(f"atmospherics files {names}")
        return
    data = load_json(directory / ATMOSPHERE_FILE)
    if not data:
        return
    if data.get("format_version") != ATMOSPHERE_FORMAT:
        fail(f"atmosphere format_version is {data.get('format_version')}")
    settings = data.get("minecraft:atmosphere_settings")
    if not isinstance(settings, dict):
        fail("atmosphere missing minecraft:atmosphere_settings")
        return
    ident = (settings.get("description") or {}).get("identifier")
    if ident != ATMOSPHERE_ID:
        fail(f"atmosphere identifier is {ident}")
    zenith = settings.get("sky_zenith_color")
    horizon = settings.get("sky_horizon_color")
    if zenith != CHOICE_SKY_ZENITH:
        fail(f"sky zenith is {zenith}")
    if horizon != CHOICE_SKY_HORIZON:
        fail(f"sky horizon is {horizon}")
    rayleigh = settings.get("rayleigh_strength") or {}
    for key, want in (
        ("0.000000", 10.0),
        ("0.138743", 10.0),
        ("0.250000", 5.0),
        ("0.330402", 2.0),
        ("0.640704", 2.0),
        ("0.717412", 5.0),
        ("0.929310", 10.0),
        ("1.000000", 10.0),
    ):
        if not same_number(rayleigh.get(key), want):
            fail(f"rayleigh {key} is {rayleigh.get(key)}, expected {want}")
    moon_mie = settings.get("moon_mie_strength") or {}
    if not same_number(moon_mie.get("0.0"), 0.0) or not same_number(moon_mie.get("1.0"), 0.0):
        fail(f"moon mie changed: {moon_mie}")


def check_absent_dirs() -> None:
    for name in ("fogs", "water", "local_lighting", "cubemaps"):
        path = PACK / name
        if path.exists():
            fail(f"this test must not ship {name}/")
    flipbook = PACK / "textures" / "flipbook_textures.json"
    if not flipbook.exists():
        fail("flipbook_textures.json is missing")


def main() -> int:
    check_manifest()
    check_lang()
    check_pbr()
    check_lighting()
    check_color_grading()
    check_atmospherics()
    check_texture_sets()
    check_biomes()
    check_absent_dirs()
    if ERRORS:
        print(f"{len(ERRORS)} problem(s):")
        for message in ERRORS:
            print(f"  {message}")
        return 1
    print("VV JSON checks passed")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    raise SystemExit(main())
