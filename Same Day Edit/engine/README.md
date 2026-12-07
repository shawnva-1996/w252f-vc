# SDE engine — Paskong Pinoy Remix, Sun 6 Dec 2026

Standalone Python + FFmpeg (+ optional Gemini) same-day edit engine. **No Claude needed on the day.**
Every command prints one short JSON line. Logs: `<work>/log.txt`. State is plain JSON in `<work>/`.

Needs: Python 3.10+, `pip install numpy pillow opencv-python-headless`, ffmpeg/ffprobe 6+.
Optional: `GEMINI_API_KEYS` env (comma-separated, never commit), Node + Chrome for 3D titles.

**Event day on the MacBook (6 Dec, screening ~16:20, cutoff 16:02, internal deadline 16:15):** follow
[../preflight/EVENT_DAY_MAC_RUNBOOK.md](../preflight/EVENT_DAY_MAC_RUNBOOK.md). Measured Mac numbers:
[../preflight/MAC_PREFLIGHT_REPORT_2026-12-05.md](../preflight/MAC_PREFLIGHT_REPORT_2026-12-05.md).
New on 5 Dec: `init --local-edit-authorized-by / --external-analysis-authorized-by` (unknown permission never uploads to
Gemini), `init --exclude-from <sample job>`, `consent` command, job write lock, HDR LUT tone map (no zscale needed),
`preview/build_preview.py` (graphics-first placeholder master), `tests/test_safety.py`.
**Song-led music (C2, 5 Dec 23:00):** `sde music --map music_maps/c2_iisang_pasko.json --version full|standard
[--file <authorised export> --approve --by <name> --rights-note <licence>]`. The picture follows the song map: section
lengths, team cards, bursts, the hero group photo and the closing title all land on measured cues. A short section loses
whole bars and keeps the end of its music. The closing title holds on a seamless ping-pong. See
[../SDE_C2_CUE_SHEET.md](../SDE_C2_CUE_SHEET.md). Tools: `tools/music_analyze.py`, `tools/music_listen_gemini.py`,
`tools/build_music_map_c2.py`, `tools/ssd_prepare.py`. Tests: `tests/test_song_mode.py`.

Private files stay OUT of this repo: `roster.json` (crew names -> V1-V4/P1-P3), `tags.csv`
(team ids, essential shots, winner flags), `teams.json`, music file, all event media.

## 0. Night before (Mac, ~30 min)

```bash
cd "Same Day Edit/engine"
python3 sde_run.py doctor --work ~/SDE/job          # encoder test, disk (>=10-15 GB free), tools
python3 sde_run.py init --work ~/SDE/job \
  --drive-folder 1IsiMbLofDYOiSCPv5ChVlF25DsPzY3kR \
  --drive-sync "<Drive for Desktop path to the event folder>" \
  --camera /Volumes/<SD card or incoming folder> \
  --state-dir "<Drive for Desktop path>/W252F SDE 2026-12-06 private job state" \
  --camera-backup "<Drive for Desktop path>/W252F SDE camera backup" \
  --roster ~/SDE/private/roster.json --tags ~/SDE/private/tags.csv
python3 sde_run.py stage-assets --work ~/SDE/job     # M01-M06 from Drive, hash-checked
python3 sde_run.py titles --work ~/SDE/job            # 3D opening/closing + team cards (add --no-3d if Chrome fails)
python3 sde_run.py music --work ~/SDE/job --file ~/SDE/private/<approved track>.wav --approve --rights-note "<licence>"
```

## 1. During the event (repeat every 10-20 min, or leave `watch` running)

```bash
python3 sde_run.py cycle --work ~/SDE/job            # ingest -> analyse -> compile -> render changed sections -> checkpoint
python3 sde_run.py watch --work ~/SDE/job --interval 300   # same, in a loop
python3 sde_run.py status --work ~/SDE/job
```

Director review (works with or without Gemini):

```bash
python3 sde_run.py select --work ~/SDE/job --contact # writes review/review_sheet.csv + review/contact_sheet.jpg
# open review_sheet.csv in Numbers/Excel: type approve or reject in the decision column, save as CSV, then
python3 sde_run.py approve --work ~/SDE/job --csv ~/SDE/job/review/review_sheet.csv
python3 sde_run.py approve --work ~/SDE/job --bulk-section S02 --min-score 80   # quick bulk
python3 sde_run.py lock --work ~/SDE/job S01,S02,S03  # finished sections never change again
```

## 2. Fast lane (after the last essential moment, target <= 20 min to screen)

```bash
python3 sde_run.py ingest  --work ~/SDE/job --settle 2
python3 sde_run.py analyze --work ~/SDE/job --fast --budget-s 120    # or --offline if Gemini is down
python3 sde_run.py compile --work ~/SDE/job
python3 sde_run.py render  --work ~/SDE/job                          # only changed sections
python3 sde_run.py assemble --work ~/SDE/job --backup-dir /Volumes/<USB>  # master + QA + backup copy
```

Master: `<work>/out/<job>_<mode>_<time>.mp4` (1080p30 CFR, H.264, SDR Rec.709, AAC 48 kHz, -16 LUFS).
Exit code 5 from `assemble` = QA failed: read `qa/<master>_qa.json`, play the previous master instead.

## 3. Fallbacks

| Failure | Do this |
|---|---|
| Gemini down / quota | `analyze --offline`; everything becomes 4 s review windows; approve by CSV |
| Claude unavailable | Nothing changes: the engine never calls Claude |
| Drive folder dead | Cable/SD into the `--camera` folder; ingest keeps going |
| Mac dies | Second machine: `resume --work ~/SDE/job2 --state "<state dir>/state_latest.zip" --state-dir "<state dir>" --camera-backup "<backup dir>" --sections-dir "<state dir>/sections" --assets-from <assets> --takeover` then `compile`, `render` |
| Team missing footage | Compiler alerts; director decides delay / shorten / truthful photo. Never substitute a team |
| No approved music | Master uses natural sound only (no unapproved bed) |
| Under 3:30 | Compiler alert; shortens instead of padding |

`--mode pre_awards` on `init` gives the 75-90 s pre-awards cut with no winners.

## Rehearsal (synthetic media, no attendee media)

```bash
python3 rehearsal/run_rehearsal.py --root /tmp/sde_reh --music <stand-in.wav> --titles <dir with opening.mov, closing.mov>
```
Writes `rehearsal_report.json` with timings for every step.
