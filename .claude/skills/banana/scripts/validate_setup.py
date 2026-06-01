#!/usr/bin/env python3
"""Validate the nanobanana MCP server configuration."""

import json
import os
import shutil
import sys
from pathlib import Path

SETTINGS_PATH = Path.home() / ".claude" / "settings.json"
OUTPUT_DIR = Path.home() / "Documents" / "nanobanana_generated"
MCP_SERVER_NAME = "nanobanana-mcp"
REQUIRED_PACKAGE = "@ycse/nanobanana-mcp"


def check(label, passed, detail=""):
    status = "✓" if passed else "✗"
    line = f"  {status} {label}"
    if detail:
        line += f" — {detail}"
    print(line)
    return passed


def run_checks():
    results = []
    print("Banana Claude — Setup Validation\n")

    # 1. Settings file exists
    results.append(check("Settings file exists", SETTINGS_PATH.exists(), str(SETTINGS_PATH)))

    if not SETTINGS_PATH.exists():
        print("\n→ Run setup_mcp.py to configure the MCP server.")
        return False

    # 2. Valid JSON
    try:
        with open(SETTINGS_PATH) as f:
            settings = json.load(f)
        results.append(check("Settings file is valid JSON", True))
    except json.JSONDecodeError as e:
        results.append(check("Settings file is valid JSON", False, str(e)))
        return False

    # 3. MCP server configured
    mcp_servers = settings.get("mcpServers", {})
    has_server = MCP_SERVER_NAME in mcp_servers
    results.append(check(f"MCP server '{MCP_SERVER_NAME}' registered", has_server))

    if not has_server:
        print("\n→ Run: python3 setup_mcp.py --key YOUR_API_KEY")
        return False

    server = mcp_servers[MCP_SERVER_NAME]

    # 4. Command is npx
    cmd = server.get("command", "")
    results.append(check("Command is 'npx'", cmd == "npx", repr(cmd)))

    # 5. Package specified
    args = server.get("args", [])
    has_package = REQUIRED_PACKAGE in args
    results.append(check(f"Package '{REQUIRED_PACKAGE}' specified", has_package))

    # 6. API key configured
    env = server.get("env", {})
    api_key = env.get("GOOGLE_AI_API_KEY", "")
    if api_key:
        masked = api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
        results.append(check("GOOGLE_AI_API_KEY configured", True, masked))
    else:
        results.append(check("GOOGLE_AI_API_KEY configured", False, "not set"))

    # 7. Model configured
    model = env.get("NANOBANANA_MODEL", "")
    if model:
        results.append(check("NANOBANANA_MODEL set", True, model))
    else:
        results.append(check("NANOBANANA_MODEL set", True, "(using package default)"))

    # 8. npx available in PATH
    npx_path = shutil.which("npx")
    results.append(check("npx available in PATH", bool(npx_path), npx_path or "not found"))

    # 9. Output directory
    out_dir = Path(env.get("NANOBANANA_OUTPUT_DIR", str(OUTPUT_DIR)))
    if out_dir.exists():
        results.append(check("Output directory exists", True, str(out_dir)))
    else:
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            results.append(check("Output directory created", True, str(out_dir)))
        except OSError as e:
            results.append(check("Output directory accessible", False, str(e)))

    passed = sum(results)
    total = len(results)
    print(f"\n{passed}/{total} checks passed")

    if passed == total:
        print("✓ banana-claude is ready to use!")
        print("  Try: /banana generate a product photo of a coffee mug")
    else:
        print("→ Fix the issues above, then restart Claude Code.")

    return passed == total


if __name__ == "__main__":
    sys.exit(0 if run_checks() else 1)
