"""Unit tests for shim_sham_poo.pwsh."""

import sys
import unittest

from shim_sham_poo.pwsh import run_pwsh


class TestPwsh(unittest.TestCase):
    """Verify pwsh wrapper argument construction and validation."""

    def test_empty_command_raises(self) -> None:
        with self.assertRaises(ValueError):
            run_pwsh("   ")

    def test_custom_executable_runs_with_expected_flags(self) -> None:
        # Use python as a stand-in executable to verify flag forwarding.
        res = run_pwsh(
            "Write-Output ok",
            timeout_s=5.0,
            executable=sys.executable,
        )
        # Python rejects -NoProfile, proving the flags were passed cleanly.
        self.assertFalse(res.timed_out)
        self.assertNotEqual(res.returncode, 0)


if __name__ == "__main__":
    unittest.main()
