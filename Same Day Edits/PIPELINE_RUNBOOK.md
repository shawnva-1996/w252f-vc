# SDE / NDE pipeline runbook

All tools are in [`../Same Day Edit/engine/`](../Same%20Day%20Edit/engine/). Use the job's Python venv
(`~/SDE/venv/bin/python`: numpy, OpenCV, Pillow, pillow-heif). Footage and audio stay **outside** this public repo.

## Folders on the Mac

| Path | What | Rule |
|---|---|---|
| `~/SDE/job` | Live SDE engine job: `manifest.json`, `originals/`, reviews, the screened master | Read-only for NDE work |
| `~/SDE/private/nde` | Song audio, measurements, lyrics, QC images | Never committed |
| `~/SDE/nde_assets/muse` | Muse 3D and AI assets (M07–M12, G01–G12) | Downloaded from the Drive asset folder |
| `~/SDE/nde_job` | NDE work folder: timeline JSON, temp segments, QA cache, logs | Delete only exact session files |

## Order of work

1. **Pull the repo; read the handoff.** Check memory (`memory_pressure`, ≥ 40% free) and disk (≥ 10 GB reserve).
2. **Song.** Measure it with `tools/music_analyze.py` (BPM, beats, sections). Optionally run a Gemini listen
   (`tools/music_listen_gemini.py`), rotating models per `AGENTS.md`. Write a cut list:
   - **default:** one segment, the original flow (`music_maps/d2_cutlist_v2_original.json`);
   - an edited version only with the owner's OK (`tools/build_d2_edit_audio.py`, `d2_cutlist_v1.json`).

   The cut list also defines each team block (from its sung call to the next call) and any shared-chorus interlude.
3. **Timeline.** Shots live in `tools/nde_d2.py` (`build_timeline`), in event order and lyric-matched. Fair
   performance windows come from the review sheet (`job/review/fair_s04.csv`).
   - `~/SDE/venv/bin/python tools/nde_d2.py edl` writes `~/SDE/nde_job/nde_d2_edl_v1.json` and prints the timeline
     with frames per block.
4. **Shot QC (no pans, no broken frames).**
   - `tools/nde_shot_qc.py solve` measures every footage shot. The first run decodes each clip once from frame 0
     (about 20 minutes for 60 clips; cached in `~/SDE/nde_job/qa/cache`).
   - It replaces every failing shot with the nearest steady, clean window or a listed alternative (`ALT`), never
     reusing a window, skipping `BAN` entries.
   - It writes `music_maps/nde_d2_shot_overrides.json`, which `nde_d2.py` applies.
   - `tools/nde_shot_qc.py report` must then say **flagged 0**.
   - Make a contact sheet of every replacement and check it by eye. Add bad picks to `BAN` and re-solve.
5. **30-second test** of the hardest section:
   `nde_d2.py render --from <s> --to <s> --out test.mp4`. Send a 720p copy to the owner.
6. **Master**, always under the watchdog:

   ```
   (nice -n 10 ~/SDE/venv/bin/python tools/nde_d2.py render --out ~/SDE/nde_job/MASTER.mp4 & p=$!; \
    tools/watchdog.sh $p 25; wait $p)
   ```

   The renderer draws text with PIL and pipes it to ffmpeg as an RGBA layer. It renders segments with identical
   encoder settings, joins them by stream copy, mixes the audio (live-sound lifts, two-pass loudnorm to −16 LUFS)
   and muxes.
7. **QA** (all must pass; see the standard §7):

   ```
   ffmpeg -v error -i MASTER.mp4 -f null -          # 0 lines
   ffprobe ... nb_read_frames / duration             # frames = timeline total
   ffmpeg -i MASTER.mp4 -af ebur128=peak=true -f null -   # I = -16.0 LUFS
   ~/SDE/venv/bin/python tools/block_scan.py MASTER.mp4 ~/SDE/nde_job/nde_d2_edl_v1.json 1.32   # groups 0
   ffmpeg -i MASTER.mp4 -vf "fps=1/3,scale=320:180,tile=10x10" -frames:v 1 sheet.jpg            # look at it
   ```

8. **Deliver**: the master and a 720p phone copy (CRF 24, `-g 30`) to the owner's folder by path, then verify the
   remote size and hash (`rclone lsjson --hash`). Commit tools, maps, the timeline JSON and an updated handoff.

## Measured on the approved v5 (MacBook Air M4, 16 GB)

| Step | Time | Notes |
|---|---|---|
| 33 s test render | 41 s | 6 threads |
| Full 4:58 master | about 9 min | 4 threads, nice 10, under the watchdog; memory stayed at about 77% free |
| Shot QC first measure | about 20 min | 60 clips decoded once; later runs use the cache (seconds) |
| 720p phone copy | about 1.5 min | |
| OneDrive upload | about 1.5 min | about 5 MB/s for 500 MB |
| Master size | 386 MB | about 10 Mbps; phone copy 115 MB |
| Peak extra disk | about 1.2 GB | segments + master + copy |
| Paid credits | 0 | free and open-source tools only |

## Tool reference

| Tool | Purpose |
|---|---|
| `tools/nde_d2.py` | Timeline, text layer (lyrics, stickers, WINNER), grade, segment render, audio mix |
| `tools/nde_shot_qc.py` | Pan and broken-frame measurement; `report`, `fixes`, `solve` |
| `tools/block_scan.py` | Broken-frame scan of a finished master, mapped to timeline shots |
| `tools/glitch_scan.py` | Temporal-spike scan (supplementary; grain hides spikes, so `block_scan.py` is the gate) |
| `tools/watchdog.sh` | Stops a job and its children below a free-memory floor (default 25%) |
| `tools/music_analyze.py` | Local beat, BPM and section analysis |
| `tools/build_d2_edit_audio.py` | Beat-snapped audio edits (only with the owner's OK) |
| `sde/render.py` | Engine: `video_filter` (HDR tone map through `hdrlut`), photo cards, M06 photo-wall tracking |
