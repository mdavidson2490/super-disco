#!/usr/bin/env python3
"""Configure the nanobanana MCP server in Claude Code settings."""

import json
import os
import sys
import argparse
from pathlib import Path

SETTINGS_PATH = Path.home() / ".claude" / "settings.json"
MCP_SERVER_NAME = "nanobanana-mcp"
NPX_PACKAGE = "@ycse/nanobanana-mcp"
DEFAULT_MODEL = "gemini-3.1-flash-image-preview"
DEFAULT_OUTPUT_DIR = str(Path.home() / "Documents" / "nanobanana_generated")


def load_settings():
    if not SETTINGS_PATH.exists():
        return {}
    with open(SETTINGS_PATH) as f:
        return json.load(f)


def save_settings(settings):
    SETTINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(SETTINGS_PATH, "w") as f:
        json.dump(settings, f, indent=2)


def mask_key(key):
    if len(key) <= 12:
        return "***"
    return key[:8] + "..." + key[-4:]


def check_config():
    if not SETTINGS_PATH.exists():
        print("✗ Settings file not found:", SETTINGS_PATH)
        return False

    try:
        settings = load_settings()
    except json.JSONDecodeError:
        print("✗ Settings file contains invalid JSON")
        return False

    mcp_servers = settings.get("mcpServers", {})
    if MCP_SERVER_NAME not in mcp_servers:
        print(f"✗ MCP server '{MCP_SERVER_NAME}' not configured")
        return False

    server = mcp_servers[MCP_SERVER_NAME]
    env = server.get("env", {})
    api_key = env.get("GOOGLE_AI_API_KEY", "")

    print(f"✓ MCP server '{MCP_SERVER_NAME}' configured")
    print(f"  Command: {server.get('command', '?')}")
    print(f"  Package: {' '.join(server.get('args', []))}")
    print(f"  API Key: {mask_key(api_key) if api_key else '(not set)'}")
    print(f"  Model:   {env.get('NANOBANANA_MODEL', '(using package default)')}")
    print(f"  Output:  {env.get('NANOBANANA_OUTPUT_DIR', DEFAULT_OUTPUT_DIR)}")
    return True


def get_api_key(args):
    if args.key:
        return args.key
    env_key = os.environ.get("GOOGLE_AI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if env_key:
        return env_key
    return input("Enter your Google AI API key (from https://aistudio.google.com): ").strip()


def configure(api_key):
    settings = load_settings()
    settings.setdefault("mcpServers", {})[MCP_SERVER_NAME] = {
        "command": "npx",
        "args": ["-y", NPX_PACKAGE],
        "env": {
            "GOOGLE_AI_API_KEY": api_key,
            "NANOBANANA_MODEL": DEFAULT_MODEL,
            "NANOBANANA_OUTPUT_DIR": DEFAULT_OUTPUT_DIR,
        },
    }
    save_settings(settings)
    Path(DEFAULT_OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    print(f"✓ Configured '{MCP_SERVER_NAME}' MCP server")
    print(f"  API Key: {mask_key(api_key)}")
    print(f"  Model:   {DEFAULT_MODEL}")
    print(f"  Output:  {DEFAULT_OUTPUT_DIR}")
    print()
    print("→ Restart Claude Code to activate the MCP server.")


def remove_config():
    settings = load_settings()
    mcp_servers = settings.get("mcpServers", {})
    if MCP_SERVER_NAME in mcp_servers:
        del mcp_servers[MCP_SERVER_NAME]
        save_settings(settings)
        print(f"✓ Removed '{MCP_SERVER_NAME}' MCP server configuration")
    else:
        print(f"'{MCP_SERVER_NAME}' was not configured")


def main():
    parser = argparse.ArgumentParser(
        description="Configure the nanobanana MCP server for banana-claude"
    )
    parser.add_argument("--key", help="Google AI API key")
    parser.add_argument("--check", action="store_true", help="Check current configuration")
    parser.add_argument("--remove", action="store_true", help="Remove MCP configuration")
    args = parser.parse_args()

    if args.check:
        sys.exit(0 if check_config() else 1)

    if args.remove:
        remove_config()
        return

    api_key = get_api_key(args)
    if not api_key:
        print("Error: API key is required.")
        print("Get a free key at: https://aistudio.google.com")
        sys.exit(1)

    configure(api_key)


if __name__ == "__main__":
    main()
