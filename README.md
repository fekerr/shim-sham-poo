# shim-sham-poo

Bounded Python wrappers for model-requested executables (zero naked tools).

## Modules

- `shim_sham_poo.runner`: `run_command(argv, timeout_s=30.0)` with process-group
  cleanup on timeout.
- `shim_sham_poo.cron` (`sSP.cron`): `run_periodic(...)` and
  `python3 -m shim_sham_poo.cron --interval 300 --max-runs 3 -- <cmd>`.
- `shim_sham_poo.pwsh`: `run_pwsh(command, timeout_s=15.0)` using `pwsh.exe
  -NoProfile -NonInteractive -Command`.
- `shim_sham_poo.media`: `run_v4l2_ctl(...)` and `run_ffmpeg(...)` (`-nostdin`).
- `shim_sham_poo.mcp_peek`: `summarize_mesh_status(payload)` and
  `python3 -m shim_sham_poo.mcp_peek`.
- `shim_sham_poo.gh`: `run_gh(args, timeout_s=20.0)`.
- `shim_sham_poo.git`: `run_git(args, repo=..., timeout_s=20.0)`.
- `shim_sham_poo.rclone`: `run_rclone(args, timeout_s=60.0)`.
- `shim_sham_poo.usbipd`: `run_usbipd(args, timeout_s=15.0)`.

## Tests

```bash
python3 -m unittest discover -s tests -t . -v
```
