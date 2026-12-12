import sys
import unittest

from shim_sham_poo.gh import run_gh


class TestGh(unittest.TestCase):
    def test_run_gh_custom_executable(self) -> None:
        res = run_gh(["-c", "print('gh-ok')"], executable=sys.executable)
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "gh-ok")


if __name__ == "__main__":
    unittest.main()
