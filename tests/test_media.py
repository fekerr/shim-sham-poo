import sys
import unittest

from shim_sham_poo.media import run_ffmpeg, run_v4l2_ctl


class TestMedia(unittest.TestCase):
    def test_run_v4l2_ctl_uses_custom_executable(self) -> None:
        res = run_v4l2_ctl(
            ["-c", "print('v4l2-ok')"], executable=sys.executable
        )
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "v4l2-ok")

    def test_run_ffmpeg_injects_nostdin(self) -> None:
        res = run_ffmpeg(
            ["-c", "import sys; print(sys.argv[1:])"],
            executable=sys.executable,
        )
        # Note: -nostdin is passed before -c, so python3 -nostdin would fail;
        # verify non-zero exit surfaces cleanly without hanging.
        self.assertNotEqual(res.returncode, 0)


if __name__ == "__main__":
    unittest.main()
