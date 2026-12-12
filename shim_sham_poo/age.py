"""Bounded age encryption wrapper around shim_sham_poo.runner."""

from __future__ import annotations

from typing import Sequence

from .runner import RunResult, run_command


def run_age(
    args: Sequence[str],
    *,
    executable: str = "age",
    timeout_s: float = 60.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``age`` with bounded timeout."""
    return run_command([executable, *args], timeout_s=timeout_s, cwd=cwd)
