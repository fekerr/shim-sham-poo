"""Bounded rclone wrapper around shim_sham_poo.runner."""

from __future__ import annotations

from typing import Sequence

from .runner import RunResult, run_command


def run_rclone(
    args: Sequence[str],
    *,
    executable: str = "rclone",
    timeout_s: float = 60.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``rclone`` with bounded timeout."""
    return run_command([executable, *args], timeout_s=timeout_s, cwd=cwd)
