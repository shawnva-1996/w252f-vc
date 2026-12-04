# W252F Paskong Pinoy Remix SDE — VERIFIED Asset Manifest M01–M06

**Audit date:** 4 Dec 2026 (assets built 2 Dec 2026 by Muse, $0)
**Auditor:** independent verification — every value below was probed, not copied from the old manifest.
**Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Timeline mapped against:** `timeline.json` version `2026-12-04-draft`, mode `post_awards_recap`
(36 blocks, 7650 frames @ 30 fps, 255 s) — **status "timing draft; not final approved design"**,
so block mapping may shift; re-map if the timeline version changes.
**Drive folder:** "W252F SDE 2026-12-06 — Muse Motion Assets M01-M06"
(folder ID `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A`)
**Local working copy:** `w252f-sde/` · **Audit working copy:** `w252f-sde-audit/`
(frames extracted from the finals for this audit under `frames/`)
**Spec (all assets):** 1920×1080, 30 fps CFR, H.264 (libx264), yuv420p, video-only, faststart.

## 1. Verified asset table

Alpha is **none** in every file (yuv420p is opaque — compositing is over/under, never keyed).
Audio is **none** in every file (single video stream each, confirmed by stream count).

| Asset | File | SHA-256 (local, audited) | Frames | Duration | Size (bytes) | Codec / pix_fmt / fps | Faststart | Fallback PNG (1920×1080 RGB) | Drive file ID | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| M01 | `M01_gold_opening.mp4` | `e9a12b125575504c99d3538ba97d9159a08db75d1229a5fecfb5d007469e9ee5` | 210 | 7.000 s | 7,605,121 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @3468) | `M01_gold_opening.png` — byte-identical to extracted mid frame t=3.5 s | `18361ioTpPkJoJk1DT7guyt6VqftV8YoA` | VERIFIED |
| M02 | `M02_parol_transition.mp4` | `68b5e7e0f7b39fe7bbbd5a78dcda32460b9f1d7a23642d67d6cb0011444bb12b` | 24 | 0.800 s | 1,046,592 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @1080) | `M02_parol_transition.png` | `1oKIB2nW8FN_ofMVQC26fFcAjO5LDN1lm` | VERIFIED |
| M03a | `M03a_starburst.mp4` | `2fd5d927b089f604cd1982c1497e7da219fb3336acfabd98eb2a7deba01f12bf` | 45 | 1.500 s | 1,872,911 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @1332) | `M03a_starburst.png` | `1hCNU1v1KaR2ivkNUb_dNGuJK3e6AQjF1` | VERIFIED |
| M03b | `M03b_ring_pulse.mp4` | `aaa3e2285dcc10d2fd728ef7fc6a7b2a68bdedc65d2092aa00a737ebacd19c5b` | 45 | 1.500 s | 1,595,705 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @1100) | `M03b_ring_pulse.png` | `1M4209cx_NECuh9KMd8t-mMXCieHdz4qQ` | VERIFIED |
| M03c | `M03c_confetti.mp4` | `05bbf10e4340af43dea0d66e9bcce96fbe8e3dcc0043fc777b2456ca47d8cc08` | 45 | 1.500 s | 992,982 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @1388) | `M03c_confetti.png` | `1CqAFAm4fDU3F4h2_u5UZAdMlEP69ab2I` | VERIFIED |
| M04 | `M04_spotlight_frame.mp4` | `680982fe4593282f97e03ef33addaf5f5a1faf33927dadd84d1a825d3dd93bb5` | 150 | 5.000 s | 1,180,582 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @2152) | `M04_spotlight_frame.png` | `1PQ8hAdiojzG3250gYiLMmkFsFTzzl13y` | VERIFIED |
| M05 | `M05_gallery_transition.mp4` | `55de03a2d522e3c51fe0cb7a2782a4d150f9d981a7dcf9ce184263c5350993d8` | 150 | 5.000 s | 3,196,902 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @2600) | `M05_gallery_transition.png` — pixel-matches extracted hold frame 135 (t=4.5 s); min mean abs diff 1.665 at exactly t=4.5 s vs 4.8–7.9 at neighbouring times (residual = CRF-18 decode vs pre-encode PIL save) | `18KDVkDR0oWi7rskju7iPHvBNi726fhw3` | VERIFIED |
| M06 | `M06_photo_wall.mp4` | `a023d45e5d6a7028dd0d5339b680b89d19c3f98705b40793979884e9d3584787` | 270 | 9.000 s | 6,363,928 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @4188) | `M06_photo_wall.png` — pixel-matches extracted hold frame 165 (t=5.5 s); min mean abs diff 1.954 at exactly t=5.5 s vs 5.4–8.7 at neighbouring times | `1jsPNi7GCOvznLizqNu8cBTObKT3VF0qI` | VERIFIED |
| base | `bokeh_base.mp4` | `6969725841bd8dee50ba0d598d97f4dd4aa5483f22a1c5d8c6a9d9639423cd2b` | 270 | 9.000 s | 6,174,269 | H.264 libx264 / yuv420p / 30 CFR | yes (moov @36 < mdat @4128) | `bokeh_base.png` — byte-identical to extracted mid frame t=4.5 s | local only, NOT on Drive | VERIFIED |

PNG fallback SHA-256: M01 `175bd39331d9c784bca606f1b092fb47d97f8bebd1a901de0a18242ebcbd2448` ·
M02 `92c5aaf32588ed239ef44c76f15b47f110730b1d9cb420ca4f4ac2acb3848aca` ·
M03a `c7dad19cb4d43f3141de76f1a8b64c5338327c6fe78313715d2b92ebee075fbc` ·
M03b `2c01e13866a935bdadb3052340bb8aab1d45ca1e093fa193bf531356323d7122` ·
M03c `9cd4c668840db9c938a8c66e7233db268eb5c483710dfdb5433f934b3ef14619` ·
M04 `a7f82874f49250b621073b003d3442c4a4b6c42dbc3b972202977f2dea98bf41` ·
M05 `42e7d3d26b7ca7957b25f7a177304807141b1bab1eb386fda2b82a261d12d98c` ·
M06 `a505960dbfb73913e84f12459935f89f11b86aa043091cc71206e45d593f1f52` ·
bokeh `5dd29529db35b8aefe09de7ffff21bc263f9e46a3e8f22f5a0d47c4595867ebc`.

Total motion runtime: 31.8 s (M01–M06). All durations and frame counts exact to the frame.

## 2. Drive cross-check (4 Dec 2026, 23:29 SGT)

All 16 files in the Drive folder match local **by MD5, not just name/size**.
Drive file IDs match the old manifest's table exactly. No extra files, no missing files.

| File | Drive MD5 | Local MD5 | Match |
|---|---|---|---|
| M01_gold_opening.mp4 | `f944f9f350c76d53e9869b0df551dcaf` | same | YES |
| M01_gold_opening.png | `b9c535410a22a3e5f353d226b070a382` | same | YES |
| M02_parol_transition.mp4 | `9f54e54aaca8af4e49497f6d575e7f7a` | same | YES |
| M02_parol_transition.png | `8b31933e0d022601945f84cc7aec87bc` | same | YES |
| M03a_starburst.mp4 | `b1651e39c9ca95802ae519fca6044d29` | same | YES |
| M03a_starburst.png | `be4602658d2f4357bf5005fdc68dffe5` | same | YES |
| M03b_ring_pulse.mp4 | `2b39c309179533ec04d537f54d87f12e` | same | YES |
| M03b_ring_pulse.png | `6b38cd0abbf3042c79aa1af8cba9fe5f` | same | YES |
| M03c_confetti.mp4 | `3a3482584cd9057080738b37905dd61e` | same | YES |
| M03c_confetti.png | `5ca18e3dd3ae2f29a0f8ace8f6f19f52` | same | YES |
| M04_spotlight_frame.mp4 | `011534ef45bcca6aabbe9427c1d4f8e2` | same | YES |
| M04_spotlight_frame.png | `ab5b3406250ab6b7e782a04d2eb83a5f` | same | YES |
| M05_gallery_transition.mp4 | `e6355d93ac0689d18ff1c69f725496f8` | same | YES |
| M05_gallery_transition.png | `7720fd7ad053e2791230c9ccc3c2d2e7` | same | YES |
| M06_photo_wall.mp4 | `16c374fc6bb2774f86b2f6e81ba835ad` | same | YES |
| M06_photo_wall.png | `902dbb98bc7e1c1705e1952d21c9de85` | same | YES |

## 3. Photo slots — verified ledger (re-ran `scripts/verify_slots.py`, 4 Dec, exit 0, ALL SLOTS VERIFIED)

Boxes are the axis-aligned bounding box of the rotated frame's outer gold border at the
hold moment, in the 1920×1080 frame. Small parallax drift (≤6 px) applies inside the
stable range — composite against the ledger box at the hold moment. Red-box overlays
(`qc/M05_slots_check.png`, `qc/M06_slots_check.png`, regenerated by this re-run) were
eye-checked: the boxes trace the outer gold borders exactly (M05) / enclose each rotated
frame with a small margin (M06, expected for rotated frames).

### M05 — gallery transition (5.0 s, hold frame 135, t=4.5 s)

| Slot | Box (x, y, w, h) | Rotation | Stable frames | Stable seconds | Border gold | Inner bright | Status |
|---|---|---|---|---|---|---|---|
| M05-S1 | 143, 346, 520×390 | 0° | 105–149 | 3.50–5.00 | 0.34 | 39 | VERIFIED |
| M05-S2 | 700, 343, 520×390 | 0° | 105–149 | 3.50–5.00 | 0.34 | 35 | VERIFIED |
| M05-S3 | 1257, 346, 520×390 | 0° | 105–149 | 3.50–5.00 | 0.34 | 35 | VERIFIED |

Slots JSON SHA-256: `70fc509ff5e3b064ff019b5b36a4a8cee936ae6f0e93a6a7a47c2b3c1e4840bd`
(`assets/M05_M06_slots.json`, contents match the table above).

### M06 — photo wall (9.0 s, hold frame 165, t=5.5 s)

| Slot | Box (x, y, w, h) | Rotation | Depth | Stable frames | Stable seconds | Border gold | Inner bright | Status |
|---|---|---|---|---|---|---|---|---|
| M06-S1 | 115, 110, 394×304 | −3° | far | 120–209 | 4.00–7.00 | 0.54 | 31 | VERIFIED |
| M06-S2 | 556, 78, 574×439 | +2° | near | 120–209 | 4.00–7.00 | 0.52 | 35 | VERIFIED |
| M06-S3 | 1231, 100, 472×361 | −2° | mid | 120–209 | 4.00–7.00 | 0.65 | 37 | VERIFIED |
| M06-S4 | 168, 608, 477×369 | +3° | mid | 120–209 | 4.00–7.00 | 0.51 | 30 | VERIFIED |
| M06-S5 | 756, 654, 390×298 | −2° | far | 120–209 | 4.00–7.00 | 0.64 | 31 | VERIFIED |
| M06-S6 | 1278, 590, 574×439 | +2° | near | 120–209 | 4.00–7.00 | 0.53 | 31 | VERIFIED |

All nine re-run values sit inside the recorded acceptance band (gold-border fraction
0.34–0.65, dark inner plate 30–39 brightness).

**Slot compositing notes (verified by eye):**
- The dark placeholder plates are **translucent** — bokeh shows faintly through them.
  A composited photo must be fully opaque or the bokeh will ghost through it.
- M06 slots are rotated ±2–3° — rotate each photo to the slot's angle before placing.
- M05 frames drift in staggered (S1 from left, S2 from below, S3 from right); at t=0.3 s
  no frames are visible yet — clean bokeh only. Do not composite photos before frame 105.
- M06 frames fade/scale away 7→8 s (visibly translucent at 7.5 s); do not composite photos
  after frame 209.

## 4. Safe zones (no faces anywhere in any asset — these are the clean areas)

| Asset | Safe zone for text / photos | Notes |
|---|---|---|
| M01 | **None clean.** Baubles + foliage fill the frame; centre is brightest (god-ray glow). Event title needs a local dark scrim or drop shadow — do not place bare text. | Title is a background only; title composed locally (per old manifest). |
| M02 | None — 0.8 s transition over footage; no text zone. | Starts + ends on a clean dark frame (mean L 12.96 → 12.97). |
| M03a/b/c | None — 1.5 s bursts over footage; no text zone. | Distinct at a glance: stars / rings / confetti. |
| M04 | Dark side areas: x < ~500 and x > ~1450, any y. The centre spotlight cone (bright, widening downward from top centre) is NOT safe for dark text; a winner lower-third inside the cone needs light text with shadow or a dark plate. | Cone breathes one cycle over 5 s; loop point clean (first-vs-last mean abs RGB diff 0.575/255). |
| M05 | Bokeh bands above the frames (y 0–~300) and below (y ~780–1080). The three frames occupy y 343–736. | Frames settled 3.5–5.0 s; hold frame 149 for longer blocks. |
| M06 | Inter-frame gaps during the wall (centre band y ~450–600); **full frame clean 8.0–9.0 s** (mean L 73.6–74.9, no frames/text — verified at 8.0 s and 8.7 s). The final message goes over this clean tail. | See §5, S06-36 fit note. |
| bokeh_base | Full-frame bokeh; text needs a scrim. Brightest top-right. | Base under M05/M06 only; not a standalone block asset. |

## 5. Timeline block mapping (timeline.json 2026-12-04-draft) and duration fit

M02 and M03 are **overlays/transitions, not block fills** — never stretch them to fill a block.
M01 is a **background plate**; M04 is a **loopable hold**; M05/M06 are **templates with photo slots**.

| Asset | Timeline blocks (frames, duration) | Fit — how the asset covers the block |
|---|---|---|
| M01 (7.0 s) | S01-01 f0–120 (4 s) · S01-02 f120–240 (4 s) · S01-04 f390–600 (7 s) | S01-04: **exact fit** (7 s = 7 s). S01-01 + S01-02 are consecutive (0–8 s) but the asset is 7 s: played straight it covers 0–7 s and leaves **1.0 s (f210–240) uncovered at the end of S01-02 — hold the last frame 30 frames, or loop the tail**. Decide before lock. |
| M02 (0.8 s) | S01-03 f240–390 (5 s) · S02-05 f600–780 (6 s) · S02-10 f1470–1650 (6 s) · S03-18 f2970–3150 (6 s) | 0.8 s wipe at the block start (or straddling the cut into the block); the remaining 4.2–5.2 s is real footage. Asset starts/ends clean so it can sit over a cut. |
| M03a/b/c (1.5 s each) | S03-11 f1650–1800 (5 s) · S03-14 f2220–2400 (6 s) · S03-16 f2580–2790 (7 s) | 1.5 s burst overlaid on a beat inside the block (win / reaction / climax); rest is real footage. Timeline says asset "M03" generically — **pick a/b/c per block and alternate variants** so the same burst is not reused in adjacent blocks. |
| M04 (5.0 s, loopable) | S04-19 f3150–3300 (5 s) · S04-20 f3300–4200 (30 s) · S04-22 f4440–4620 (6 s) · S04-23 f4620–4800 (6 s) | S04-19: exact. S04-20: **exactly 6 loops** of the 5 s asset (loop verified clean, §6). S04-22/23: 5 s + 1 s — loop the first 1 s again or hold the last frame 30 frames. |
| M05 (5.0 s) | S05-24 f4800–4980 (6 s) · S05-27 f5340–5580 (8 s) · S05-30 f5970–6150 (6 s) | Asset 5 s + **hold frame 149** for the overrun: +1 s (S05-24, S05-30), +3 s (S05-27). Frame 149 is the last frame, fully settled — holding it is safe and keeps photos visible. |
| M06 (9.0 s) | S06-31 f6150–6390 (8 s) · S06-32 f6390–6630 (8 s) · S06-33 f6630–6870 (8 s) · S06-34 f6870–7110 (8 s) · S06-35 f7110–7410 (10 s) · S06-36 f7410–7650 (8 s) | 8 s blocks: play asset 0–8 s (entry 0–4 s, stable 4–7 s, fade starts 7–8 s as an out-transition into the next block). S06-35 (10 s): asset 9 s + **hold final frame 269 (clean bokeh) 1 s**. **S06-36 (8 s, final message): needs the clean-bokeh tail as its background — use asset window t=1.0–9.0 s (trim the first 1 s) so the block ends on the clean plate; playing 0–8 s would end mid-fade with frames still visible.** This is the one fit decision Claude must make deliberately. |

## 6. Defect-fix verification (the two fixes the old manifest claims)

Both fixes were **re-verified numerically and by eye on the finals** — neither is a paper claim.

1. **RGBA blending fix (PIL `ImageDraw` replaced instead of blending).**
   M02 mean luminance curve measured from the final: t=0.00 s **12.96** → 0.15 s **17.08** →
   0.45 s **35.27** → 0.70 s **13.81** → 0.77 s **12.97** (old QC: 13.0 / 35.3 / 13.8 / 13.0).
   The star ignites, peaks, and fades back to a clean background — the low-alpha rays/rings
   no longer stay at full brightness. **CONFIRMED FIXED.**
2. **Gradient banding fix (deterministic ±3 dither noise).**
   Clean dark areas probed numerically: row-median steps ≤ **1.0** (mean ~0.31) in M02, M03a
   and M04 dark regions; 88–108 distinct gray values in a small dark patch (smooth spread,
   no discrete steps). No banding visible in any viewed frame. **CONFIRMED FIXED.**
   (Audit-process note: my first M04 probe sampled a region that included the gold frame
   border — the 141 step was the frame edge, not banding. Re-probed inside the frame.)

Other numeric confirmations: M04 loop first-vs-last mean abs RGB diff **0.575**/255 (old QC:
0.58). M06 fade 7→8 s confirmed by eye at 7.5 s (frames translucent); clean plate 8.0–9.0 s
confirmed by eye at 8.0 s and 8.7 s. M05 entry confirmed by eye at 0.3 s (clean bokeh, no
frames yet). M01 live motion confirmed by eye (bauble positions change start→mid→end).

## 7. Eye-check summary (frames extracted fresh from the finals for this audit)

- **M01:** warm golden bokeh, drifting 3D gold baubles, god rays, red bows / holly / pine /
  poinsettia. Start frame darker foliage close-up; mid/end bright bauble fields. No text,
  no people, no faces. Palette matches the brief (gold / deep red / pine green / cream).
- **M02 peak:** 8-point gold parol star, cream centre, rays, expanding rings, sparkles on a
  dark warm background. Clean.
- **M03a mid:** 14 gold stars exploding along radiating lines. **M03b mid:** expanding
  concentric gold rings + sparkles + soft centre glow, no stars. **M03c mid:** 120
  gold/red/green/cream confetti pieces across the full frame. All three distinct at a glance.
- **M04 mid:** spotlight cone from top centre, thin double gold frame, twinkling glints,
  dark warm edges. No text.
- **M05 hold (4.5 s):** three gold-bordered frames (gold border, cream mat, dark plate),
  "PHOTO SLOT 1/2/3" labels legible and correct, warm bokeh behind.
- **M06 hold (5.5 s):** six slots in staggered depths/rotations, labels correct, palette
  consistent. Settle confirmed at 4.0 s.
- **No defects found in any final.** No placeholder text except the functional
  "PHOTO SLOT N" labels on M05/M06 (position markers only — never use those frames in the
  final edit). No baked-in names, winners, dates, event text, or real photos/faces.

## 8. Generators — re-runnable (checked WITHOUT running a full re-render)

| Script | SHA-256 | Status |
|---|---|---|
| `scripts/make_assets.py` (M02, M03a/b/c, M04; deterministic seed 42) | `28e0589f23cbe6c9e37ac41bdd073be8086e35692f41dce717f77817de3b876e` | Compiles OK (Python 3.12.3, PIL 10.2.0). Layers present in `scripts/layers/` (14 PNGs). |
| `scripts/make_m05_m06.py` (M05, M06) | `b88a269e6134b86c03fafecd45a232699eacab63dcbf6efdbee7a3b108b4fb9e` | Compiles OK. Input `assets/bokeh_base.mp4` present beside it (path `scripts/../assets/bokeh_base.mp4`). Base frames extract to `/tmp/w252f_base_frames/` (re-extracted automatically if missing; currently absent — expected). Render took 4m48 s originally. |
| `scripts/verify_slots.py` | `2be4789600dd8813c517919a294748075bfbd1d8c438b1397b04e97d63adaa51` | Re-ran cleanly, exit 0, ALL SLOTS VERIFIED (see §3). |

Dependencies: Python 3.12.3, PIL 10.2.0, ffmpeg 8.1.2, stdlib only. No paid services,
no credentials, no network needed. **No re-render was run for this audit** (per brief);
the generators are available if Claude ever needs them.

## 9. Rights

All eight finals + eight PNGs + bokeh base are Muse-made (free AI pipeline for M01/bokeh
base; procedural ffmpeg/PIL for M02–M06). No licensed material, no audio, no real people
or photos, no event text baked in. **Raw AI generations** (`assets/raw/`, local only):
1280×720, 24 fps, 10.0 s, H.264 yuv420p — and they **contain an AAC audio track**
(236 frames, 10 s) which the conforming step stripped; the finals are verified audio-free.
Raw SHA-256: bokeh `56b114c60abcc040c20f49f5f3bf599444455d917411153f998e5468745d9566` ·
M01 `a782ffa7e310c9128ad6875ab212b0e2e7aa9005664d1f16f455b46f18d8d9db`.
The raw JSON sidecars are media-generation snapshot records (they reference the
generation pipeline's CDN attachment URLs — metadata only, not used in the edit).

## 10. Version

- Assets v1 (built 2 Dec 2026). This verified manifest v1 (audited 4 Dec 2026).
- Old manifest: `Same Day Edit/SDE_ASSET_MANIFEST.md` · Old QC: `w252f-sde/QC_NOTES.md`
  (sub-QC: `qc/AI_QC.md`, `qc/PROC_QC.md`, `qc/M05M06_QC.md`).
- **Nothing was regenerated, re-rendered, or overwritten in the asset set for this audit,
  except:** re-running `verify_slots.py` regenerated `qc/M05_slots_check.png` and
  `qc/M06_slots_check.png` (deterministic output from the same inputs).
- Do NOT push this manifest to GitHub from this audit (per brief); the parent agent decides
  what goes to `planning/sde-2026-12-06`.
