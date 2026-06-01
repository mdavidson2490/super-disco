#!/usr/bin/env python3
"""Fallback image editing via Gemini REST API (no external dependencies)."""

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

MIME_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}


def get_api_key(args):
    return (
        args.key
        or os.environ.get("GOOGLE_AI_API_KEY")
        or os.environ.get("GOOGLE_API_KEY")
    )


def edit(image_path, instruction, model, api_key):
    img = Path(image_path).expanduser().resolve()
    if not img.exists():
        print(f"Error: Image not found: {img}", file=sys.stderr)
        sys.exit(1)

    suffix = img.suffix.lower()
    mime = MIME_TYPES.get(suffix)
    if not mime:
        print(f"Error: Unsupported format {suffix}. Use PNG, JPEG, WebP, or GIF.", file=sys.stderr)
        sys.exit(1)

    image_b64 = base64.b64encode(img.read_bytes()).decode()

    url = f"{API_BASE}/{model}:generateContent?key={api_key}"
    body = {
        "contents": [
            {
                "parts": [
                    {"inlineData": {"mimeType": mime, "data": image_b64}},
                    {"text": instruction},
                ]
            }
        ],
        "generationConfig": {"responseModalities": ["IMAGE"]},
    }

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
    text_response = ""
    for part in parts:
        if "inlineData" in part:
            image_data = part["inlineData"]["data"]
        if "text" in part:
            text_response = part["text"]

    if not image_data:
        finish_reason = candidates[0].get("finishReason", "UNKNOWN")
        if finish_reason == "SAFETY":
            print("Error: Content blocked by safety filters. Rephrase your instruction.", file=sys.stderr)
        else:
            print(f"Error: No image in response (finishReason: {finish_reason})", file=sys.stderr)
        sys.exit(1)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = OUTPUT_DIR / f"banana_edit_{timestamp}.png"
    out_path.write_bytes(base64.b64decode(image_data))

    return {
        "filePath": str(out_path),
        "sourceImage": str(img),
        "model": model,
        "textResponse": text_response,
        "timestamp": timestamp,
    }


def main():
    parser = argparse.ArgumentParser(description="Edit an image with Gemini")
    parser.add_argument("--image", required=True, help="Path to source image")
    parser.add_argument("--instruction", required=True, help="What to change in the image")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--key", help="Google AI API key")
    args = parser.parse_args()

    api_key = get_api_key(args)
    if not api_key:
        print("Error: GOOGLE_AI_API_KEY not set.", file=sys.stderr)
        sys.exit(1)

    result = edit(args.image, args.instruction, args.model, api_key)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
