"""Bounded recurring/cron-style wrapper around shim_sham_poo.runner."""

from __future__ import annotations

import time
from typing import Callable, Sequence

from .runner import RunResult, run_command


def run_periodic(
    argv: Sequence[str],
    *,
    interval_s: float,
    max_runs: int,
    timeout_s: float = 30.0,
    cwd: str | None = None,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> list[RunResult]:
    """Run ``argv`` up to ``max_runs`` times, sleeping ``interval_s`` between runs."""
    if max_runs < 1:
        raise ValueError("max_runs must be >= 1")
    if interval_s < 0:
        raise ValueError("interval_s must be >= 0")

    results: list[RunResult] = []
    for idx in range(max_runs):
        results.append(run_command(argv, timeout_s=timeout_s, cwd=cwd))
        if idx + 1 < max_runs and interval_s > 0:
            sleep_fn(interval_s)
    return results
