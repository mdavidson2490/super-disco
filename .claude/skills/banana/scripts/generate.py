#!/usr/bin/env python3
"""Fallback image generation via Gemini REST API (no external dependencies)."""

import argparse
import base64
import json
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

DEFAULT_MODEL = "gemini-3.1-flash-image-preview"
OUTPUT_DIR = Path.home() / "Documents" / "nanobanana_generated"
API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
MAX_RETRIES = 3
TIMEOUT = 120


def get_api_key(args):
    return (
        args.key
        or os.environ.get("GOOGLE_AI_API_KEY")
        or os.environ.get("GOOGLE_API_KEY")
    )


def generate(prompt, model, aspect_ratio, resolution, api_key, thinking_level=None):
    url = f"{API_BASE}/{model}:generateContent?key={api_key}"

    generation_config = {"responseModalities": ["IMAGE"]}
    if resolution:
        generation_config["imageSize"] = resolution  # must be UPPERCASE
    if aspect_ratio:
        generation_config["aspectRatio"] = aspect_ratio

    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": generation_config,
    }

    if thinking_level:
        body["generationConfig"]["thinkingConfig"] = {"thinkingBudget": thinking_level}

    data = json.dumps(body).encode()
    req = urllib.request.Request(
        url, data=data, headers={"Content-Type": "application/json"}, method="POST"
    )

    for attempt in range(MAX_RETRIES):
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                result = json.loads(resp.read())
            break
        except urllib.error.HTTPError as e:
            body_text = e.read().decode()
            if e.code == 429:
                wait = 2 ** (attempt + 1)
                print(f"Rate limited. Waiting {wait}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            if "billing" in body_text.lower():
                print("Error: Billing not enabled. Visit https://aistudio.google.com", file=sys.stderr)
                sys.exit(1)
            print(f"HTTP {e.code}: {body_text}", file=sys.stderr)
            sys.exit(1)
    else:
        print("Error: Max retries exceeded (rate limit)", file=sys.stderr)
        sys.exit(1)

    candidates = result.get("candidates", [])
    if not candidates:
        print("Error: No candidates in response", file=sys.stderr)
        sys.exit(1)

    parts = candidates[0].get("content", {}).get("parts", [])
    image_data = None
    for part in parts:
        if "inlineData" in part:
            image_data = part["inlineData"]["data"]
            break

    if not image_data:
        finish_reason = candidates[0].get("finishReason", "UNKNOWN")
        if finish_reason == "SAFETY":
            print("Error: Content blocked by safety filters. Rephrase your prompt.", file=sys.stderr)
        else:
            print(f"Error: No image in response (finishReason: {finish_reason})", file=sys.stderr)
        sys.exit(1)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = OUTPUT_DIR / f"banana_{timestamp}.png"
    out_path.write_bytes(base64.b64decode(image_data))

    return {
        "filePath": str(out_path),
        "prompt": prompt,
        "model": model,
        "aspectRatio": aspect_ratio,
        "imageSize": resolution,
        "timestamp": timestamp,
    }


def main():
    parser = argparse.ArgumentParser(description="Generate an image with Gemini")
    parser.add_argument("--prompt", required=True, help="Image prompt (100-200 words)")
    parser.add_argument("--aspect-ratio", default="1:1", help="e.g. 16:9, 9:16, 4:3")
    parser.add_argument("--resolution", default="1K", help="512, 1K, 2K, or 4K (uppercase)")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--thinking", choices=["minimal", "low", "medium", "high"],
                        help="Thinking level (Nano Banana 2 only)")
    parser.add_argument("--key", help="Google AI API key")
    args = parser.parse_args()

    api_key = get_api_key(args)
    if not api_key:
        print("Error: GOOGLE_AI_API_KEY not set. Run setup_mcp.py or export the variable.", file=sys.stderr)
        sys.exit(1)

    thinking_map = {"minimal": 512, "low": 1024, "medium": 4096, "high": 8192}
    thinking_level = thinking_map.get(args.thinking)

    result = generate(args.prompt, args.model, args.aspect_ratio, args.resolution, api_key, thinking_level)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
