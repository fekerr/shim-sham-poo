"""Unit tests for shim_sham_poo.age."""

import unittest
from unittest import mock

from shim_sham_poo.age import run_age
from shim_sham_poo.runner import RunResult


class TestAge(unittest.TestCase):
    def test_run_age_invokes_runner(self) -> None:
        fake = RunResult(
            argv=["age", "--version"],
            returncode=0,
            stdout="v1.1.1\n",
            stderr="",
            duration_s=0.01,
            timed_out=False,
        )
        with mock.patch("shim_sham_poo.age.run_command", return_value=fake) as m:
            res = run_age(["--version"], timeout_s=10.0, cwd="/tmp")
        self.assertEqual(res.returncode, 0)
        m.assert_called_once_with(["age", "--version"], timeout_s=10.0, cwd="/tmp")


if __name__ == "__main__":
    unittest.main()
