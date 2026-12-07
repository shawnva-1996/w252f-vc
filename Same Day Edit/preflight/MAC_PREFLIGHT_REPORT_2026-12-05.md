# Actual-host preflight report: MacBook Air M4 (16 GB), 5 Dec 2026, 21:10–22:30 SGT

Branch `planning/sde-2026-12-06`.
- Every number below was **measured on the event MacBook** unless marked "cloud".
- Synthetic, placeholder and rehearsal media only. No attendee media was used or uploaded.
- Evidence files: [../engine/results/mac_m4_2026-12-05/](../engine/results/mac_m4_2026-12-05/).
- Commands for the day: [EVENT_DAY_MAC_RUNBOOK.md](EVENT_DAY_MAC_RUNBOOK.md).

## 1. MacBook optimisation

| Item | Before | After / state |
|---|---|---|
| Free disk | **7.3 GiB** | **16.6 GiB** after the owner-approved cache cleanup, about 13 GiB at the end of tonight's work |
| Cleaned (owner-approved, all regenerable) | Codex cache 2.0 GB, Codex runtimes 1.2 GB, VS Code updater 1.0 GB, Claude Desktop updater 0.7 GB, npm 1.5 GB, pip 0.2 GB, Firefox web cache 1.0 GB, old Claude scratch 0.56 GB (media kept) | About 8.7 GB freed |
| Not touched | Downloads (50 GB), project assets, credentials, app data, other projects | — |
| Optional (needs admin password) | iOS Simulator caches 3.5 GB. Xcode is not installed. | `sudo rm -rf /Library/Developer/CoreSimulator/Caches`. The 8.5 GB simulator runtime is left alone: removing it safely needs Xcode's `simctl` |
| RAM | 16 GB, 43–44 % free, 6.3 GB of 8 GB swap used | Quit Safari (86 % CPU tonight), Firefox, ChatGPT/Codex and VS Code before the event |
| Power and sleep | 100 %, charged, low-power off | Mains power plus `caffeinate -dimsu` on the day |

**Storage verdict:** 13 GiB internal is **below** the 15 GB reserve once the day's media is added. A day of 4K phone and camera
originals is expected to need 15–25 GB, so **the job folder must go on the external SSD**. The SSD benchmark is pending: it
was not connected tonight.

## 2. Engine on the actual Mac

| Check | Result |
|---|---|
| `doctor` | ready. Encoder `h264_videotoolbox` measured at **109 fps** for a 1080p encode. 10 cores, Python 3.14.7, ffmpeg 9.0.1 (Homebrew: no zscale, no drawtext), OpenCV 5.1 |
| Tests | preflight core 22/22; `tests/test_scenarios.py` 7/7; new `tests/test_safety.py` 20/20 |
| Legacy `preflight/assembly_smoke.py` | Fails here: it needs ffmpeg drawtext. It is not on the event path; the full rehearsal assembly covers it |

## 3. Mixed and uncontrolled formats, measured

Test clips came from `tools/hdr_selftest.py`: phone-style HEVC Main10 HDR files carrying proper BT.2020 HLG/PQ tags and a
rotation matrix. Originals are kept; only proxies and selected trims are transcoded.

| Clip | Probe + decode test | Gemini proxy (480p) | Normalise to 1080p30 SDR | Quality vs SDR reference |
|---|---|---|---|---|
| 4K60 HLG HEVC 10-bit, portrait rotation, 4 s | — | 1.0 s | 1.84 s (2.2x real time) | 29.2 dB PSNR, correct portrait-on-blur |
| 4K30 PQ HEVC 10-bit, 4 s | — | 0.6 s | 1.35 s (3.0x) | 27.6 dB |
| 1080p VFR H.264 | — | 0.3 s | 0.94 s (4.3x), constant 30 fps out | — |
| 4K60 HLG HEVC, **30 s**, 163 MB | 0.99 s | **5.6 s** (8.6 s before hardware decode) | 4 s trim: 1.5 s (hardware decode) / 2.2 s (software) | — |

HDR tone mapping is now a generated 3D LUT ([../engine/sde/hdrlut.py](../engine/sde/hdrlut.py)), so no zscale is needed:
- It decodes to display light with 203 cd/m² reference white and a max-RGB highlight shoulder.
- It converts BT.2020 to BT.709 with a soft gamut clip.
- It drops the frame rate and downscales before the LUT.

The previous fallback only changed the matrix, which left HDR footage flat and washed out. A real phone HDR sample still
needs an eye check once the sample upload arrives.

## 4. Actual-Mac rehearsal (`rehearsal/run_rehearsal.py`, synthetic media)

The run used 67 files: 2 × 4K HEVC, 60 fps, HLG 10-bit, a rotated vertical clip, EXIF-rotated photos, 1 corrupt file and
1 duplicate. It also simulated a dead Drive folder, Gemini down (manual review), a lock, a crash and resume on a second
machine, and 10 late clips.

| Step | Mac M4 | Cloud reference (4 vCPU, libx264) |
|---|---|---|
| Ingest of 55 files, first round | 6.5 s | 20 s |
| Render all 6 sections from scratch | **70.7 s** | 3 min 38 s |
| Resume on the second "machine" (56 files hash-checked) | 0.9 s | 1 s |
| **Fast lane: 10 late clips → QA-passed master** | **1 min 59 s** (ingest 3.0, compile 0.1, render 3 changed sections 54.0, assemble 10.8 + QA 50.6) | 3 min 32 s |
| Master | 236.8 s, QA pass: A/V gap 0.009 s, −16.3 LUFS, 0 freezes, 0 decode errors | — |

The first Mac run **failed QA** with an A/V gap of 0.06 s. AAC frame padding in ffmpeg 9 left the audio running past the
video. It is fixed with `-shortest` in the final mux and passed on the rerun.

## 5. Gemini (eyes and ears)

- 7 keys loaded from the owner's local pool into `~/SDE/private/gemini.env` (mode 600). They are never printed or committed.
- 11–13 models answer; this varies with demand.
- First real run, standard mode, 10 synthetic clips: **283 s**. Model discovery probed serially (2 min 18 s), and one clip
  hit two 60 s timeouts.
- **Fixed:** probes now run in parallel with a 20 s timeout. The fast lane reuses the model list for up to 6 h, fastest model first.
  - Cold start, fast lane: **10 clips in 48 s**, all validated.
  - Back-to-back rerun: per-minute 429s on keys 0–1 and 503 "high demand" on 3 models. Rotation recovered, and 9 of 10
    clips finished within the 90 s budget. The 10th falls back to manual review as designed.
- **Permission gate (new):** footage is uploaded only with a recorded organiser authorisation
  (`--external-analysis-authorized-by`) or a per-file `external_analysis_permission=yes` tag.
  - Unknown permission means no upload: the clip gets manual review windows instead.
  - Private or no-permission files are never sent.
  - Covered by tests.

## 6. Media ingestion

- **Event Drive folder:** reachable without a sign-in (shared as anyone-with-link). PHOTOS and VIDEOS are listed and both are
  empty tonight. Sharing was not changed.
- **Muse assets via Drive:** 8 files, 23 MB, staged in 13.5–15 s, all hashes OK. They are also cached locally in
  `~/SDE/cache/assets`.
- **Separate sample-ingest job:** `~/SDE/ingest_test` (Drive plus `~/SDE/incoming_camera_test`) is ready. The event job is
  created with `--exclude-from ~/SDE/ingest_test`, so tonight's samples can never enter the master (by sha256 and source
  reference; tested). Any file named PLACEHOLDER or SYNTHETIC is always treated as synthetic.
- **Not yet tested:**
  - the phone-to-Drive path with real samples (none uploaded yet);
  - a large Drive file (>100 MB, virus-scan page);
  - the camera-to-Mac cable or SD path;
  - the external SSD.

## 7. Graphics-first preview (deliverable)

`preview/build_preview.py` builds the full film from neutral, labelled placeholder slates in programme order, then runs the
engine's own path: ingest, compile, render, assemble and QA.

| Measure | Result |
|---|---|
| Length | **4:11 (251.0 s)**, nominal 4:15 |
| Sections | S01 20 s · S02 35 s · S03 48 s · S04 55 s (5 teams × equal blocks with 3D cards, then the awarding slot) · S05 44.3 s · S06 48.7 s |
| QA | pass, −16.1 LUFS |
| Build time | 3 min 50 s end to end |

Real assets used:
- Muse M01–M06, including the M05 gallery and M06 photo wall with tracked slots;
- **3D extruded titles** (opening, closing, 5 team cards; 7 titles in 5 min 13 s, cached in `~/SDE/cache/titles`);
- M02 transitions and M03 bursts (now only on festive moments);
- the music bed, mix and ending.

The music is a **stand-in** (the earlier teaser score) until the director chooses a take and a lawful export exists.

The preview exposed three editorial defects, now fixed in the engine:
1. Praise & worship, the Word and candlelight had no observation category, so they scored as "other" and were dropped. There is now a `worship_candlelight` category routed to S05 (prompt version `obs-v3`).
2. Confetti bursts could land on worship. Bursts are now limited to festive categories.
3. The five equal team blocks squeezed the awarding out of S04. Up to 12 s is now reserved for human-flagged `essential` shots, taken equally from the teams.

## 8. Safety and code-audit items from FINAL_MAC_PREFLIGHT

| Item | Status |
|---|---|
| Permission defaulted to True | Fixed. Unknown permission means REVIEW, unless an organiser authorisation is recorded with a name. An explicit "no" is a hard reject the director cannot override |
| Gemini upload without permission | Fixed (section 5) |
| `winner_verified` not applied from tags | Fixed. It applies only when `verified_by` holds a name; file names never verify a winner |
| Rehearsal read the live event folder | Removed. `init --synthetic-ok` refuses a live Drive folder |
| Concurrent writers (watch + manual commands) | Job write lock. `watch` takes it per cycle; approve, lock and assemble wait |
| Checkpoints | `checkpoint --with-sections` includes the rendered sections (unchanged, verified in the rehearsal resume) |

## 9. Remaining blockers (owner / committee)

1. **Soundtrack.** Six full-length takes exist on Suno, but there is no local export (paid download credits required) and the screening rights are unconfirmed. Without an approved local file, the master uses natural sound only.
2. **Organiser authorisation, by name:** (a) for editing the event footage; (b) for sending footage to Gemini. Without (b), analysis is manual. That works, but it is slower.
3. **Teams.** T04's name is unconfirmed; its card reads "ENTRY 4". The order and labels of W2, Group Hope, Group Faith and N4 need director confirmation.
4. **Samples.** Upload a phone sample (one 4K/HDR clip plus photos) to PHOTOS/VIDEOS for the real Drive test and the HDR eye check. Test a camera by cable or SD reader.
5. **External SSD.** Plug it in for the benchmark. Internal free space is below the reserve once footage arrives.
6. **Director decisions** on the preview: title wording ("PASKONG PINOY REMIX"), the cold open (venue shots before the title), the closing message, the team-card style and the M03 bursts.
7. **Venue and AV.** Screening slot after the closing prayer (about 16:20), confirmed with the event IC; AV playback test; director available 16:07–16:13 for the full playback.

Nothing paid was spent. No Drive sharing changed. No attendee media was used.
