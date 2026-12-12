import sys
import unittest

from shim_sham_poo.git import run_git


class TestGit(unittest.TestCase):
    def test_run_git_custom_executable(self) -> None:
        res = run_git(["-c", "print('git-ok')"], executable=sys.executable)
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "git-ok")


if __name__ == "__main__":
    unittest.main()
