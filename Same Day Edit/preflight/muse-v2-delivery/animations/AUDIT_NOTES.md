# W252F SDE M01–M06 — Independent Audit Notes

**Audit date:** 4 Dec 2026 · **Auditor:** independent verification (probed, never trusted the manifest)
**Scope:** `w252f-sde/` assets + scripts, Drive folder
`1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A`, `timeline.json` v2026-12-04-draft,
`PREFLIGHT_HANDOFF.md`. **Nothing regenerated, nothing spent, nothing pushed to GitHub.**

## Verdict

**All six assets PASS as render-ready finals. No defects found in any final.**
Every spec claim in the old manifest (`SDE_ASSET_MANIFEST.md`) and QC notes (`QC_NOTES.md`)
that I could probe was confirmed; where the old records were silent, this audit establishes
the first measurement (notably: **no hashes were recorded in the old manifest or QC notes at
all** — the SHA-256/MD5 values in `VERIFIED_ASSET_MANIFEST.md` are the baseline from now on).

## What I probed vs what the old manifest claimed

| Claim (old manifest / QC notes) | How I checked | Result |
|---|---|---|
| All files 1920×1080, 30 fps CFR, H.264 yuv420p, video-only | ffprobe on all 9 videos (stream list, r_frame_rate, avg_frame_rate, nb_frames, duration) + explicit stream count (1 stream, 0 audio) | CONFIRMED, every file exact |
| Durations exact (7.0 / 0.8 / 1.5 / 5.0 / 5.0 / 9.0 s) | ffprobe format + stream duration, frame counts 210 / 24 / 45 / 150 / 150 / 270 | CONFIRMED to the frame |
| Faststart (moov before mdat) | Byte-search for `moov`/`mdat` in the first 64 KB of each file | CONFIRMED all 9 (moov @ offset 36) |
| "All eight video files + eight PNGs verified on Drive (names/sizes match)" | Drive listing + **MD5 comparison** of all 16 files, not just names/sizes | CONFIRMED, stronger: all 16 MD5s match; Drive IDs match the manifest table |
| Slot ledger verified (gold-border 0.34–0.65, inner plate 30–39, all 9 OK) | Re-ran `scripts/verify_slots.py` (exit 0) + eye-checked both red-box overlays + eye-checked hold frames | CONFIRMED: M05 0.34/39,35,35; M06 0.54/31, 0.52/35, 0.65/37, 0.51/30, 0.64/31, 0.53/31 |
| RGBA blending defect fixed (rays stayed bright at 0.70 s) | Re-measured M02 luminance curve from the final: 12.96 → 17.08 → 35.27 → 13.81 → 12.97 | CONFIRMED FIXED (matches old QC 13.0/35.3/13.8/13.0) |
| Gradient banding fixed (±3 dither) | Numeric probe of clean dark areas (row-median steps, distinct gray values) + eye-check of every dark frame | CONFIRMED FIXED: steps ≤1.0, 88–108 distinct values, no visible banding |
| M04 loops cleanly (first-vs-last diff 0.58) | Re-measured first vs last frame | CONFIRMED: 0.575/255 |
| M06 last ~1 s clean bokeh (verified at 8.7 s) | Eye-checked frames at 7.5 s (fading), 8.0 s and 8.7 s (clean) | CONFIRMED |
| M05 PNG = hold frame 135; M06 PNG = hold frame 165 | Pixel-diff of each PNG against extracted frames at t±0.2 s | CONFIRMED: minimum diff at exactly t=4.5 s (1.665) and t=5.5 s (1.954); residual is CRF-18 decode vs pre-encode PIL save |
| M01 PNG = mid frame; bokeh PNG = mid frame | SHA-256 comparison with freshly extracted frames | CONFIRMED: byte-identical (diff 0.0) |
| Generators deterministic and re-runnable | `py_compile` all three scripts; checked inputs (layers, bokeh_base.mp4 path), deps (PIL 10.2.0, ffmpeg 8.1.2, Python 3.12.3) | CONFIRMED re-runnable in principle — **no full re-render was run** (per brief) |
| M01 raw 1280×720, 24 fps, 10.0 s | ffprobe on both raw files | CONFIRMED — plus a finding below: the raws contain an AAC audio track |

## Findings (new — not in the old records)

1. **No hashes existed before this audit.** Neither `SDE_ASSET_MANIFEST.md` nor `QC_NOTES.md`
   records a single SHA-256 or MD5. All hashes in `VERIFIED_ASSET_MANIFEST.md` are new
   baseline measurements (local SHA-256 for 19 files, Drive MD5 for 16 files).
2. **Raw AI generations contain audio.** Both `assets/raw/*.mp4` files carry an AAC audio
   stream (236 frames, 10 s) alongside the video. The conforming step stripped it — all nine
   finals are verified single-stream video-only. No action needed, but do not use the raw
   files directly in the edit or the score mix will collide with generation audio.
3. **M05/M06 placeholder plates are translucent.** Bokeh shows faintly through the dark
   plates (visible by eye in the hold frames). Composited photos must be fully opaque.
4. **M01 has no clean title zone.** Baubles/foliage fill the frame; the centre is the
   brightest part. The event title (S01-04) needs a local dark scrim or drop shadow.
5. **M04's safe text zones are the dark sides** (x < ~500, x > ~1450). A winner lower-third
   inside the bright centre cone needs light text with shadow or a dark plate.
6. **verify_slots.py re-run regenerated the QC overlays.** `qc/M05_slots_check.png` and
   `qc/M06_slots_check.png` were re-written by my re-run (deterministic output, same
   inputs). This is the only file modification this audit made inside `w252f-sde/`.

## Audit-process notes (my own errors, corrected — not asset defects)

- **ffmpeg `-ss` near-EOF trap:** seeking to t=0.79 s (then 0.767 s) in the 0.8 s M02 file
  produced no frame — with input seeking, no frame exists at/after the target timestamp.
  Fixed by using t=0.766 s (last frame). Same trap applies to any near-EOF grab; use
  `-sseof` for last frames.
- **First M04 banding probe sampled the gold frame border:** my region (rows 20–120,
  cols 20–200) included the frame edge, so the 141 step was the border, not banding.
  Re-probed a region inside the frame, left of the cone: max step 1.0. Lesson recorded.

## Duration-fit notes per timeline block (full table in the verified manifest, §5)

- **M01:** S01-04 is an exact 7 s fit. S01-01 + S01-02 together need 8 s from a 7 s asset —
  **1.0 s shortfall at the end of S01-02** (frames 210–240). Fix: hold the last frame 30
  frames or loop the tail. Decide before lock.
- **M02 (0.8 s) and M03 (1.5 s):** transitions/bursts, not fills. They sit at a cut or on
  a beat inside 5–7 s blocks; the rest of each block is real footage. Do not stretch them.
- **M03 variant choice:** the timeline says "M03" generically for three blocks — pick a/b/c
  per block and alternate so adjacent blocks don't repeat the same burst.
- **M04:** S04-20 (30 s) is exactly 6 loops. S04-22/23 (6 s each) need +1 s (loop first 1 s
  or hold last frame).
- **M05:** blocks run 6–8 s against a 5 s asset — hold frame 149 for +1 s (S05-24, S05-30)
  or +3 s (S05-27). Frame 149 is fully settled, so holding is safe.
- **M06:** 8 s blocks play 0–8 s (entry + stable + fade-out as transition). S06-35 (10 s):
  asset + hold final clean frame 269 for 1 s. **S06-36 (8 s, final message) is the one fit
  decision needing a deliberate call:** use asset window t=1.0–9.0 s so the block ends on
  the clean bokeh plate; playing 0–8 s ends mid-fade with frames still visible.
- **Timeline status caveat:** `timeline.json` is v2026-12-04-draft, status "timing draft; not
  final approved design". If the timeline version moves, re-map — the block IDs and frame
  ranges in this audit are tied to this draft.

## Blockers (for Claude / the parent agent)

1. **None blocking on the assets themselves.** All six are render-ready; no regeneration needed.
2. **Open editorial decisions (not asset defects):** the S01 1 s shortfall fix; the S06-36
   clean-tail window; M03 variant assignment per block; title scrim treatment on M01;
   lower-third contrast treatment inside the M04 cone.
3. **Music unselected** (timeline `music_status: "unselected; silence in preview"`) — no
   audio exists in any asset by design; the score is Claude's mix, not part of this audit.
4. **Timeline is a draft** — the mapping above must be re-checked against the locked timeline
   before the event.
5. **This audit did not verify the birthday frontier standard** (the comparison baseline in
   `FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md` was out of scope for this workstream-B audit) and
   did not test playback on the venue machine — the PNG fallbacks exist for exactly that
   failure mode.
