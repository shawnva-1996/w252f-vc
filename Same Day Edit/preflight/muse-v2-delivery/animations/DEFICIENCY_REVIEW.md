# W252F SDE — Deficiency review (M01–M06 vs the birthday frontier)

**Scope:** each asset reviewed against `FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md`
(the birthday v5 standard: real 3D extruded type, motion blur, readable
title contrast, faces unobscured, continuous score, clean soft ending,
4–10 frame dissolves, no jarring cuts/dead air). **Only documented
deficiencies are listed** — each with its evidence (measurement, frame or
timecode). Anything not listed here was checked and is not deficient; §8
records the key non-deficiencies so the review is complete.

**Verdict in one line:** no plate needs re-rendering for a defect. One real
gap was built in this phase (D2, the M06 endcard hold). The remaining items
are usage guidance (D1, D6), a records correction (D3), honest
characterisations (D4, D5), and a compositor gap, not a plate defect (D7).

## D1 — M01 has no clean title zone (title needs a scrim)

- **Evidence:** M01 mid-frame (t=3.5 s) measured from the final — overall
  mean L 69.2; centre title band (y 380–700) mean L **74.1**; top band
  (y 0–200) mean L 97.1; bottom band (y 880–1080) mean L 40.3. Baubles,
  foliage and god rays fill the frame; the centre — where a title would go —
  is the brightest part. The 4 Dec audit recorded the same finding by eye.
- **Frontier bar:** "readable title contrast" (§1, checklist) and
  "gold on gold is a known weak spot: gold names over bright gold lanterns
  blend in. Check for it, and add a darker edge or move the word" (§1.8).
  Bare gold text on L≈74 fails that bar.
- **Fix (no re-render):** the scrim spec in `EDITABLE_PARAMETERS.md` §3 —
  rounded-rect scrim behind the title block (x 240–1680, y 380–720), black
  60%, soft edge (blur ≈ 60 px), plus a 2 px dark outline on the type.
  At 60% the background drops to L≈30, giving gold hero text roughly 8:1
  contrast (vs ~4:1 bare). Alternative: lower-third placement in the darker
  bottom band (L 40.3) with a 30% scrim.
- **Status:** specified, not yet applied — the scrim is applied by Claude's
  local compositor at title time.

## D2 — M06's clean last second is not an eight-second endcard [FIXED]

- **Evidence:** the reuse doc states it plainly ("M06 clean last second is
  not an eight-second endcard; build a separate clean hold/loop and local
  title") and the audit confirmed the clean plate exists only 8.0–9.0 s
  (verified by eye at 8.0 s and 8.7 s; frames still fading at 7.5 s). The
  final title needs ~8 s of clean background; M06 supplies ~1 s.
- **Frontier bar:** the final card must hold and fade softly (§1.12) — a
  1 s plate cannot carry an 8 s endcard.
- **Fix (built in this phase):** `M06_ENDCARD_HOLD.mp4` — an 8.0 s clean
  warm-golden-bokeh plate, straight trim of the verified `bokeh_base.mp4`
  (frames 0–239), 1920×1080, 30 fps, SDR, silent, H.264 CRF 17,
  faststart. Plus `M06_ENDCARD_HOLD_LOOP.mp4` — the seamless-loop
  variant (ping-pong: base frames 0–119 forward, 119–0 backward; seam
  measured 0.30/255 after encode — source frames identical, the 0.30 is
  H.264 noise, invisible). Proof: `M06_ENDCARD_PROOF.mp4` (8 s) shows
  the confirmed final title over the straight hold. See
  `PHASE2_NOTES.md` §build for method and verification.
- **Correction to an earlier claim in this review (my measurement error):**
  the first draft of this section stated the 9 s base is a perfect loop
  (first vs last frame 0.00/255) and the 8 s hold loops seamlessly. That
  0.00 came from a faulty `select`-filter frame extraction that returned
  frame 0 twice. A full 270-frame extraction proves the opposite: the
  base drifts fast in its first ~15 frames (frame 1 vs frame 0 already
  4.19/255; frame 15 vs frame 0 is 26.87/255) and never returns — frame
  269 vs frame 0 differ by 24.27/255. A straight 8 s trim has a 25.44/255
  loop seam, and crossfading the tail toward the head does not fix it
  (measured 26.55/255 — the head state is ~26 away from every later
  frame, so there is nothing to blend toward). The ping-pong variant is
  the correct seamless loop, not a crossfade.

## D3 — Total-runtime discrepancy: 31.8 s (old manifest) vs 31.3 s (correct)

- **Evidence:** ffprobe frame counts, re-measured 4 Dec — M01 210,
  M02 24, M03a 45, M03b 45, M03c 45, M04 150, M05 150, M06 270.
  Sum = **939 frames = 31.3 s** at 30 fps. The old manifest
  (`SDE_ASSET_MANIFEST.md`) and the verified manifest (§1) both state
  "31.8 s"; the reuse doc correctly records 31.3 s / 939 frames. The 31.8 s
  figure is an arithmetic error (the eight durations sum to 31.3, not 31.8).
- **Fix:** record **31.3 s / 939 frames** as the correct total motion
  runtime. No asset change — no duration is wrong, only the summed label.
- **Status:** corrected in this review.

## D4 — M03 bursts are procedural 2D, not true 3D geometry

- **Evidence:** `make_assets.py` draws the bursts with 2D PIL primitives —
  polygons (stars), ellipses (rings), lines (rays), falling sprites
  (confetti). There is no 3D transform, extrusion, depth buffer or lighting
  model anywhere in the code. The reuse doc states the same ("M03 effects
  are procedural, not necessarily true 3D").
- **Assessment:** this does **not** matter for their role. The frontier's
  true-3D bar (§1.5) governs hero typography — names and title words — not
  1.5 s accent bursts. The bursts are overlays on a beat, viewed for a
  second and a half; their 2D construction is not visible as a deficiency
  at that duration, and all three were eye-checked as distinct at a glance.
- **Fix:** none. Recorded honestly so nobody claims true 3D geometry for
  them. Do not "upgrade" the bursts to 3D — it would spend render budget
  on a part of the frame nobody can see as 3D.

## D5 — M01 conform method unrecorded; 24→30 fps by frame duplication

- **Evidence:** QC notes record only "conformed with ffmpeg scale/crop +
  fps filter" (raw 1280×720, 24 fps, 10.0 s → 1920×1080, 30 fps CFR,
  7.0 s). The exact command was not recorded. The `fps` filter converts
  24→30 fps by duplicating frames (every 4th frame doubled) — it does not
  interpolate motion.
- **Assessment:** minor. The audit eye-checked M01 start→mid→end and
  confirmed live motion with no judder flagged. Duplicated frames at 30 fps
  on a slow-drifting bauble plate are below the visible threshold here.
- **Fix:** none for this asset. For any future conform, record the exact
  command and, if judder is ever seen, consider motion interpolation
  (`minterpolate`) instead of duplication.

## D6 — M03b and M03c do not end clean; M03a does not start clean

- **Evidence (measured 4 Dec, % of pixels differing from the warm-dark
  background by >40):**
  - M02: first 0.00%, last 0.00% — starts and ends clean.
  - M03a: first **12.33%** (central flash fully on at t≈0), last **0.00%**
    — starts hot, ends clean.
  - M03b: first 1.12% (glow + sparkles), last **0.70%** (faint third-ring
    remnant + sparkles, mean L 15.6 vs BG ~12) — nearly clean, not clean.
  - M03c: first pieces already falling, last **1.7%** — confetti across
    the full frame at the last frame, **eye-confirmed** (qc/M03c_last.png).
- **Fix (usage guidance, no re-render):** M03a — cut in on the flash, safe
  to cut/dissolve away at the end. M03b — dissolve out over the last 4–6
  frames or cut under the next shot; do not hold the last frame. M03c —
  cut away before the end or fade under the next shot; never hold the last
  frame. Full table in `TRANSFORMS_AND_MASKS.md` §4.

## D7 — No true extruded 3D type exists in any plate (compositor gap, not a plate defect)

- **Evidence:** no plate carries text except the functional "PHOTO SLOT N"
  labels on M05/M06 (position markers, never used in the final). M01 is a
  background; M04 is a blank frame. The frontier (§1.5) requires real 3D
  extruded type for hero words — gold foil Anton, Poppins ExtraBold,
  z −2,400 to −3,600 entrance, 8–10 subframe motion blur, 0.42 s overshoot
  pop, 0.28 s whip exit.
- **Assessment:** by design, not a defect — the old manifest and reuse doc
  both state text is composed locally. But the gap is real and sits in
  **Claude's local compositor**, which must implement the frontier title
  treatment (parameters in `EDITABLE_PARAMETERS.md` §5). It was not
  implemented in this phase: the Phase 2 proof uses the best flat gold
  treatment PIL/ffmpeg can do (gold gradient-look solid + outline +
  shadow + scale-in), and marks the gap honestly — true extruded 3D type
  needs the birthday pipeline (`drive_full.js` + Three.js + headless
  Chromium), which is not set up on this VM. **Font gap:** Anton and
  Poppins are not installed here (`fc-list` checked 4 Dec); the proof uses
  Noto Sans Bold as the closest available stand-in. The event-day
  compositor must have Anton + Poppins ExtraBold installed.
- **Fix:** none in this phase. Do not claim the proof's flat gold title is
  frontier 3D type — it is a layout/scrim proof, and the 3D-type step
  remains Claude's.

## D8 — M05/M06 placeholder plates are translucent (photos must be opaque)

- **Evidence:** audit finding — bokeh shows faintly through the dark inner
  plates (visible by eye in the hold frames; inner-plate brightness 30–39
  is the plate over bokeh, not a solid dark). The plate fill is
  (28,14,10, alpha 215) in `make_photo_frame`.
- **Fix (usage, no re-render):** every composited photo must be fully
  opaque; flatten any source alpha onto black first. Documented in
  `TRANSFORMS_AND_MASKS.md` §0–2 and `EDITABLE_PARAMETERS.md` §1.

## §8. Checked and NOT deficient

- **RGBA blending fix** (rays/rings staying bright): re-verified numerically
  by the audit (M02 luminance curve 12.96→17.08→35.27→13.81→12.97).
- **Gradient banding fix** (±3 dither): re-verified (dark-area row steps
  ≤1.0, 88–108 distinct gray values).
- **M04 loop:** first-vs-last mean abs RGB diff 0.575/255 — clean.
- **Slot ledger:** all 9 slots re-verified by `verify_slots.py` (exit 0)
  and by eye against the red-box overlays.
- **Drive parity:** all 16 files match local by MD5.
- **Specs:** every file 1920×1080, 30 fps CFR, H.264 yuv420p, video-only,
  faststart (ffprobe-verified).
- **Palette:** gold / deep red / pine green / cream throughout — matches the
  Filipino Christmas brief; no generic caricatures or faux ceremonial
  imagery anywhere in the assets.
