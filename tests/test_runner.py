"""Unit tests for shim_sham_poo.runner."""

import sys
import unittest

from shim_sham_poo.runner import run_command


class TestRunner(unittest.TestCase):
    """Verify timeout, exit-code, and validation behavior."""

    def test_success_captures_stdout_and_exit_zero(self) -> None:
        res = run_command([sys.executable, "-c", "print('ok')"], timeout_s=5.0)
        self.assertFalse(res.timed_out)
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "ok")

    def test_nonzero_exit_surfaces_cleanly(self) -> None:
        res = run_command(
            [sys.executable, "-c", "import sys; sys.exit(3)"],
            timeout_s=5.0,
        )
        self.assertFalse(res.timed_out)
        self.assertEqual(res.returncode, 3)

    def test_timeout_kills_process_group(self) -> None:
        res = run_command(
            [sys.executable, "-c", "import time; time.sleep(10)"],
            timeout_s=0.2,
        )
        self.assertTrue(res.timed_out)
        self.assertIsNone(res.returncode)

    def test_empty_argv_raises(self) -> None:
        with self.assertRaises(ValueError):
            run_command([], timeout_s=5.0)


if __name__ == "__main__":
    unittest.main()
