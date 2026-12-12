"""Bounded recurring/cron-style wrapper around shim_sham_poo.runner."""

from __future__ import annotations

import argparse
import sys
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


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint for bounded ``sSP.cron`` runs."""
    parser = argparse.ArgumentParser(description="Bounded sSP.cron wrapper")
    parser.add_argument("--interval", type=float, default=300.0)
    parser.add_argument("--max-runs", type=int, default=1)
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("--cwd", default=None)
    parser.add_argument("cmd", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    cmd = list(args.cmd)
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        parser.error("command required after --")
    results = run_periodic(
        cmd,
        interval_s=args.interval,
        max_runs=args.max_runs,
        timeout_s=args.timeout,
        cwd=args.cwd,
    )
    return results[-1].returncode


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
