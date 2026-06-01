# Cost Tracking Reference

## Pricing Table (per image)

| Model | 512px | 1K | 2K | 4K |
|-------|-------|----|----|-----|
| gemini-3.1-flash-image-preview | $0.020 | $0.067 | $0.134 | $0.268 |
| gemini-2.5-flash-image | $0.020 | $0.039 | $0.039 | — |
| Batch API (50% discount) | half above | half above | half above | half above |

*Pricing assumes ~1,290 output tokens per image. Verify at [Gemini API Pricing](https://ai.google.dev/pricing).*

---

## Free Tier Limits

- ~10 requests per minute (per project)
- ~500 requests per day (per project)
- Resets at midnight Pacific time

---

## Cost Tracker CLI

Ledger stored at `~/.banana/costs.json`. Created automatically on first use.

```bash
# Log a generation
python3 scripts/cost_tracker.py log --model gemini-3.1-flash-image-preview --resolution 1K

# View total summary
python3 scripts/cost_tracker.py summary

# View today's usage
python3 scripts/cost_tracker.py today

# Estimate cost for a planned batch
python3 scripts/cost_tracker.py estimate --count 10 --model gemini-3.1-flash-image-preview --resolution 2K

# Reset ledger (requires confirmation)
python3 scripts/cost_tracker.py reset
```

---

## Batch Cost Estimation

When a user asks about batch generation costs, calculate:

```
total_cost = count × price_per_image[model][resolution]
batch_discount = total_cost × 0.50  (if using Batch API)
```

Example: 50 images at 1K on gemini-3.1-flash-image-preview = 50 × $0.067 = **$3.35**
With Batch API: **$1.68**
