"""Unit tests for shim_sham_poo.cron."""

import sys
import unittest

from shim_sham_poo.cron import run_periodic


class TestCron(unittest.TestCase):
    """Verify bounded periodic execution and validation."""

    def test_run_periodic_executes_exact_count(self) -> None:
        sleeps: list[float] = []
        results = run_periodic(
            [sys.executable, "-c", "print('tick')"],
            interval_s=1.5,
            max_runs=3,
            timeout_s=5.0,
            sleep_fn=sleeps.append,
        )
        self.assertEqual(len(results), 3)
        self.assertTrue(all(r.returncode == 0 for r in results))
        self.assertEqual(sleeps, [1.5, 1.5])

    def test_invalid_max_runs_raises(self) -> None:
        with self.assertRaises(ValueError):
            run_periodic([sys.executable, "-c", "pass"], interval_s=1.0, max_runs=0)

    def test_invalid_interval_raises(self) -> None:
        with self.assertRaises(ValueError):
            run_periodic([sys.executable, "-c", "pass"], interval_s=-1.0, max_runs=1)


if __name__ == "__main__":
    unittest.main()
