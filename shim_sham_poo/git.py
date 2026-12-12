"""Bounded git CLI wrapper around shim_sham_poo.runner."""

from __future__ import annotations

from typing import Sequence

from .runner import RunResult, run_command


def run_git(
    args: Sequence[str],
    *,
    repo: str | None = None,
    executable: str = "git",
    timeout_s: float = 20.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``git`` with optional ``-C <repo>`` and bounded timeout."""
    cmd = [executable]
    if repo is not None:
        cmd.extend(["-C", repo])
    cmd.extend(args)
    return run_command(cmd, timeout_s=timeout_s, cwd=cwd)
