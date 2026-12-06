# LIVE STATE (auto, Sun 06 Dec 2026 15:51:27)

Read CLAUDE_RESUME_HERE.md first. This file is regenerated every 10 min.

## sde status
```json
{"job": "w252f-sde-2026-12-06", "mode": "post_awards_recap", "media": 85, "edl_s": 213.27, "valid": true, "rendered": ["S01", "S02", "S03", "S04", "S05", "S06"], "locked": [], "alerts": ["DIRECTOR: confirmed team T01 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T01 (never substitute another team).", "DIRECTOR: confirmed team T02 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T02 (never substitute another team).", "DIRECTOR: confirmed team T03 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T03 (never substitute another team).", "DIRECTOR: confirmed team T04 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T04 (never substitute another team)."], "free_gb": 7.9, "timings": {"stage_assets_s": 0.04, "ingest_runs_s": [39.17, 11.66, 11.05, 10.44, 44.91, 38.88, 36.88, 9.9, 10.11, 28.72, 50.93, 30.75, 19.97, 35.83, 20.1, 26.72, 17.29, 16.34, 185.61, 24.82], "analyze_runs_s": [16.01, 0.0, 42.14, 93.71, 120.29, 35.73, 0.01, 0.01, 22.08, 31.51, 45.92, 62.42, 63.01, 81.76, 0.01, 0.01, 75.43, 17.27], "section_render_s": {"S01_v1": 5.18, "S06_v1": 10.83, "S01_v2": 6.25, "S01_v3": 20.53, "S02_v1": 20.46, "S03_v1": 5.71, "S05_v1": 58.43, "S06_v2": 26.67, "S02_v2": 12.89, "S03_v2": 12.47, "S05_v2": 98.7, "S06_v3": 92.81, "S06_v4": 98.59, "S04_v1": 6.84, "S05_v3": 55.08}, "assemble_s": [20.08], "auto_qa_s": [112.56]}}
```
## Sections (EDL)
```
status ok total_s 213.27
S01 18.9 s 4 items
S02 24.53 s 8 items
S03 28.23 s 9 items
S04 49.3 s 2 items
S05 72.9 s 21 items
S06 19.4 s 3 items
```
## Processes
- sde_run.py watch: running
- camera_pull_loop: running
- compress_originals: running
- claude_wake: running
- caffeinate: running

## Storage
- free: 7 GB
- compressed clips: 20
- V1 backlog uploads: 7/19

## Last watcher lines
```
15:48:51 gemini ok {"model": "gemini-2.5-flash", "s": 1.6, "windows": 1}
15:48:53 gemini ok {"model": "gemini-2.5-flash", "s": 1.3, "windows": 1}
15:48:54 gemini ok {"model": "gemini-3.1-flash-lite", "s": 3.1, "windows": 2}
15:49:03 gemini ok {"model": "gemini-2.5-flash", "s": 5.9, "windows": 6}
15:49:03 gemini ok {"model": "gemini-2.5-flash", "s": 6.2, "windows": 5}
15:49:10 section rendered {"id": "S04", "frames": 1479, "version": 1}
15:50:05 section rendered {"id": "S05", "frames": 2187, "version": 3}
15:50:05 checkpoint {"checkpoint": "checkpoints/state_20261206_155005_cycle.zip", "bytes": 91316}
```
