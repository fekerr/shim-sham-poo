"""Bounded ssh wrapper around shim_sham_poo.runner."""

from __future__ import annotations

from typing import Sequence

from .runner import RunResult, run_command


def run_ssh(
    target: str,
    remote_args: Sequence[str],
    *,
    executable: str = "ssh",
    timeout_s: float = 20.0,
    connect_timeout_s: int = 5,
    cwd: str | None = None,
) -> RunResult:
    """Run ``ssh`` with ``BatchMode=yes`` and bounded timeouts."""
    cmd = [
        executable,
        "-o",
        "BatchMode=yes",
        "-o",
        f"ConnectTimeout={connect_timeout_s}",
        target,
        *remote_args,
    ]
    return run_command(cmd, timeout_s=timeout_s, cwd=cwd)
