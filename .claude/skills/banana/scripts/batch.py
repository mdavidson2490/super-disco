#!/usr/bin/env python3
"""Parse a CSV of image generation requests and output an execution plan."""

import argparse
import csv
import json
import sys
from pathlib import Path

DEFAULT_MODEL = "gemini-3.1-flash-image-preview"
DEFAULT_RATIO = "1:1"
DEFAULT_RESOLUTION = "1K"

PRICING = {
    "gemini-3.1-flash-image-preview": {"512": 0.020, "1K": 0.067, "2K": 0.134, "4K": 0.268},
    "gemini-2.5-flash-image":         {"512": 0.020, "1K": 0.039, "2K": 0.039, "4K": 0.039},
}
FALLBACK_PRICE = 0.067


def price_per_image(model, resolution):
    model_prices = PRICING.get(model, PRICING[DEFAULT_MODEL])
    return model_prices.get(resolution, FALLBACK_PRICE)


def parse_csv(file_path):
    rows = []
    errors = []
    path = Path(file_path).expanduser()

    if not path.exists():
        return [], [f"File not found: {path}"]

    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if "prompt" not in (reader.fieldnames or []):
                return [], ["CSV must have a 'prompt' column"]

            for i, row in enumerate(reader, start=2):
                prompt = row.get("prompt", "").strip()
                if not prompt:
                    errors.append(f"Line {i}: empty prompt, skipping")
                    continue

                rows.append({
                    "line": i,
                    "prompt": prompt,
                    "ratio": row.get("ratio", DEFAULT_RATIO).strip() or DEFAULT_RATIO,
                    "resolution": row.get("resolution", DEFAULT_RESOLUTION).strip() or DEFAULT_RESOLUTION,
                    "model": row.get("model", DEFAULT_MODEL).strip() or DEFAULT_MODEL,
                    "preset": row.get("preset", "").strip() or None,
                })
    except Exception as e:
        return [], [f"CSV parse error: {e}"]

    return rows, errors


def estimate_cost(rows):
    total = sum(price_per_image(r["model"], r["resolution"]) for r in rows)
    return round(total, 4)


def main():
    parser = argparse.ArgumentParser(description="Parse a CSV batch file for banana-claude")
    parser.add_argument("file", help="Path to CSV file")
    args = parser.parse_args()

    rows, errors = parse_csv(args.file)
    total_cost = estimate_cost(rows)

    output = {
        "total": len(rows),
        "estimated_cost_usd": total_cost,
        "rows": rows,
        "validation_messages": errors,
    }

    print(json.dumps(output, indent=2))
    sys.exit(0 if rows else 1)


if __name__ == "__main__":
    main()
