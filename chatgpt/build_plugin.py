#!/usr/bin/env python3
"""Build the ZIP to upload to the ChatGPT plugin directory.

The repo root is the skill, but OpenAI expects a plugin package laid out like this:

    plugin.json                      <- chatgpt/plugin.json
    skills/brosplain/SKILL.md        <- SKILL.md
    skills/brosplain/scripts/*.py    <- scripts/*.py
    assets/icon.png                  <- .github/assets/icon.png

This script copies those files into dist/brosplain-chatgpt-<version>.zip and checks
the listing limits OpenAI's submission page states, so a bad manifest fails here
instead of in the dashboard.

Usage: python3 chatgpt/build_plugin.py
"""
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "chatgpt" / "plugin.json"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
TOP_LEVEL = {"$schema", "name", "version", "description", "author", "homepage",
             "repository", "license", "keywords", "extensions"}


def png_size(path: Path) -> tuple[int, int]:
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG")
    return struct.unpack(">II", head[16:24])


def check(m: dict) -> list[str]:
    errors = []

    def limit(label, value, n):
        if value is not None and len(value) > n:
            errors.append(f"{label} is {len(value)} characters, the limit is {n}")

    if m.get("$schema") != SCHEMA:
        errors.append(f"$schema must be {SCHEMA}")
    if extra := set(m) - TOP_LEVEL:
        errors.append(f"unknown top-level fields: {sorted(extra)}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", m.get("name", "")) or len(m["name"]) > 64:
        errors.append("name must be lowercase letters, numbers and single hyphens, at most 64 characters")
    if not re.fullmatch(r"\d+\.\d+\.\d+", m.get("version", "")):
        errors.append("version must be a semantic version like 1.0.0")
    limit("description", m.get("description"), 4000)
    if len(m.get("keywords", [])) > 25:
        errors.append("at most 25 keywords")

    ui = m.get("extensions", {}).get("com.openai", {}).get("interface", {})
    for field in ("displayName", "shortDescription", "longDescription", "developerName", "category", "logo"):
        if not ui.get(field):
            errors.append(f"interface.{field} is required")
    limit("interface.displayName", ui.get("displayName"), 30)
    limit("interface.shortDescription", ui.get("shortDescription"), 30)
    limit("interface.longDescription", ui.get("longDescription"), 4000)
    limit("interface.developerName", ui.get("developerName"), 80)
    prompts = ui.get("defaultPrompt", [])
    if len(prompts) > 3 or len(set(prompts)) != len(prompts):
        errors.append("interface.defaultPrompt takes up to 3 different prompts")
    for p in prompts:
        limit(f"defaultPrompt {p!r}", p, 128)
    for field in ("brandColor", "brandColorDark"):
        if field in ui and not re.fullmatch(r"#[0-9A-Fa-f]{6}", ui[field]):
            errors.append(f"interface.{field} must look like #RRGGBB")
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if field in ui and not ui[field].startswith("https://"):
            errors.append(f"interface.{field} must be an https URL")
    return errors


def main() -> int:
    manifest = json.loads(MANIFEST.read_text())
    errors = check(manifest)

    icon = ROOT / ".github" / "assets" / "icon.png"
    w, h = png_size(icon)
    if w != h or w < 48 or w > 4096 or icon.stat().st_size > 5 * 1024 * 1024:
        errors.append(f"icon must be a square PNG, 48 to 4096 px, at most 5 MiB (got {w}x{h})")

    ui = manifest["extensions"]["com.openai"]["interface"]
    for field in ("logo", "logoDark", "composerIcon", "composerIconDark"):
        if field in ui and ui[field] != "./assets/icon.png":
            errors.append(f"interface.{field} must be ./assets/icon.png, the only asset this script packs")

    if errors:
        print("plugin.json has problems:", *errors, sep="\n  - ", file=sys.stderr)
        return 1

    files = {
        "plugin.json": MANIFEST,
        "skills/brosplain/SKILL.md": ROOT / "SKILL.md",
        "assets/icon.png": icon,
    }
    for script in sorted((ROOT / "scripts").glob("*.py")):
        files[f"skills/brosplain/scripts/{script.name}"] = script

    out = ROOT / "dist" / f"brosplain-chatgpt-{manifest['version']}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for arcname, src in files.items():
            z.write(src, arcname)

    print(f"Built {out.relative_to(ROOT)}")
    for arcname in files:
        print(f"  {arcname}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
