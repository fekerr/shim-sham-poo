"""Bounded GitHub CLI (gh) wrapper around shim_sham_poo.runner."""

from __future__ import annotations

from typing import Sequence

from .runner import RunResult, run_command


def run_gh(
    args: Sequence[str],
    *,
    executable: str = "gh",
    timeout_s: float = 20.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``gh`` with bounded timeout."""
    return run_command([executable, *args], timeout_s=timeout_s, cwd=cwd)
