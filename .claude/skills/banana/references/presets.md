# Brand/Style Presets Reference

Presets are stored as JSON files in `~/.banana/presets/`. Each preset captures brand identity for consistent visual output across multiple generations.

## Preset Schema

```json
{
  "name": "preset-id",
  "display_name": "Human Readable Name",
  "colors": {
    "primary": "#hex",
    "secondary": "#hex",
    "accent": "#hex",
    "background": "#hex"
  },
  "style": "prose description of visual style",
  "typography": "font style guidance",
  "lighting": "preferred lighting setup",
  "mood": ["descriptor1", "descriptor2", "descriptor3"],
  "default_ratio": "16:9",
  "default_resolution": "1K",
  "default_model": "gemini-3.1-flash-image-preview"
}
```

## Built-in Presets

### Tech SaaS (`tech-saas`)
```json
{
  "name": "tech-saas",
  "display_name": "Tech SaaS",
  "colors": {
    "primary": "#2563EB",
    "secondary": "#1E40AF",
    "accent": "#60A5FA",
    "background": "#F8FAFC"
  },
  "style": "professional, trustworthy, modern. Clean flat vector illustration style with subtle gradients. Minimal UI-forward aesthetic inspired by Linear and Stripe.",
  "typography": "bold sans-serif, geometric, high contrast",
  "lighting": "soft, even, bright — no harsh shadows",
  "mood": ["professional", "trustworthy", "modern", "clean", "minimal"],
  "default_ratio": "16:9",
  "default_resolution": "1K"
}
```

### Luxury Brand (`luxury`)
```json
{
  "name": "luxury",
  "display_name": "Luxury Brand",
  "colors": {
    "primary": "#1A1A1A",
    "secondary": "#C9A96E",
    "accent": "#D4AF37",
    "background": "#0D0D0D"
  },
  "style": "elegant high-end photography. Dark backgrounds with gold accents. Exclusivity and sophistication. References Vogue, Rolls-Royce, and haute couture aesthetics.",
  "typography": "serif, refined, generous tracking",
  "lighting": "dramatic single-source or motivated practical lighting, deep shadows",
  "mood": ["exclusive", "sophisticated", "dark", "opulent", "refined"],
  "default_ratio": "4:3",
  "default_resolution": "2K"
}
```

### Editorial Magazine (`editorial`)
```json
{
  "name": "editorial",
  "display_name": "Editorial Magazine",
  "colors": {
    "primary": "#000000",
    "secondary": "#FFFFFF",
    "accent": "#E63946",
    "background": "#FFFFFF"
  },
  "style": "bold, provocative, contemporary. Strong geometric layouts with black-and-white compositions and red accents. References i-D, COLORS magazine, and Dazed & Confused.",
  "typography": "bold grotesque, high contrast, grid-based",
  "lighting": "high contrast, graphic shadows, strong directional",
  "mood": ["bold", "provocative", "contemporary", "graphic", "editorial"],
  "default_ratio": "3:4",
  "default_resolution": "2K"
}
```

---

## Commands

```bash
# List all available presets
python3 scripts/presets.py list

# Show a specific preset's values
python3 scripts/presets.py show <preset-name>

# Create a new preset interactively
python3 scripts/presets.py create

# Apply preset values to inform generation (Claude reads the preset and uses values)
python3 scripts/presets.py show <preset-name>
```

---

## Usage Rule

**User instructions always override preset values.** Presets provide defaults, not constraints. If a user specifies a color or style that differs from a preset, use the user's specification.

When applying a preset, extract its `style`, `lighting`, and `mood` values and incorporate them naturally into your prompt using the 5-Component Formula. Do not mechanically append preset fields — weave them into coherent prose.
