# MCP Tools Reference — @ycse/nanobanana-mcp

## Requirements
- MCP server: `@ycse/nanobanana-mcp` (via npx)
- Environment variable: `GOOGLE_AI_API_KEY`
- Output directory: `~/Documents/nanobanana_generated/` (auto-created)

---

## Available Tools

### `gemini_generate_image`
Generate an image from a text prompt.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `prompt` | string | ✅ | Crafted image description (100–200 words) |
| `model` | string | ❌ | Model ID (default: `gemini-3.1-flash-image-preview`) |
| `imageSize` | string | ❌ | `512`, `1K`, `2K`, or `4K` — UPPERCASE only |

**Returns:** JSON with `filePath`, `prompt`, `model`, `imageSize`, `timestamp`

---

### `gemini_edit_image`
Edit an existing image with a natural language instruction.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `image_path` | string | ✅ | Absolute path to source image (PNG/JPEG/WebP/GIF) |
| `instruction` | string | ✅ | What to change (not a full description) |
| `model` | string | ❌ | Model ID (default: `gemini-3.1-flash-image-preview`) |

**Returns:** JSON with `filePath`, `sourceImage`, `model`, `textResponse`, `timestamp`

---

### `gemini_chat`
Multi-turn visual conversation with context persistence.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `message` | string | ✅ | User message or prompt continuation |
| `session_id` | string | ❌ | Session ID for context continuity |
| `image_path` | string | ❌ | Image to include in the conversation turn |

**Returns:** JSON with `response`, `session_id`, `filePath` (if image generated)

---

### `set_aspect_ratio`
Configure the aspect ratio for subsequent image generations.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `ratio` | string | ✅ | e.g. `1:1`, `16:9`, `9:16`, `4:3`, `21:9` |

**Call this before every `gemini_generate_image` call.**

---

### `set_model`
Switch between Gemini models.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | ✅ | Model ID string |

---

## Parameters That Do NOT Exist

These are common copy-paste errors — they get silently ignored, not errors:
- `numberOfImages` ❌
- `negativePrompt` ❌
- `seed` ❌
- `guidance_scale` ❌
- `cfg_scale` ❌
- `steps` ❌

---

## Output Location

All generated images save to: `~/Documents/nanobanana_generated/`
Filenames use timestamp format: `banana_YYYYMMDD_HHMMSS.png`

---

## Error Reference

| HTTP Code | Meaning | Action |
|-----------|---------|--------|
| 429 | Rate limit exceeded | Exponential backoff retry |
| 400 | Bad request | Check parameter names and values |
| 403 | Billing not enabled | Direct user to Google AI Studio billing |
| 500 | Content policy block | Rephrase prompt with abstraction |
