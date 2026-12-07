# QC Report — W252F SDE Workstream B part 2 (V2 clean build)

**Event:** W252F Paskong Pinoy Remix SDE, Sun 6 Dec 2026, Suntec Room 606A&B
**QC date:** 5 Dec 2026, ~00:30 SGT (build 4 Dec 16:08–16:28 UTC)
**Build:** V2 clean plates + cinematic proof, procedural ffmpeg/PIL only, $0 spent
**Method:** `qc.py` (ffprobe all 7 outputs + 25 QC frame grabs) + eye-check of every
grab. Builders: `build_plates.py`, `build_overlays.py`, `rotate_m06_cards.py`
(re-runnable, no network, no cost).
**Verdict: PASS — all 7 outputs verified. One defect found and fixed in QC
(overlay timing); no open defects.**

## 1. ffprobe verification (all PASS)

| File | Duration | Frames | Resolution | fps | Codec | Streams | Audio | Size |
|---|---|---|---|---|---|---|---|---|
| `segment_plates/S01_plate.mp4` | 13.800 s | 414 | 1920×1080 | 30/1 | H.264 | 1 | none | 14,846,364 B |
| `segment_plates/S02_plate.mp4` | 10.000 s | 300 | 1920×1080 | 30/1 | H.264 | 1 | none | 7,015,766 B |
| `segment_plates/S03_plate.mp4` | 12.000 s | 360 | 1920×1080 | 30/1 | H.264 | 1 | none | 9,691,150 B |
| `segment_plates/S04_plate.mp4` | 10.000 s | 300 | 1920×1080 | 30/1 | H.264 | 1 | none | 2,911,012 B |
| `segment_plates/S05_plate.mp4` | 8.000 s | 240 | 1920×1080 | 30/1 | H.264 | 1 | none | 3,607,970 B |
| `segment_plates/S06_plate.mp4` | 14.000 s | 420 | 1920×1080 | 30/1 | H.264 | 1 | none | 10,621,152 B |
| `cinematic_proof.mp4` | 30.200 s | 906 | 1920×1080 | 30/1 | H.264 | 1 | none | 20,383,690 B |

Every output matches its spec exactly: duration ±0.05 s, exact frame count,
1920×1080, 30 fps CFR, H.264 CRF 17, yuv420p, SDR, faststart, single video
stream, **no audio**. Full probe data: `qc/probe_results.json`.

## 2. Eye-check results (all PASS)

Frames in `qc/` (25 grabs). Checked:

| Check | Frame(s) | Result |
|---|---|---|
| S01 opening M01 | `S01_start` (0.1 s), `S01_mid_M01` (6.9 s) | PASS — gold opening, clean |
| S01 M02 wipe | `S01_M02_wipe` (8.4 s) | PASS — parol star at full peak |
| S01 event title | `S01_title` (11.0 s) | PASS — "PASKONG PINOY / REMIX / CHRISTMAS PARTY 2026" legible over scrim; gold-on-gold weak spot handled by scrim + stroke |
| S02 M02 wipe in | `S02_M02_wipe_in` (0.4 s) | PASS — parol star at peak |
| S02 footage frames | `S02_mid_frames` (5.0 s) | PASS — two blank gold-bordered frames, no text, inside slot positions |
| S02 M02 wipe out | `S02_wipe_out_fixed` (9.6 s) | PASS after fix — parol star at peak (was frozen dark frame before fix) |
| S03 M03a starburst | `S03_M03a_fixed` (1.7 s) | PASS after fix — 14 gold stars exploding along radiating lines, at peak |
| S03 M03b ring pulse | `S03_M03b_fixed` (5.7 s) | PASS after fix — expanding concentric gold rings + sparkles, mid-burst, distinct from M03a |
| S03 M03c confetti | `S03_M03c_fixed` (9.7 s) | PASS after fix — gold/red/green/cream confetti across full frame, distinct from M03a/b |
| S04 spotlight + lower-third | `S04_mid_lowerthird` (5.0 s) | PASS — spotlight cone, blank dark lower-third plate (x 360–1560, y 880–1000), no text |
| S05 gallery cards | `S05_cards_settled` (4.5 s) | PASS — three blank gold-bordered frames in the 3 slots, no text |
| S06 photo-wall cards | `S06_cards_settled` (5.5 s) | PASS — six blank rotated frames in the 6 slots, no text; the asset's own frame borders peek ~16 px around each 92%-scaled card and read as a double gold edge, not a defect |
| S06 loop seam | `S06_seam_before` (8.97 s) vs `S06_seam_after` (9.03 s) | PASS — frames near-identical; bokeh barely moves over 1 s, seam invisible |
| S06 loop + final title | `S06_loop_mid` (10.0 s), `S06_final_title` (12.0 s) | PASS — clean bokeh under "The best gift of Christmas is being together. Merry Christmas 2026!", legible |
| Proof opening card | `proof_opening_card` (1.0 s) | PASS — "CINEMATIC PROOF — TEMPORARY PLACEHOLDER MATERIAL — NOT EVENT FOOTAGE" + "W252F Paskong Pinoy Remix — Same-Day Edit", legible |
| Proof dissolves | `proof_dissolve_0_mid` (1.85 s), `proof_dissolve_1_mid` (6.55 s), `proof_dissolve_5_mid` (25.35 s) | PASS — clean 50/50 cross-dissolves, 9 frames (0.3 s) each, no hard cut, no black frame |
| Proof S01 title | `proof_S01_title` (4.0 s) | PASS — event title legible |
| Proof S03 burst | `proof_S03_burst_peak` (12.3 s) | PASS after fix — starburst at peak inside the proof's S03 excerpt |
| Proof S04/S05 | `proof_S04_lowerthird` (17.0 s), `proof_S05_gallery` (22.0 s) | PASS — lower-third plate and gallery cards carry through |
| Proof final title | `proof_S06_final_title` (28.5 s) | PASS — final title legible over looped bokeh, proof ends on it |

No text on any blank card. No banner strips. No real faces, no names/winners/
teams anywhere. Only texts in the whole deliverable: the two confirmed titles
(S01 event title, S06 final title) and the proof's opening card.

## 3. Defect found in QC and fixed

**D1 — finite video overlays were misaligned with their enable windows (S02, S03).**
Cause: ffmpeg's `overlay` consumes its second input in lockstep with the main
stream from t=0, even while `enable` is off. A burst trimmed to 45 frames and
enabled at t=1.0 was already at frame 30 when it first appeared — the window
showed only the burst's fading tail (M03a at 1.7 s was near-black; M03b at
5.7 s showed only the tail rings), and S02's second M02 wipe (9.2–10.0 s)
showed the frozen last dark frame of the 24-frame wipe.
Fix (in `build_plates.py`, re-rendered S02 + S03 only): delay each finite
overlay input with `setpts=PTS+<start>/TB` so its frame 0 lands on the enable
start — M03a +1.0 s, M03b +5.0 s, M03c +9.0 s, S02 second M02 copy +9.2 s.
Verified fixed: all three bursts at peak and distinct, second wipe at peak.
Static PNG overlays (cards, titles, lower-third) were unaffected — every PNG
frame is identical, so lockstep consumption cannot misalign them.
Lesson recorded for Phase 2/3: any finite video overlay with a delayed
`enable` window must be timestamp-shifted to its window start; `enable`
alone does not re-time the overlay input.

**D2 — proof xfade timebase mismatch (build incident, not a content defect).**
First proof build failed: `xfade` requires both inputs to share a timebase;
the PNG opening card was 1/30, the plate inputs 1/15360.
Fix: `-framerate 30` on the PNG input + `settb=1/30` on every xfade input
(7 occurrences in `build_plates.py`). Rebuilt proof verified 30.200 s / 906 f.

## 4. Known gaps (carried, not defects)

- **M06 endcard:** the S06 plate loops M06's last 1 s (frames 240–269, 5×) under
  the final title as the interim treatment. The loop seam is verified invisible
  (see §2), but this is NOT a proper eight-second endcard — Phase 2/3 must
  build a looping clean-bokeh endcard.
- **S06/S05 blank cards are 92% scale** inside the asset frames; the asset's
  own gold border shows ~16 px around each card (double gold edge). Cosmetic,
  reads as intentional framing; real photos replace the cards wholesale in the
  final edit, so it does not carry forward.
- **S01 title over bright baubles:** one bauble sits behind "PINOY" at 11.0 s;
  legible via scrim + stroke, but the frontier 3D-type treatment in the final
  edit should keep the same scrim.

## 5. Deliverables

- `segment_plates/S01_plate.mp4` … `S06_plate.mp4` (see §1)
- `cinematic_proof.mp4` — 30.2 s, 906 f
- `qc/` — 29 QC frames + `qc/probe_results.json`
- `COMPOSITIONS.md`, `PROOF_NOTES.md` (verification section patched)
- Builders: `build_plates.py`, `build_overlays.py`, `rotate_m06_cards.py`
- Source assets (verified, unmodified): `w252f-sde/assets/`
  (M01–M06, bokeh_base; SHA-256 baseline in
  `w252f-sde-audit/VERIFIED_ASSET_MANIFEST.md`); Drive folder
  `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A` ("W252F SDE 2026-12-06 — Muse Motion
  Assets M01-M06").
- **Not pushed to GitHub** (per brief). No spend: procedural ffmpeg/PIL only.
