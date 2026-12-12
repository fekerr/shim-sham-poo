import sys
import unittest

from shim_sham_poo.rclone import run_rclone


class TestRclone(unittest.TestCase):
    def test_run_rclone_custom_executable(self) -> None:
        res = run_rclone(["-c", "print('rclone-ok')"], executable=sys.executable)
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "rclone-ok")


if __name__ == "__main__":
    unittest.main()
