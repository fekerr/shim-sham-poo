"""Core subprocess runner with hard timeouts and structured results."""

from __future__ import annotations

from dataclasses import dataclass
import os
import signal
import subprocess
import time
from typing import Sequence


@dataclass(frozen=True)
class RunResult:
    """Structured outcome of a shimmed executable invocation."""

    argv: list[str]
    returncode: int | None
    stdout: str
    stderr: str
    timed_out: bool
    duration_s: float


def run_command(
    argv: Sequence[str],
    *,
    timeout_s: float = 30.0,
    cwd: str | None = None,
) -> RunResult:
    """Run ``argv`` in its own process group with a hard timeout.

    Never suppresses errors or redirects output to null.
    """
    if not argv:
        raise ValueError("argv must not be empty")
    if timeout_s <= 0:
        raise ValueError("timeout_s must be positive")

    cmd = list(argv)
    start = time.monotonic()
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=timeout_s)
        returncode: int | None = proc.returncode
    except subprocess.TimeoutExpired:
        timed_out = True
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        stdout, stderr = proc.communicate()
        returncode = None

    return RunResult(
        argv=cmd,
        returncode=returncode,
        stdout=stdout,
        stderr=stderr,
        timed_out=timed_out,
        duration_s=round(time.monotonic() - start, 4),
    )
