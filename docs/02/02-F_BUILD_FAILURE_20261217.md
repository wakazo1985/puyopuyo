# 02-F FFmpeg dependency failure

run 49844804021 / job 153587751256 / commit 639667da5d27945d33d9c2ac79e3b18ee84917f6. Build failed before unit/browser tests: spawnSync ffmpeg ENOENT. Runner dependency installation was omitted. Corrected with Ubuntu package installation before build, command/path/version/buildconf/SHA256 verification. 01 n7.1.4 remains reference source; distribution binary version may differ, actual version recorded. No runtime library change, no extra paid service. References https://packages.ubuntu.com/noble/video/ffmpeg and https://ffmpeg.org/download.html .

```
2026-12-16T16:21:22.5726672Z <ref *1> Error: spawnSync ffmpeg ENOENT
2026-12-16T16:21:22.5728638Z     at call (file:///home/runner/work/puyopuyo/puyopuyo/scripts/produce-se.mjs:5:24)
2026-12-16T16:21:22.5729375Z     at produceSE (file:///home/runner/work/puyopuyo/puyopuyo/scripts/produce-se.mjs:13:3)
2026-12-16T16:21:22.5730827Z   syscall: 'spawnSync ffmpeg',
2026-12-16T16:21:22.5731083Z   path: 'ffmpeg',
2026-12-16T16:21:22.5751507Z ##[error]Process completed with exit code 1.
```
