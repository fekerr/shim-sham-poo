"""Lightweight MCP traffic peek formatter for shim-sham-poo."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Mapping, Sequence


def summarize_mesh_status(payload: Mapping[str, Any]) -> str:
    """Return a concise one-line summary of mesh-server get_mesh_status."""
    nodes = payload.get("nodes", {})
    online = [
        f"{name}({info.get('latency', '?')})"
        for name, info in nodes.items()
        if isinstance(info, Mapping) and info.get("online")
    ]
    offline = [
        name
        for name, info in nodes.items()
        if isinstance(info, Mapping) and not info.get("online")
    ]
    return f"online=[{', '.join(online)}] offline=[{', '.join(offline)}]"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint: read mesh status JSON from stdin or --file."""
    parser = argparse.ArgumentParser(description="Format mesh_status JSON")
    parser.add_argument("--file", default=None, help="JSON file path")
    args = parser.parse_args(argv)
    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            payload = json.load(fh)
    else:
        payload = json.load(sys.stdin)
    print(summarize_mesh_status(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
