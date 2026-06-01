#!/usr/bin/env python3
"""Manage brand/style presets for banana-claude."""

import argparse
import json
import sys
from pathlib import Path

PRESETS_DIR = Path.home() / ".banana" / "presets"

BUILTIN_PRESETS = {
    "tech-saas": {
        "name": "tech-saas",
        "display_name": "Tech SaaS",
        "colors": {"primary": "#2563EB", "secondary": "#1E40AF", "accent": "#60A5FA", "background": "#F8FAFC"},
        "style": "professional, trustworthy, modern. Clean flat vector illustration with subtle gradients. Minimal UI-forward aesthetic.",
        "typography": "bold sans-serif, geometric, high contrast",
        "lighting": "soft, even, bright — no harsh shadows",
        "mood": ["professional", "trustworthy", "modern", "clean", "minimal"],
        "default_ratio": "16:9",
        "default_resolution": "1K",
        "default_model": "gemini-3.1-flash-image-preview",
    },
    "luxury": {
        "name": "luxury",
        "display_name": "Luxury Brand",
        "colors": {"primary": "#1A1A1A", "secondary": "#C9A96E", "accent": "#D4AF37", "background": "#0D0D0D"},
        "style": "elegant high-end photography. Dark backgrounds with gold accents. Exclusivity and sophistication.",
        "typography": "serif, refined, generous tracking",
        "lighting": "dramatic single-source or motivated practical lighting, deep shadows",
        "mood": ["exclusive", "sophisticated", "dark", "opulent", "refined"],
        "default_ratio": "4:3",
        "default_resolution": "2K",
        "default_model": "gemini-3.1-flash-image-preview",
    },
    "editorial": {
        "name": "editorial",
        "display_name": "Editorial Magazine",
        "colors": {"primary": "#000000", "secondary": "#FFFFFF", "accent": "#E63946", "background": "#FFFFFF"},
        "style": "bold, provocative, contemporary. Strong geometric layouts with high-contrast compositions.",
        "typography": "bold grotesque, high contrast, grid-based",
        "lighting": "high contrast, graphic shadows, strong directional",
        "mood": ["bold", "provocative", "contemporary", "graphic", "editorial"],
        "default_ratio": "3:4",
        "default_resolution": "2K",
        "default_model": "gemini-3.1-flash-image-preview",
    },
}


def load_preset(name):
    if name in BUILTIN_PRESETS:
        return BUILTIN_PRESETS[name]
    path = PRESETS_DIR / f"{name}.json"
    if path.exists():
        with open(path) as f:
            return json.load(f)
    return None


def save_preset(preset):
    PRESETS_DIR.mkdir(parents=True, exist_ok=True)
    path = PRESETS_DIR / f"{preset['name']}.json"
    with open(path, "w") as f:
        json.dump(preset, f, indent=2)


def cmd_list(args):
    print("Built-in presets:")
    for name, p in BUILTIN_PRESETS.items():
        print(f"  {name:20s} — {p['display_name']}")

    custom = list(PRESETS_DIR.glob("*.json")) if PRESETS_DIR.exists() else []
    if custom:
        print("\nCustom presets:")
        for path in custom:
            try:
                with open(path) as f:
                    p = json.load(f)
                print(f"  {path.stem:20s} — {p.get('display_name', path.stem)}")
            except Exception:
                print(f"  {path.stem:20s} — (invalid JSON)")


def cmd_show(args):
    preset = load_preset(args.name)
    if not preset:
        print(f"Error: preset '{args.name}' not found. Run 'list' to see available presets.")
        sys.exit(1)
    print(json.dumps(preset, indent=2))


def cmd_create(args):
    print("Create a new preset (press Enter to use defaults)\n")
    preset = {}
    preset["name"] = input("Preset ID (e.g. my-brand): ").strip()
    if not preset["name"]:
        print("Error: name is required")
        sys.exit(1)
    preset["display_name"] = input("Display name: ").strip() or preset["name"]
    preset["style"] = input("Style description: ").strip()
    preset["lighting"] = input("Lighting preference: ").strip()
    mood_raw = input("Mood descriptors (comma-separated): ").strip()
    preset["mood"] = [m.strip() for m in mood_raw.split(",") if m.strip()]
    preset["colors"] = {
        "primary": input("Primary color (#hex): ").strip() or "#000000",
        "secondary": input("Secondary color (#hex): ").strip() or "#FFFFFF",
        "accent": input("Accent color (#hex): ").strip() or "#FF0000",
        "background": input("Background color (#hex): ").strip() or "#FFFFFF",
    }
    preset["typography"] = input("Typography guidance: ").strip()
    preset["default_ratio"] = input("Default aspect ratio [16:9]: ").strip() or "16:9"
    preset["default_resolution"] = input("Default resolution [1K]: ").strip() or "1K"
    preset["default_model"] = "gemini-3.1-flash-image-preview"

    save_preset(preset)
    print(f"\n✓ Preset '{preset['name']}' saved to {PRESETS_DIR / preset['name']}.json")


def main():
    parser = argparse.ArgumentParser(description="Manage banana-claude brand presets")
    sub = parser.add_subparsers(dest="command", required=True)

    list_p = sub.add_parser("list", help="List all presets")
    list_p.set_defaults(func=cmd_list)

    show_p = sub.add_parser("show", help="Show a preset's values")
    show_p.add_argument("name", help="Preset name")
    show_p.set_defaults(func=cmd_show)

    create_p = sub.add_parser("create", help="Create a new preset interactively")
    create_p.set_defaults(func=cmd_create)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
