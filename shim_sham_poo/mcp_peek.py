"""Lightweight MCP traffic peek formatter for shim-sham-poo."""

from __future__ import annotations

from typing import Any, Mapping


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
