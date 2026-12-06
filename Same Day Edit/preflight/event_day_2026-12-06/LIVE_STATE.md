# LIVE STATE (auto, Sun 06 Dec 2026 16:28:03)

Read CLAUDE_RESUME_HERE.md first. This file is regenerated every 10 min.

## sde status
```json
{"job": "w252f-sde-2026-12-06", "mode": "post_awards_recap", "media": 106, "edl_s": 160.07, "valid": true, "rendered": ["S01", "S02", "S03", "S04", "S05", "S06"], "locked": [], "alerts": ["DIRECTOR: confirmed team T01 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T01 (never substitute another team).", "DIRECTOR: confirmed team T02 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T02 (never substitute another team).", "DIRECTOR: confirmed team T03 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T03 (never substitute another team).", "DIRECTOR: confirmed team T04 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T04 (never substitute another team)."], "free_gb": 6.1, "timings": {"stage_assets_s": 0.04, "ingest_runs_s": [39.17, 11.66, 11.05, 10.44, 44.91, 38.88, 36.88, 9.9, 10.11, 28.72, 50.93, 30.75, 19.97, 35.83, 20.1, 26.72, 17.29, 16.34, 185.61, 24.82, 126.77, 8.75, 9.27, 48.56, 9.73, 11.11], "analyze_runs_s": [16.01, 0.0, 42.14, 93.71, 120.29, 35.73, 0.01, 0.01, 22.08, 31.51, 45.92, 62.42, 63.01, 81.76, 0.01, 0.01, 75.43, 17.27, 14.39, 0.04, 0.03, 15.57, 0.03, 1.91], "section_render_s": {"S01_v1": 5.18, "S06_v1": 10.83, "S01_v2": 6.25, "S01_v3": 20.53, "S02_v1": 20.46, "S03_v1": 5.71, "S05_v1": 58.43, "S06_v2": 26.67, "S02_v2": 12.89, "S03_v2": 12.47, "S05_v2": 98.7, "S06_v3": 92.81, "S06_v4": 98.59, "S04_v1": 6.84, "S05_v3": 55.08, "S04_v2": 12.99, "S05_v4": 59.61, "S06_v5": 27.83, "S05_v5": 55.89, "S01_v4": 13.74, "S05_v6": 64.04, "S02_v3": 6.42, "S03_v3": 4.41, "S05_v7": 42.09, "S06_v6": 22.6, "S03_v4": 5.98}, "assemble_s": [20.08, 8.6, 8.04, 7.02, 5.95], "auto_qa_s": [112.56, 93.1, 83.08, 67.54, 46.91]}}
```
## Sections (EDL)
```
status needs_director_approval_short total_s 160.07
S01 18.9 s 5 items
S02 24.53 s 8 items
S03 28.23 s 8 items
S05 72.9 s 21 items
S06 15.5 s 2 items
```
## Processes
- sde_run.py watch: running
- camera_pull_loop: running
- compress_originals: running
- claude_wake: NOT running
- caffeinate: running

## Storage
- free: 5 GB
- compressed clips: 22
- V1 backlog uploads: 12/19

## Last watcher lines
```
16:12:55 checkpoint {"checkpoint": "checkpoints/state_20261206_161255_cycle.zip", "bytes": 109658}
16:18:04 not sent to Gemini (no external-analysis permission): manual review {"n": 1}
16:18:04 checkpoint {"checkpoint": "checkpoints/state_20261206_161804_cycle.zip", "bytes": 109663}
16:23:50 ingested {"media_id": "45103bf76476c058", "kind": "photo", "status": "ok", "role": null, "orient": "landscape", "hdr": false}
16:23:50 not sent to Gemini (no external-analysis permission): manual review {"n": 1}
16:23:52 gemini ok {"model": "gemini-2.5-flash", "s": 1.6, "windows": 1}
16:23:59 section rendered {"id": "S03", "frames": 847, "version": 4}
16:23:59 checkpoint {"checkpoint": "checkpoints/state_20261206_162359_cycle.zip", "bytes": 111303}
```
