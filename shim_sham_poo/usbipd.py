"""Bounded usbipd.exe wrapper around shim_sham_poo.runner."""

from __future__ import annotations

from typing import Sequence

from .runner import RunResult, run_command


def run_usbipd(
    args: Sequence[str],
    *,
    executable: str = "usbipd.exe",
    timeout_s: float = 15.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``usbipd.exe`` with bounded timeout."""
    return run_command([executable, *args], timeout_s=timeout_s, cwd=cwd)
