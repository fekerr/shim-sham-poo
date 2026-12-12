"""Hard-timeout PowerShell 7 (pwsh.exe) wrapper for WSL2 -> Windows calls."""

from __future__ import annotations

from .runner import RunResult, run_command


def run_pwsh(
    command: str,
    *,
    timeout_s: float = 15.0,
    executable: str = "pwsh.exe",
) -> RunResult:
    """Execute a PowerShell 7 command with -NoProfile and a hard timeout."""
    if not command.strip():
        raise ValueError("command must not be empty")
    return run_command(
        [executable, "-NoProfile", "-NonInteractive", "-Command", command],
        timeout_s=timeout_s,
    )
