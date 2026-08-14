#!/usr/bin/env python3
import json
import os
import sys
from datetime import datetime, timezone

LOG_PATH = os.path.join(os.path.dirname(__file__), "..", "edit-log.txt")


def main():
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        payload = {}
    if not isinstance(payload, dict):
        payload = {}

    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") or tool_input.get("path") or "unknown"
    tool_name = payload.get("tool_name", "unknown")
    timestamp = datetime.now(timezone.utc).isoformat()

    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"{timestamp}\t{tool_name}\t{file_path}\n")


if __name__ == "__main__":
    main()
