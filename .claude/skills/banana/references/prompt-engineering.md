# Prompt Engineering Reference — Banana Claude

## The 5-Component Formula

Write every prompt as a natural narrative paragraph using this structure:

```
[Subject] [Action] [Location/Context] [Composition] [Style]
```

**Optimal length:** 100–200 words for standard work.

| Component | Weight | What to describe |
|-----------|--------|-----------------|
| **Subject** | 30% | Specific physical details — age, materials, expressions, colors, textures |
| **Action** | 15% | Present-tense verbs showing what's happening right now |
| **Location/Context** | 15% | Environmental details, time of day, weather, setting |
| **Composition** | 15% | Camera angle, framing, focal length, subject placement |
| **Style** | 25% | Visual aesthetic, lighting setup, camera model, film stock, medium |

---

## Critical Rules

### Write Prose, Never Lists
**Wrong:**
> woman, red dress, sunset, dramatic, 4k, cinematic, beautiful

**Correct:**
> A woman in her mid-thirties wearing a flowing crimson silk dress stands at the edge of a coastal cliff, her hair caught by the wind. Shot from a low angle looking up, the camera frames her against a bruised violet and amber sunset sky. The composition places her at the left third, empty sky balancing right. Lit by the last direct sun as a practical key light, with the ocean's blue-hour reflection as fill. Shot on a Sony A7 IV with an 85mm f/1.4 lens, shallow depth of field with soft bokeh behind her. The aesthetic references Terrence Malick's golden-hour cinematography with a Kodak Vision3 500T film emulation grade.

---

## Banned Terms (degrade output quality)

Never use these — replace with prestigious anchors instead:

| Banned | Use Instead |
|--------|------------|
| `4k`, `8k` | *"shot on Phase One IQ4"* |
| `masterpiece` | *"Pulitzer Prize-winning photograph"* |
| `ultra-realistic` | *"documentary realism"* |
| `highly detailed` | Describe the specific details you want |
| `photorealistic` | *"editorial photography"* |
| `trending on artstation` | Reference specific artists or awards |
| `best quality` | Describe what quality looks like for this image |

---

## No Negative Prompts

Gemini does not support negative prompts. Rephrase exclusions positively:

| Instead of | Write |
|-----------|-------|
| "no blur" | "tack-sharp, razor focus throughout" |
| "no background clutter" | "isolated on a clean, minimal background" |
| "no text" | (just don't mention text) |
| "not dark" | "bright, well-lit, airy atmosphere" |

---

## Text in Images

- Maximum ~25 characters for reliable rendering
- Place text in quotation marks in your prompt
- Specify position clearly: *"centered below the product"*, *"top-left corner"*
- Specify font style: *"bold sans-serif in white"*

---

## Domain Mode Templates

### Cinema Mode
> [Character description] [emotion/state] in [specific location], [time of day]. [Camera movement/angle], [lens spec], [composition rule]. [Film stock], [color grade reference], [director's visual style]. Shot on [specific camera]. [Lighting setup with practical sources].

### Product Mode
> [Product name and material] [hero shot angle] on [surface material], [background description]. [Lighting: key, fill, rim], [shadow type]. [Styling details]. Shot on [camera], [lens], [aperture]. [Color palette]. [Brand aesthetic reference].

### Portrait Mode
> [Subject description: age, ethnicity, expression], [clothing], [pose]. [Location/background]. [Catchlight description], [lighting pattern: Rembrandt/loop/butterfly], [skin rendering]. Shot on [camera], [lens] at f/[aperture]. [Color grade].

### Editorial/Fashion Mode
> [Model description] wearing [specific garment details] in [location]. [Editorial concept]. Shot for [publication type]. [Lighting: natural/strobe/mixed]. [Composition: full-length/mid/close]. [Season/collection reference]. [Photographer style reference].

### UI/Web Mode
> [Device type] mockup displaying [app/website description]. [Color scheme]. [UI components visible]. [Screen content description]. [Environment: desk/hand/floating]. [Lighting: studio/natural]. Flat lay or [angle] perspective. [Brand aesthetic].

### Logo Mode
> Vector-style logo mark for [company type]. [Symbol/icon description]. [Color palette: max 3 colors]. [Typography if any: font style, weight]. Isolated on [background]. [Style: minimalist/geometric/organic/wordmark]. Scalable, clean edges, bold geometry.

### Landscape Mode
> [Location type] during [time of day/weather]. [Foreground elements], [midground], [background/sky]. [Atmospheric conditions: mist, rays, clouds]. Shot with [lens type], [composition technique: rule of thirds/leading lines/symmetry]. [Color temperature]. [Photographer style].

### Abstract Mode
> [Medium: oil paint/digital/watercolor/generative]. [Color palette and relationships]. [Texture description]. [Movement or energy quality]. [Scale reference]. [Artistic movement reference]. [Mood/emotional quality]. [Lighting on texture].

---

## Visual Weight Distribution

For a compelling image, allocate attention:
- **30%** — Subject specificity and detail
- **25%** — Style, lighting, and camera references
- **15%** — Context and environment
- **15%** — Composition and framing
- **15%** — Action and dynamic quality

---

## Safety Filter Strategies

When content is blocked, rephrase using:
1. **Abstraction** — describe emotion or concept rather than literal content
2. **Artistic framing** — reference fine art, museum context, or academic setting
3. **Metaphor** — use symbolic or allegorical language

**Never** auto-retry with the same blocked prompt. Offer the user 2–3 rephrasings instead.

---

## Adapting Prompts from Other AI Generators

### From Midjourney
- Remove `--ar`, `--v`, `--style` flags
- Convert `::` weight syntax to prose emphasis
- Remove quality modifiers (`--q 2`, `--hd`)
- Add camera/lens specificity

### From DALL-E
- Usually needs more technical camera/lighting vocabulary
- Add film stock or photography references
- Specify exact composition angle and framing

---

## Proven Templates

### Instagram Product Ad
> A [product] sits centered on a [texture] surface, lit by soft north-facing window light with a single white fill card eliminating harsh shadows. The background is [color] seamless paper, slightly out of focus. Shot overhead at f/8 on a [camera] with a 100mm macro lens, product occupying 60% of frame. [Brand color] accent in the props. Clean, aspirational, lifestyle-adjacent. Muted but warm color grade, akin to editorial catalog photography.

### SaaS Marketing Hero
> A [device] displaying a clean [app/dashboard] UI floats against a gradient background transitioning from [color1] to [color2]. Subtle drop shadow grounds the device. [UI elements] visible on screen. Isometric angle at 15 degrees. Shot-style illustration with vector-clean edges. [Brand palette]. Professional, trustworthy, modern. Inspired by Stripe and Linear's marketing aesthetic.
