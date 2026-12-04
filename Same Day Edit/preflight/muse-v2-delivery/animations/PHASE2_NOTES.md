# W252F SDE — Phase 2 notes (recover + optimize M01–M06)

**Date:** 4 Dec 2026 · **Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Cost:** $0 — no paid credits, no regeneration of the eight MP4s, no new AI generations.
**Nothing was pushed to GitHub** (per brief — the parent agent decides what goes to
`planning/sde-2026-12-06`).

## 1. What was recovered

A clean, self-contained, re-runnable source bundle in `source/`:

- `scripts/make_assets.py`, `make_m05_m06.py`, `verify_slots.py` — byte-identical
  copies of the originals (SHA-256 matches the 4 Dec audit's recorded hashes exactly).
- `scripts/layers/` — all 14 static PNG layers.
- `assets/bokeh_base.mp4` (SHA-256 `69697258…`, byte-identical to the original)
  + `assets/M05_M06_slots.json` (SHA-256 `70fc509f…`, matches the audited ledger).
- `QC_NOTES_ORIGINAL.md` + `SDE_ASSET_MANIFEST_ORIGINAL.md` — unmodified reference copies.
- All three scripts pass `python3 -m py_compile`. Environment verified: Python
  3.12.3, PIL 10.2.0, NumPy 1.26.4, ffmpeg 8.1.2. No network, credentials or paid
  services needed to re-render. Full inventory with hashes: `SOURCE_INVENTORY.md`.
- **M01 has no procedural generator** — its recoverable source is the raw AI file
  (`assets/raw/media-generation-m01-gold-opening-raw-0-….mp4`, 1280×720, 24 fps,
  SHA-256 `a782ffa7…`); see `SOURCE_INVENTORY.md` §"What is NOT in this bundle".

## 2. Transforms documented

`TRANSFORMS_AND_MASKS.md` + `probe_transforms.py` (re-runnable probe that evaluates
the generators' own placement functions at key frames — the tables are samples of
the functions, not estimates from stills):

- **M05:** all three slots' centres, alpha and frame/inner-photo boxes at entry,
  mid-entry, settle (f105), hold (f135) and end (f149). Entry offsets: S1 from
  1,150 px off-screen left, S2 from 850 px below, S3 from 1,150 px off-screen
  right; `ease_out_cubic`, settle 3.5 s, drift ±3/±2 px after.
- **M06:** all six slots at entry, mid-entry, settle (f120), hold (f165), fade
  start (f210), mid-fade (f225) and end (f240) — centre, scale (0.72→1.00),
  alpha, frame AABB and inner-photo box. Entry pushes outward 38% from frame
  centre; drift scales with depth (near 6.0, mid 4.0, far 2.5); fade 7→8 s.
- **Inner-photo fit:** inner box = frame inset 26 px/side (M05 468×338; M06
  328×233 / 508×368 / 408×293; all aspect ≈1.38–1.41). Cover-crop guidance:
  16:9 source loses ~22% width; 4:3 loses ~4% top/bottom; portrait sources
  unsuitable without a deliberate crop. Photos must be opaque.
- **The governing rule, stated plainly:** there is **no tracking mask**. The
  ledger supplies outer hold-frame boxes only; a photo pasted once into a
  ledger box will not follow the frame during entry. Two correct methods are
  documented (Method R: re-render frame layers without plate+label, photo
  under the frame; Method P: photo on top, driven per-frame by the tables).
- **M02/M03/M04 overlay behaviour** measured from code and frames: M02 starts
  and ends perfectly clean (0.00% pixels differ from BG); M03a starts hot
  (flash on, 12.33%) and ends clean (0.00%); M03b ends nearly clean (0.70%,
  faint ring remnant — dissolve the last 4–6 f); M03c ends with confetti
  across the frame (1.7%, eye-confirmed — never hold the last frame).
  All three bursts are opaque plates — use as a full-frame wipe over a cut
  or a screen/add blend, never bare over footage expecting transparency.

## 3. Deficiencies found (full review: `DEFICIENCY_REVIEW.md`)

| # | Deficiency | Evidence | Disposition |
|---|---|---|---|
| D1 | M01 has no clean title zone | Centre band mean L 74.1 (top 97.1, bottom 40.3), measured t=3.5 s | Scrim spec written (`EDITABLE_PARAMETERS.md` §3: 60% black rounded-rect, x 240–1680, y 380–720, blur ≈60 px, +2 px outline → ~8:1 for gold text). Applied by the local compositor, no re-render. |
| D2 | M06's clean last second is not an 8 s endcard | Reuse doc + audit (clean plate only 8.0–9.0 s) | **Built in this phase** — see §4. |
| D3 | Total-runtime label 31.8 s is wrong | ffprobe frame counts 210+24+45+45+45+150+150+270 = **939 f = 31.3 s** | Corrected in this review. No asset change. |
| D4 | M03 bursts are procedural 2D, not true 3D | `make_assets.py` uses 2D PIL primitives only | No upgrade — the frontier's true-3D bar governs hero type, not 1.5 s bursts. |
| D5 | M01 conform command unrecorded; 24→30 fps by frame duplication | QC notes: "ffmpeg scale/crop + fps filter" | No fix for this asset; record the exact command for future conforms. |
| D6 | M03b/M03c don't end clean; M03a doesn't start clean | Measured last/first-frame pixel diffs (§2) | Usage guidance only, no re-render. |
| D7 | No true extruded 3D type in any plate | No text in any plate except slot labels | Compositor gap, not a plate defect. Frontier title parameters documented (`EDITABLE_PARAMETERS.md` §5); the proof uses flat gold and marks the gap. |
| D8 | M05/M06 placeholder plates translucent | Audit finding (plate alpha 215) | Photos must be opaque — documented, no re-render. |

Checked and **not** deficient: RGBA blending fix, banding fix, M04 loop
(0.575/255), all 9 slots, Drive MD5 parity, all specs (1920×1080, 30 fps CFR,
H.264 yuv420p, video-only, faststart), palette (gold/deep red/pine/cream).

## 4. The one upgrade built — M06 endcard hold + proof

**Method.** The clean bokeh is the verified `bokeh_base.mp4` (9.0 s, 270 f).
`build_endcard.py` (in this folder) builds three files; full run ~6 min
(the proof's per-frame PIL compositing dominates — the holds themselves take
seconds):

| File | SHA-256 | Spec | Verification |
|---|---|---|---|
| `M06_ENDCARD_HOLD.mp4` | `e2253779bf6d6fed6328709dd3635018b89d537f69b27d565e61cf6f905dc989` | 8.0 s, 240 f, 1920×1080, 30 fps, H.264 CRF 17, yuv420p, silent, faststart | ffprobe exact; straight trim of base frames 0–239 |
| `M06_ENDCARD_HOLD_LOOP.mp4` | `5398b7136575d233a54b4b55ec619805198fc855fb6cd1413c6fefa929f49493` | Same spec | Ping-pong (base 0–119 forward, 119–0 back); loop seam **0.30/255** after encode (source frames identical; 0.30 is H.264 noise, invisible); turnaround f119 vs f120 **0.08/255** |
| `M06_ENDCARD_PROOF.mp4` | `96deec7146a8f965366697854d22303502bdfa108f97cfa4035aabd1c5cb0d6d` | Same spec | Title over the straight hold; eye-checked start (t=0.5 s, entrance done), mid (t=4.0 s, title settled, legible) and end (t=7.5 s, ~74% faded toward black — soft ending works). Proof corners match the straight hold's corners to ~1.2/255 (re-encode noise), confirming the proof was built over the new hold. |

**Title treatment in the proof (flat, honestly marked):** three lines —
"The best gift of Christmas is" (cream, 62 px), "being together." (gold,
118 px), "Merry Christmas 2026!" (gold, 96 px) — over a 60% black
rounded-rect scrim; gold solid + top highlight + dark outline + drop shadow;
scale-in 0.85→1.03→1.0 over 0.42 s, idle sway ±4/±3 px, 1.9 s fade to black.
**Not** true extruded 3D type (see D7): no Anton/Poppins on this VM
(`fc-list` checked — Noto Sans Bold used as the closest stand-in), no
Three.js pipeline here. The proof proves layout, scrim and ending — the
3D-type step remains Claude's local compositor.

**Measurement correction (my error, owned):** the first draft of this phase
claimed the 9 s base is a perfect loop (first vs last frame 0.00/255) and
that a tail crossfade would make the 8 s hold loop seamlessly. Both claims
were wrong, and both came from one faulty probe — a `select`-filter frame
extraction that returned frame 0 twice. A full 270-frame extraction proves
the base drifts fast in its first ~15 frames (frame 1 vs frame 0 already
4.19/255; frame 15 vs frame 0 is 26.87/255) and never returns (frame 269 vs
frame 0: 24.27/255). A straight 8 s trim has a 25.44/255 loop seam, and
crossfading the tail toward the head does **not** fix it (measured
26.55/255 — the head state is ~26 away from every later frame, so there is
nothing to blend toward). The ping-pong variant is the correct seamless
loop. The faulty claims were corrected in `DEFICIENCY_REVIEW.md` D2 and
`EDITABLE_PARAMETERS.md` §2 before delivery; the crossfade build was
discarded, not shipped.

## 5. What was deliberately NOT changed (and why)

- **The eight MP4s + eight PNGs:** audit-passed finals; no defect found in
  any of them. Regenerating would risk the verified state for zero gain.
- **M03 bursts → "true 3D":** no visible benefit at 1.5 s overlay duration
  (D4); would spend render budget on an invisible distinction.
- **M01:** no procedural source exists to improve; its only real gap (title
  zone) is fixed by a scrim at composition time (D1), not by remaking the
  plate.
- **Slot geometry / timing:** the ledger is verified and the timeline is
  still a draft — changing geometry now would chase a moving target.
- **No new paid generation** of any kind was used or needed.

## 6. Editable parameters (summary — full spec: `EDITABLE_PARAMETERS.md`)

Without re-render: photo choice/placement, hold extensions (M05 f149, M06
f269), trim windows and loop points, M03 variant assignment, scrim values,
M04 text zones, title spec (frontier §1.5 parameters for the compositor),
section budgets (adaptive policy: S01 12–20 s, S02 15–40, S03 20–60,
S04 40–90, S05 20–60, S06 25–50; preferred 255 s, 210 s fallback).
With re-render: slot geometry/timing, frame art, burst behaviour, bokeh base
— exact commands in `EDITABLE_PARAMETERS.md` §7 and `SOURCE_INVENTORY.md`.

## 7. Blockers / open items (for Claude / the parent agent)

1. **Fonts:** Anton + Poppins ExtraBold are not installed on this VM. The
   event-day compositor must have them, or hero type will not match the
   frontier. (Noto Sans Bold / DejaVu Sans Bold are the available fallbacks.)
2. **True 3D type** is not implemented here — it needs the birthday pipeline
   (`drive_full.js` + Three.js + headless Chromium). The proof's flat gold
   title is a layout proof only.
3. **Timeline is a draft** (`timeline.json` v2026-12-04-draft) — block mapping
   must be re-checked against the locked timeline before the event.
4. **Music unselected** — no plate carries audio by design; the score is
   Claude's mix, not part of this phase.
5. **M01 conform command unrecorded** (D5) — a minor provenance gap, no
   action needed unless M01 is ever re-conformed.
6. **Nothing in this folder was pushed to GitHub.** The parent agent decides
   what goes to `planning/sde-2026-12-06` (sanitized specs + code are safe;
   the MP4s are large — the existing Drive folder is their canonical home).

## 8. Deliverables in this folder

```
w252f-sde-phase2/
  SOURCE_INVENTORY.md            # source bundle + SHA-256 inventory + env
  TRANSFORMS_AND_MASKS.md        # per-slot transforms at key frames + mask rules
  EDITABLE_PARAMETERS.md         # what changes without/with re-render + title spec
  DEFICIENCY_REVIEW.md           # D1–D8, evidence + disposition
  PHASE2_NOTES.md                # this file
  probe_transforms.py            # re-runnable transform probe (reads the generators)
  build_endcard.py               # builds hold + loop + proof
  source/                        # recovered bundle (scripts + layers + bokeh + ledger)
  M06_ENDCARD_HOLD.mp4           # 8.0 s clean bokeh, single-play
  M06_ENDCARD_HOLD_LOOP.mp4      # 8.0 s clean bokeh, seamless ping-pong loop
  M06_ENDCARD_PROOF.mp4          # 8.0 s, confirmed final title over the hold
  qc/                            # measurement frames + proof start/mid/end frames
```
