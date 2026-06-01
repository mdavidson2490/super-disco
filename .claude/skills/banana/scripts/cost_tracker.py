#!/usr/bin/env python3
"""Track image generation costs in a local JSON ledger."""

import argparse
import json
import sys
from datetime import datetime, date
from pathlib import Path

LEDGER_PATH = Path.home() / ".banana" / "costs.json"

PRICING = {
    "gemini-3.1-flash-image-preview": {"512": 0.020, "1K": 0.067, "2K": 0.134, "4K": 0.268},
    "gemini-2.5-flash-image":         {"512": 0.020, "1K": 0.039, "2K": 0.039, "4K": 0.039},
}
DEFAULT_MODEL = "gemini-3.1-flash-image-preview"
FALLBACK_PRICE = 0.067


def price_for(model, resolution):
    model_prices = PRICING.get(model)
    if model_prices is None:
        print(f"Warning: unknown model '{model}', using 3.1 Flash pricing", file=sys.stderr)
        model_prices = PRICING[DEFAULT_MODEL]
    cost = model_prices.get(resolution)
    if cost is None:
        print(f"Warning: unknown resolution '{resolution}', using 1K pricing", file=sys.stderr)
        cost = model_prices.get("1K", FALLBACK_PRICE)
    return cost


def load_ledger():
    if not LEDGER_PATH.exists():
        return {"entries": [], "total_images": 0, "total_cost": 0.0}
    with open(LEDGER_PATH) as f:
        return json.load(f)


def save_ledger(ledger):
    LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(LEDGER_PATH, "w") as f:
        json.dump(ledger, f, indent=2)


def cmd_log(args):
    ledger = load_ledger()
    cost = price_for(args.model, args.resolution)
    entry = {
        "timestamp": datetime.now().isoformat(),
        "model": args.model,
        "resolution": args.resolution,
        "cost": cost,
    }
    ledger["entries"].append(entry)
    ledger["total_images"] += 1
    ledger["total_cost"] = round(ledger["total_cost"] + cost, 6)
    save_ledger(ledger)
    print(json.dumps({"logged": entry, "running_total": ledger["total_cost"]}))


def cmd_summary(args):
    ledger = load_ledger()
    if not ledger["entries"]:
        print("No generations logged yet.")
        return

    # 7-day breakdown
    today = date.today()
    daily = {}
    for e in ledger["entries"]:
        d = e["timestamp"][:10]
        daily.setdefault(d, {"images": 0, "cost": 0.0})
        daily[d]["images"] += 1
        daily[d]["cost"] = round(daily[d]["cost"] + e["cost"], 6)

    recent = sorted(daily.items(), reverse=True)[:7]

    print(f"Total: {ledger['total_images']} images — ${ledger['total_cost']:.4f}")
    print("\nLast 7 days:")
    for d, stats in recent:
        print(f"  {d}: {stats['images']} images — ${stats['cost']:.4f}")


def cmd_today(args):
    ledger = load_ledger()
    today = date.today().isoformat()
    entries = [e for e in ledger["entries"] if e["timestamp"].startswith(today)]
    total = sum(e["cost"] for e in entries)
    print(f"Today ({today}): {len(entries)} images — ${round(total, 4):.4f}")


def cmd_estimate(args):
    cost_each = price_for(args.model, args.resolution)
    total = cost_each * args.count
    batch_total = total * 0.5
    print(f"Estimate for {args.count} × {args.resolution} on {args.model}:")
    print(f"  Standard:  ${total:.4f}  (${cost_each:.4f} each)")
    print(f"  Batch API: ${batch_total:.4f}  (50% discount)")


def cmd_reset(args):
    confirm = input("Reset all cost data? Type 'yes' to confirm: ").strip()
    if confirm.lower() == "yes":
        save_ledger({"entries": [], "total_images": 0, "total_cost": 0.0})
        print("Ledger reset.")
    else:
        print("Cancelled.")


def main():
    parser = argparse.ArgumentParser(description="Track banana-claude image generation costs")
    sub = parser.add_subparsers(dest="command", required=True)

    log_p = sub.add_parser("log", help="Log a generation")
    log_p.add_argument("--model", default=DEFAULT_MODEL)
    log_p.add_argument("--resolution", default="1K")
    log_p.set_defaults(func=cmd_log)

    sum_p = sub.add_parser("summary", help="Show summary")
    sum_p.set_defaults(func=cmd_summary)

    today_p = sub.add_parser("today", help="Show today's usage")
    today_p.set_defaults(func=cmd_today)

    est_p = sub.add_parser("estimate", help="Estimate batch cost")
    est_p.add_argument("--count", type=int, required=True)
    est_p.add_argument("--model", default=DEFAULT_MODEL)
    est_p.add_argument("--resolution", default="1K")
    est_p.set_defaults(func=cmd_estimate)

    reset_p = sub.add_parser("reset", help="Reset ledger")
    reset_p.set_defaults(func=cmd_reset)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
