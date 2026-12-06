# LIVE STATE (auto, Sun 06 Dec 2026 14:51:12)

Read CLAUDE_RESUME_HERE.md first. This file is regenerated every 10 min.

## sde status
```json
{"job": "w252f-sde-2026-12-06", "mode": "post_awards_recap", "media": 56, "edl_s": 151.8, "valid": true, "rendered": ["S01", "S02", "S03", "S05", "S06"], "locked": [], "alerts": ["DIRECTOR: confirmed team T01 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T01 (never substitute another team).", "DIRECTOR: confirmed team T02 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T02 (never substitute another team).", "DIRECTOR: confirmed team T03 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T03 (never substitute another team).", "DIRECTOR: confirmed team T04 has no usable verified performance footage; decide: delay, shorten S04, or approve a truthful photo of T04 (never substitute another team)."], "free_gb": 10.8, "timings": {"stage_assets_s": 0.04, "ingest_runs_s": [39.17, 11.66, 11.05, 10.44, 44.91, 38.88, 36.88, 9.9, 10.11, 28.72, 50.93, 30.75, 19.97, 35.83, 20.1, 26.72, 17.29], "analyze_runs_s": [16.01, 0.0, 42.14, 93.71, 120.29, 35.73, 0.01, 0.01, 22.08, 31.51, 45.92, 62.42, 63.01, 81.76, 0.01], "section_render_s": {"S01_v1": 5.18, "S06_v1": 10.83, "S01_v2": 6.25, "S01_v3": 20.53, "S02_v1": 20.46, "S03_v1": 5.71, "S05_v1": 58.43, "S06_v2": 26.67}}}
```
## Sections (EDL)
```
status needs_director_approval_short total_s 151.8
S01 18.9 s 4 items
S02 24.53 s 8 items
S03 19.97 s 4 items
S05 72.9 s 21 items
S06 15.5 s 2 items
```
## Processes
- sde_run.py watch: running
- camera_pull_loop: running
- compress_originals: running
- claude_wake: running
- caffeinate: running

## Storage
- free: 10 GB
- compressed clips: 16
- V1 backlog uploads: 5/19

## Last watcher lines
```
14:40:51 duplicate {"media_id": "f5c05328091cf045", "name": "V1_C0313.MP4"}
14:41:49 gemini error {"model": "gemini-4-hydrogen", "status": 503, "detail": "{\"code\": 503, \"message\": \"This model is currently experiencing high demand. Spikes in demand are usu"}
14:42:12 gemini ok {"model": "gemini-2.5-flash", "s": 23.7, "windows": 1}
14:42:13 checkpoint {"checkpoint": "checkpoints/state_20261206_144212_cycle.zip", "bytes": 64325}
14:47:27 duplicate {"media_id": "0948b95a79cfd81e", "name": "V1_C0315.MP4"}
14:47:30 duplicate {"media_id": "db78739ae3380c87", "name": "V1_C0316.MP4"}
14:47:30 not sent to Gemini (no external-analysis permission): manual review {"n": 1}
14:47:30 checkpoint {"checkpoint": "checkpoints/state_20261206_144730_cycle.zip", "bytes": 64932}
```
