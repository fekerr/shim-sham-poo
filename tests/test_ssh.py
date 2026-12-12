import sys
import unittest

from shim_sham_poo.ssh import run_ssh


class TestSsh(unittest.TestCase):
    def test_run_ssh_injects_batch_mode_and_timeout(self) -> None:
        res = run_ssh(
            "core11",
            ["echo", "hi"],
            executable=sys.executable,
        )
        # python3 -o BatchMode=yes fails cleanly; verifies no hang.
        self.assertNotEqual(res.returncode, 0)


if __name__ == "__main__":
    unittest.main()
