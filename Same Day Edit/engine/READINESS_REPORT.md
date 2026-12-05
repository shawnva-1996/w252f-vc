# SDE engine readiness report (5 Dec 2026, Singapore)

Branch `planning/sde-2026-12-06`. Runbook: [README.md](README.md). All numbers below were **measured in the
cloud container** (4 vCPU x86, libx264, ffmpeg 6.1.1) unless marked **MAC: not measured**.

## 1. Previous work recovered
- Preflight pack (policy, timeline, `sde_core` hard gates with a 22-assertion selftest, Gemini schema, smoke test): reused unchanged.
- Muse M01-M06 (8 MP4): downloaded and checked. Frame counts match the manifest; all are 1080p30 and video only.
- Frontier-style 3D type (`video-standard/pipeline/full.html`): reused for the opening and closing titles.
- Muse V2 delivery (calibration CSV, transforms guide): on the branch. Its 52 labels are Muse proposals. The director has not validated them, and the clips are not reachable from here.

## 2. New engineering (`engine/`)
- `doctor`: tests the hardware encoder chain with a real encode (VideoToolbox, then NVENC, then QSV, then libx264). Also checks disk reserve, tools and key count; key values are never printed.
- `ingest` (two channels):
  - Drive: public folder listing, plus a Drive-for-Desktop sync folder.
  - Camera: SD card or cable folder.
  - Handling: completed-file detection, atomic copy, sha256 dedup, ffprobe, rotation and EXIF, an HDR flag, a decode test and corrupt-file quarantine.
  - Roles (V1-V4, P1-P3) from a private roster or file names.
  - An async backup of camera files to Drive.
- `analyze`: Gemini acts as eyes and ears only.
  - It discovers which models answer and rotates across 6 keys.
  - Per-day 429s and 503s are skipped. Each call has a 60 s timeout and there are 4 parallel workers.
  - Results are cached by media hash, model and prompt version.
  - Outputs go through strict enum validation. The prompt never asks Gemini to identify people.
  - `--offline` sends everything to manual review.
- `select` / `approve`: a review CSV plus a contact sheet. Approval works by CSV, by window, by media item or in bulk. Hard rejects cannot be overridden.
- `compile`: the adaptive EDL.
  - Policy: preferred and soft bounds, redistribution, shorten-not-pad, optional sections, equal per-team time in S04, and no footage repeated across sections.
  - Structure: M02 between sections, M03 bursts on peaks, and M05/M06 galleries.
  - Locked sections stay frame-identical, and a pre-awards mode (75-90 s, no winners) is built in.
  - A validator checks the whole EDL.
- `render`: renders per section. Sections whose hash has not changed are skipped.
  - Photo cards and portrait/HDR normalisation.
  - M05/M06 photo slots are tracked over the whole animation, so the baked "PHOTO SLOT" labels never show.
  - 3D title overlays have a 2D fallback.
- `music`: analyses the soundtrack once, then builds a bed from bar-aligned modules with crossfades on bars and the ending aligned to the track end. Nothing is time-stretched. A bed is used only after `--approve`.
- `assemble`: stream-copy join, ducked mix at -16 LUFS / -1.5 dBTP, and a backup copy.
  - QA checks: spec, exact frame count, A/V length, black frames, freezes, loudness, decode errors and placeholder colour. Exit code 5 means QA failed.
- `checkpoint` / `resume --takeover`: a single-writer lock, state zips (no media) on Drive, and a second machine that rebuilds from Drive plus the camera backup, verifying hashes.
- `cycle` / `watch`: unattended loop. `tools/mac_check.sh`: one-command Mac test.

## 3. Tests actually passed
| Test | Result |
|---|---|
| preflight selftest | 22/22 |
| assembly smoke | 360 frames, 12.000 s |
| Drive binary round trip (connector) | sha256 match (32 KB). Large upload not verified |
| Gemini live, 6 keys | 33 real clips in ~60 s (4 workers); gemini-3.6-flash 4.7-13.5 s/clip |
| Compiler scenarios (`tests/test_scenarios.py`) | 7/7: baseline, games sparse, gifts absent, photos only, missing team, all sparse (<3:30 alert), pre-awards 90.0 s with no winners |
| Full rehearsal (`rehearsal/run_rehearsal.py`) | pass (below) |

The rehearsal used 67 synthetic files with every hard case built in:
- 4K HEVC, 60 fps, vertical with rotation, HDR HLG and EXIF-rotated photos;
- 1 corrupt file and 1 duplicate;
- a dead Drive folder and Gemini down;
- manual approval, a lock, a crash, takeover on a second machine, and 10 late clips including an essential one.

The rehearsal found and fixed these bugs: a compile crash when nothing was approved; the second machine not refetching Drive-synced files; QA loudness and black-frame detection reading nothing.

## 4. Rehearsal preview
3:55 master (235.2 s): stream-copy join, -16.3 LUFS, QA pass, 0 placeholder hits. The content is synthetic slates plus the real M01-M06 and titles. The music is a REHEARSAL-ONLY stand-in (the teaser score).

## 5. Measured times (cloud, 4 vCPU, libx264)
| Step | Time |
|---|---|
| Ingest 57 files (first round) | 20 s |
| Render all 6 sections from scratch | 3 min 38 s |
| Resume on second machine (56 files refetched, hash-checked) | 1 s + re-render of changed sections |
| **Fast lane: 10 late clips in -> QA-checked master** | **3 min 32 s** (ingest 9 s, compile 0.1 s, render 3 changed sections 2 min 19 s, assemble 16 s, QA 48 s) |
| 3D titles (opening + closing) | ~5 min, done the night before |

**MAC: not measured.** These still need the Mac: VideoToolbox speed, free disk against the 10-15 GB reserve, Drive-for-Desktop paths, and large uploads.
- `tools/mac_check.sh` measures them in one command, with no Claude needed.
- Expectation, not measured: hardware encoding should be at least as fast as the cloud.

## 6. Remaining blockers (owner / committee)
1. **Soundtrack**: no approved track or rights yet. There are six Suno auditions and no winner. Without approval the master uses natural sound only.
2. **Teams**: confirm the team list in a private `teams.json` and `tags.csv` (who performs, plus essential and winner shots).
3. **Screening mode and cutoff**: post-awards recap (proposed cutoff 16:02, screen 16:30) or pre-awards. Needs committee confirmation.
4. **Mac run**: `tools/mac_check.sh` has not been run on the M4 yet.
5. **Calibration**: Muse's labels are unvalidated and its reference clips can't be reached, so Gemini scoring accuracy has not been measured.
6. Editorial check: the opening title currently plays after a short venue montage (a cold open), not at frame 0. Say if it should open the film instead.

## 7. Event-day commands
See [README.md](README.md). In short:
- Before the event: `doctor`, `init`, `stage-assets`, `titles`, `music --approve`.
- During: `watch` (or `cycle` every 10-20 min), plus `select` / `approve` / `lock`.
- After the last essential moment: `ingest`, `analyze --fast`, `compile`, `render`, `assemble --backup-dir`.

## 8. Readiness
- **Engine: ready in the cloud.** It is tested end to end, including every failure case in the brief, and runs with no Claude and no Gemini.
- **Mac run: done 5 Dec 22:30.** See [../preflight/MAC_PREFLIGHT_REPORT_2026-12-05.md](../preflight/MAC_PREFLIGHT_REPORT_2026-12-05.md):
  fast lane 10 late clips → QA-passed master in **1 min 59 s** on the M4 (cloud 3 min 32 s); full 6-section render 70.7 s;
  graphics-first preview 4:11 QA-pass; live Gemini 10 clips in 48 s (fast lane). Cutoff decided: 16:02 (end of awards),
  internal deadline 16:15, screening ~16:20. Day plan: [../preflight/EVENT_DAY_MAC_RUNBOOK.md](../preflight/EVENT_DAY_MAC_RUNBOOK.md).
- **C2 song-led timeline: done 5 Dec 23:10.** [Cue sheet](../SDE_C2_CUE_SHEET.md):
  - The preview is music-timed: 4:29.4 (full) and 4:16.3 (standard), frame-exact, QA pass.
  - Song mode passes 8/8 tests and safety still passes 20/20.
  - Rendered with no audio, because the only local C2 file is a screen/system-audio recording, which is not an authorised export.
- **Event: not yet ready.** Still needed: an approved soundtrack with a lawful export, organiser authorisations by name,
  T04 name, real phone/camera samples, external SSD, director approval of the preview.
- The 20-minute fast lane fits with large margin on cloud hardware: about 3.5 min machine time, leaving about 16 min for director review and the playback check.
