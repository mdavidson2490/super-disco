# Gemini Image Generation Models

## Current Models

### Nano Banana 2 — `gemini-3.1-flash-image-preview` ⭐ RECOMMENDED DEFAULT
- **Speed:** Fast — optimized for high-volume work
- **Aspect ratios:** All 14, including extreme formats (1:8, 8:1)
- **Max resolution:** 4K (4096×4096)
- **Features:** Google Search grounding, thinking levels, image-only output mode
- **Pricing per image:**
  - 512px: ~$0.020
  - 1K: ~$0.067
  - 2K: ~$0.134
  - 4K: ~$0.268

### Nano Banana — `gemini-2.5-flash-image`
- **Speed:** Standard
- **Aspect ratios:** 10 standard ratios
- **Max resolution:** 1K
- **Pricing per image:** ~$0.039
- **Best for:** Budget-conscious users, high-volume simple tasks

### Nano Banana Pro — `gemini-3-pro-image-preview` ⛔ DEPRECATED
- **Status:** Shut down by Google on March 9, 2026
- **Action:** Migrate to `gemini-3.1-flash-image-preview`

---

## Resolution Options

| Size | Pixels | Notes |
|------|--------|-------|
| `512` | 512×512 | Fastest, cheapest |
| `1K` | 1024×1024 | Good balance |
| `2K` | 2048×2048 | High quality |
| `4K` | 4096×4096 | Max quality, highest cost |

**IMPORTANT:** Resolution values must be UPPERCASE (`1K`, not `1k`). Lowercase fails silently.

---

## Supported Aspect Ratios

Standard: `1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `3:2`, `2:3`

Extended (Nano Banana 2 only): `21:9`, `9:21`, `1:2`, `2:1`, `1:4`, `4:1`, `1:8`, `8:1`

---

## Free Tier Limits (per Google Cloud project)

- ~10 requests per minute
- ~500 requests per day
- Resets at midnight Pacific time

---

## Key Constraints

- **No transparent backgrounds** — generate on solid color then use post-processing
- **Text rendering:** Reliable only under ~25 characters
- **One image per API call** — no batch parameter exists
- **Safety filters** are known to be overly cautious — rephrase rather than retry

---

## Pricing Note

Pricing assumes ~1,290 output tokens per image. Verify current rates at the Gemini API documentation. Batch API provides 50% discount for asynchronous processing.
