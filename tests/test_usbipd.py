import sys
import unittest

from shim_sham_poo.usbipd import run_usbipd


class TestUsbipd(unittest.TestCase):
    def test_run_usbipd_custom_executable(self) -> None:
        res = run_usbipd(["-c", "print('usbipd-ok')"], executable=sys.executable)
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "usbipd-ok")


if __name__ == "__main__":
    unittest.main()
