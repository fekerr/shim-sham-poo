"""Bounded v4l2-ctl and ffmpeg wrappers around shim_sham_poo.runner."""

from __future__ import annotations

from typing import Sequence

from .runner import RunResult, run_command


def run_v4l2_ctl(
    args: Sequence[str],
    *,
    executable: str = "v4l2-ctl",
    timeout_s: float = 10.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``v4l2-ctl`` with bounded timeout."""
    return run_command([executable, *args], timeout_s=timeout_s, cwd=cwd)


def run_ffmpeg(
    args: Sequence[str],
    *,
    executable: str = "ffmpeg",
    timeout_s: float = 30.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``ffmpeg`` with ``-nostdin`` and bounded timeout."""
    return run_command(
        [executable, "-nostdin", *args], timeout_s=timeout_s, cwd=cwd
    )
