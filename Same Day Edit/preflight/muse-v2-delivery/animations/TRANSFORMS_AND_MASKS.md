# W252F SDE — Transforms & masks for M01–M06

**Source of truth for every number here:** the generator code itself
(`source/scripts/make_m05_m06.py`, `source/scripts/make_assets.py`) and the
probe script `probe_transforms.py`, which evaluates the generators' own
placement functions (`m05_center`, `m05_alpha`, `m06_center_scale`,
`m06_alpha`) at key frames. No numbers were estimated from stills.
**Frame convention:** 1920×1080, 30 fps, t = frame/30. All coordinates are
final-frame pixels. Rotations are degrees, clockwise-positive in PIL
(`Image.rotate(angle)` is counter-clockwise in PIL's coordinate system —
the sign in this document follows the generator's `rot` value as passed to
`paste_rotated`, i.e. the rendered result, not a geometric claim).

## 0. The one rule that governs all photo compositing

**There is no tracking mask.** The slot ledger (`M05_M06_slots.json`) supplies
**outer hold-frame boxes only** — the axis-aligned bounding box of the rotated
gold frame at the hold moment. During entry the slots move a long way from
those boxes (M05-S1 starts 1,150 px off-screen left; M06 slots start at
0.72× scale, pushed 38% outward from frame centre). A photo pasted once into
a ledger box will **not** follow the frame while it flies in — it will sit
static while the frame moves around it.

Two correct integration methods (pick one per asset):

- **Method R (recommended for the final): re-render the frame layers without
  the dark plate + label.** In `make_photo_frame`, skip the dark translucent
  inner plate and the "PHOTO SLOT N" label, keeping the gold border, cream
  mat and drop shadow. Then composite each real photo **under** the frame
  layer, at the inner-photo box (below), rotated by the slot angle, driven
  per-frame by the same functions (`m05_center` / `m06_center_scale`). The
  photo then rides the exact transform the placeholder rode. Re-render
  command: `python3 make_m05_m06.py` (see `SOURCE_INVENTORY.md`).
- **Method P (no re-render fallback): photo on top.** Composite the real
  photo **over** the rendered plate, at the inner-photo box for that frame,
  rotated by the slot angle, fully opaque. The photo (opaque, exactly the
  inner-plate footprint) covers the dark translucent plate completely. This
  works only if the photo is placed per-frame using the transform tables
  below — a single hold-frame placement is correct only inside the stable
  range (M05 f105–149, M06 f120–209). Outside the stable range the photo
  must follow the entry/exit tables or be withheld (alpha 0) until the
  frame settles.

**Never** composite a photo before the frame's entry is complete, and never
after its fade-out starts. **Never** use the placeholder frames themselves
(with "PHOTO SLOT N" labels) in the final edit.

## 1. M05 — gallery transition (5.0 s, 150 frames)

Three 520×390 frames, rotation 0°, centres y=540. Base pushes 1.00→1.06
over the clip (the push is applied to the bokeh base *before* the frames
are pasted, so slot coordinates below are already final-frame coordinates).

Entry: `ease_out_cubic` over `(t − delay) / (3.5 − delay)`; alpha
`smoothstep(delay, delay + 0.6, t)`. Settled by t=3.5 s (f105).
Post-settle drift: x ±3 px (6 s period), y ±2 px (7 s period), per-slot
phase. Stable frames **105–149** (3.50–5.00 s). Hold frame **135** (t=4.5 s).

### M05-S1 — enters from the left

| t (s) | frame | centre (x, y) | alpha | frame AABB (x, y, w×h) | inner photo box (x, y, w×h) |
|---|---|---|---|---|---|
| 0.15 | 4 | (−750.0, 540.0) | 0.00 | (−1010, 345, 520×390) | (−984, 371, 468×338) |
| 0.75 | 22 | (−236.2, 540.0) | 1.00 | (−496, 345, 520×390) | (−470, 371, 468×338) |
| 1.75 | 52 | (236.1, 540.0) | 1.00 | (−24, 345, 520×390) | (2, 371, 468×338) |
| 3.50 | 105 | (400.0, 540.0) | 1.00 | (140, 345, 520×390) | (166, 371, 468×338) |
| 4.50 | 135 | (402.6, 541.2) | 1.00 | (143, 346, 520×390) | (169, 372, 468×338) |
| 4.97 | 149 | (403.0, 540.5) | 1.00 | (143, 345, 520×390) | (169, 371, 468×338) |

### M05-S2 — enters from below

| t (s) | frame | centre (x, y) | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|
| 0.45 | 13 | (960.0, 1390.0) | 0.00 | (700, 1195, 520×390) | (726, 1221, 468×338) |
| 1.05 | 31 | (960.0, 980.6) | 1.00 | (700, 786, 520×390) | (726, 812, 468×338) |
| 1.75 | 52 | (960.0, 700.6) | 1.00 | (700, 506, 520×390) | (726, 532, 468×338) |
| 3.50 | 105 | (960.0, 540.0) | 1.00 | (700, 345, 520×390) | (726, 371, 468×338) |
| 4.50 | 135 | (960.0, 538.0) | 1.00 | (700, 343, 520×390) | (726, 369, 468×338) |
| 4.97 | 149 | (958.6, 538.1) | 1.00 | (699, 343, 520×390) | (725, 369, 468×338) |

### M05-S3 — enters from the right

| t (s) | frame | centre (x, y) | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|
| 0.75 | 22 | (2670.0, 540.0) | 0.00 | (2410, 345, 520×390) | (2436, 371, 468×338) |
| 1.35 | 40 | (2069.6, 540.0) | 1.00 | (1810, 345, 520×390) | (1836, 371, 468×338) |
| 1.75 | 52 | (1816.4, 540.0) | 1.00 | (1556, 345, 520×390) | (1582, 371, 468×338) |
| 3.50 | 105 | (1520.0, 540.0) | 1.00 | (1260, 345, 520×390) | (1286, 371, 468×338) |
| 4.50 | 135 | (1517.4, 540.8) | 1.00 | (1257, 346, 520×390) | (1283, 372, 468×338) |
| 4.97 | 149 | (1518.4, 541.4) | 1.00 | (1258, 346, 520×390) | (1284, 372, 468×338) |

**M05 inner-photo fit:** all three slots 468×338 (aspect 1.385), rotation 0°.
The inner plate is the frame inset 26 px on each side (gold border 10 px +
cream mat 16 px). The plate itself is dark translucent (28,14,10, alpha 215)
— a composited photo **must be fully opaque** or bokeh ghosts through it.
At t=0.3 s no frames are visible yet (clean bokeh only).

## 2. M06 — photo wall (9.0 s, 270 frames)

Six slots, staggered depths (larger = nearer), rotations ±2–3°. Base pushes
1.00→1.03 over the clip. Entry: `ease_out_cubic` over
`(t − delay) / (4.0 − delay)`; scale 0.72→1.00; centre pushed outward from
frame centre by `1 + 0.38 × (1 − p)`; alpha `smoothstep(delay, delay + 0.6)`.
Settled by t=4.0 s (f120). Post-settle drift: x ±drift px (7 s period),
y ±0.6×drift px (8.5 s period), per-slot phase; drift scales with depth
(near 6.0, mid 4.0, far 2.5). Fade-out t=7.0→8.0 s: scale ×(1 − 0.08q),
alpha ×(1 − q). Stable frames **120–209** (4.00–7.00 s). Hold frame **165**
(t=5.5 s). Clean bokeh 8.0–9.0 s (no frames, no text).

### M06-S1 — far, −3°, drift 2.5, delay 0.0 s

| t (s) | frame | centre (x, y) | scale | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|---|
| 0.00 | 0 | (63.0, 156.4) | 0.720 | 0.00 | (−79, 47, 284×219) | (−55, 72, 236×168) |
| 0.60 | 18 | (158.3, 197.1) | 0.828 | 1.00 | (−5, 71, 327×252) | (22, 101, 272×193) |
| 2.00 | 60 | (279.1, 248.8) | 0.965 | 1.00 | (89, 102, 381×294) | (121, 136, 317×225) |
| 4.00 | 120 | (310.0, 262.0) | 1.000 | 1.00 | (113, 110, 394×304) | (146, 146, 328×233) |
| 5.50 | 165 | (312.4, 262.7) | 1.000 | 1.00 | (115, 110, 394×304) | (148, 146, 328×233) |
| 7.00 | 210 | (311.1, 261.1) | 1.000 | 1.00 | (114, 109, 394×304) | (147, 145, 328×233) |
| 7.50 | 225 | (310.0, 260.7) | 0.960 | 0.50 | (121, 115, 379×292) | (152, 149, 315×224) |
| 8.00 | 240 | (308.9, 260.5) | 0.920 | 0.00 | (127, 120, 363×280) | (158, 154, 302×214) |

### M06-S2 — near, +2°, drift 6.0, delay 0.3 s

| t (s) | frame | centre (x, y) | scale | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|---|
| 0.30 | 9 | (794.4, 208.8) | 0.720 | 0.00 | (588, 51, 414×316) | (611, 76, 366×265) |
| 0.90 | 26 | (813.2, 246.4) | 0.835 | 1.00 | (573, 63, 480×367) | (601, 93, 424×307) |
| 2.00 | 60 | (832.8, 285.6) | 0.956 | 1.00 | (558, 76, 549×420) | (590, 110, 486×352) |
| 4.00 | 120 | (840.0, 300.0) | 1.000 | 1.00 | (553, 80, 574×439) | (586, 116, 508×368) |
| 5.50 | 165 | (842.9, 297.3) | 1.000 | 1.00 | (556, 78, 574×439) | (589, 113, 508×368) |
| 7.00 | 210 | (835.5, 296.7) | 1.000 | 1.00 | (548, 77, 574×439) | (581, 113, 508×368) |
| 7.50 | 225 | (834.2, 297.4) | 0.960 | 0.50 | (559, 86, 551×422) | (590, 121, 488×353) |
| 8.00 | 240 | (834.1, 298.4) | 0.920 | 0.00 | (570, 96, 528×404) | (601, 129, 467×339) |

### M06-S3 — mid, −2°, drift 4.0, delay 0.6 s

| t (s) | frame | centre (x, y) | scale | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|---|
| 0.60 | 18 | (1663.8, 184.0) | 0.720 | 0.00 | (1494, 54, 340×260) | (1517, 78, 294×211) |
| 1.20 | 36 | (1578.2, 227.2) | 0.844 | 1.00 | (1379, 75, 398×304) | (1406, 104, 344×247) |
| 2.00 | 60 | (1509.4, 262.0) | 0.943 | 1.00 | (1287, 92, 445×340) | (1317, 124, 385×276) |
| 4.00 | 120 | (1470.0, 282.0) | 1.000 | 1.00 | (1234, 102, 472×361) | (1266, 136, 408×293) |
| 5.50 | 165 | (1467.1, 280.0) | 1.000 | 1.00 | (1231, 100, 472×361) | (1263, 133, 408×293) |
| 7.00 | 210 | (1466.7, 282.3) | 1.000 | 1.00 | (1231, 102, 472×361) | (1263, 136, 408×293) |
| 7.50 | 225 | (1467.9, 283.1) | 0.960 | 0.50 | (1241, 110, 453×346) | (1272, 143, 392×281) |
| 8.00 | 240 | (1469.6, 283.8) | 0.920 | 0.00 | (1253, 118, 434×332) | (1282, 149, 375×270) |

### M06-S4 — mid, +3°, drift 4.0, delay 0.9 s

| t (s) | frame | centre (x, y) | scale | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|---|
| 0.90 | 27 | (201.0, 887.8) | 0.720 | 0.00 | (29, 755, 344×265) | (54, 782, 294×211) |
| 1.50 | 45 | (300.4, 842.2) | 0.853 | 1.00 | (97, 685, 407×314) | (126, 717, 348×250) |
| 2.00 | 60 | (353.9, 817.7) | 0.925 | 1.00 | (133, 647, 442×341) | (165, 682, 377×271) |
| 4.00 | 120 | (410.0, 792.0) | 1.000 | 1.00 | (171, 608, 477×369) | (206, 646, 408×293) |
| 5.50 | 165 | (406.6, 792.7) | 1.000 | 1.00 | (168, 608, 477×369) | (203, 646, 408×293) |
| 7.00 | 210 | (411.2, 794.4) | 1.000 | 1.00 | (173, 610, 477×369) | (207, 648, 408×293) |
| 7.50 | 225 | (412.8, 794.4) | 0.960 | 0.50 | (184, 617, 458×354) | (217, 654, 392×281) |
| 8.00 | 240 | (413.7, 794.0) | 0.920 | 0.00 | (194, 624, 439×339) | (226, 659, 375×270) |

### M06-S5 — far, −2°, drift 2.5, delay 1.2 s

| t (s) | frame | centre (x, y) | scale | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|---|
| 1.20 | 36 | (946.2, 901.6) | 0.720 | 0.00 | (806, 794, 281×215) | (828, 818, 236×168) |
| 1.80 | 53 | (948.2, 850.3) | 0.864 | 1.00 | (780, 721, 337×258) | (807, 750, 283×201) |
| 2.00 | 60 | (948.6, 838.3) | 0.898 | 1.00 | (774, 704, 350×268) | (801, 734, 295×209) |
| 4.00 | 120 | (950.0, 802.0) | 1.000 | 1.00 | (755, 653, 390×298) | (786, 686, 328×233) |
| 5.50 | 165 | (950.7, 803.5) | 1.000 | 1.00 | (756, 654, 390×298) | (787, 687, 328×233) |
| 7.00 | 210 | (952.5, 802.6) | 1.000 | 1.00 | (758, 654, 390×298) | (788, 686, 328×233) |
| 7.50 | 225 | (952.2, 802.1) | 0.960 | 0.50 | (765, 659, 374×286) | (795, 690, 315×224) |
| 8.00 | 240 | (951.5, 801.6) | 0.920 | 0.00 | (772, 664, 359×274) | (800, 695, 302×214) |

### M06-S6 — near, +2°, drift 6.0, delay 1.5 s

| t (s) | frame | centre (x, y) | scale | alpha | frame AABB | inner photo box |
|---|---|---|---|---|---|---|
| 1.50 | 45 | (1788.0, 912.6) | 0.720 | 0.00 | (1581, 754, 414×316) | (1605, 780, 366×265) |
| 2.10 | 63 | (1660.1, 855.0) | 0.877 | 1.00 | (1408, 662, 504×385) | (1437, 694, 446×323) |
| 2.00 | 60 | (1676.7, 862.5) | 0.857 | 0.93 | (1431, 674, 492×376) | (1459, 705, 435×315) |
| 4.00 | 120 | (1560.0, 810.0) | 1.000 | 1.00 | (1273, 590, 574×439) | (1306, 626, 508×368) |
| 5.50 | 165 | (1565.3, 809.2) | 1.000 | 1.00 | (1278, 590, 574×439) | (1311, 625, 508×368) |
| 7.00 | 210 | (1558.5, 806.5) | 1.000 | 1.00 | (1271, 587, 574×439) | (1305, 622, 508×368) |
| 7.50 | 225 | (1556.1, 806.4) | 0.960 | 0.50 | (1280, 596, 551×422) | (1312, 630, 488×353) |
| 8.00 | 240 | (1554.5, 806.9) | 0.920 | 0.00 | (1290, 605, 528×404) | (1321, 637, 467×339) |

**M06 inner-photo fit (at hold, f165):** S1/S5 328×233 (1.408), S2/S6
508×368 (1.380), S3/S4 408×293 (1.392). All ≈1.38–1.41. Rotation: apply
the slot's angle to the photo before placing; the photo centre tracks the
slot centre above. During the fade (7.0–8.0 s) the photo must fade and
shrink with the frame (alpha and scale columns above) — or be withheld
from f210 onward and let the wall fade to clean bokeh.

**Photo source guidance:** cover-crop the source photo to the inner-box
aspect (~1.39). A 16:9 landscape photo loses ~22% of its width (crop the
sides, keep faces centred). A 4:3 photo loses ~4% top/bottom. A portrait
photo loses heavily — do not use portrait sources in these landscape slots
without a deliberate crop decision. Photos must be opaque; any alpha in the
source must be flattened onto black first.

## 3. M02 — parol transition (0.8 s, 24 frames)

Opaque full-frame plate (warm-dark background, **no alpha**). Envelope
`env(t)`: 0 until t=0.12 s, ignite to 1 by 0.25 s, hold, fade 0.55→0.72 s,
0 after 0.72 s. Measured: first and last frames are clean dark
(mean L 12.1, 0.00% of pixels differ from the background).
Star scale 0.35→1.10 over 0.12→0.45 s; ring radius 60→940 px
(`ease_out` over (t−0.15)/0.55); 16 rays, length 100→900 px; 10 sparkles
at peak. **Use:** full-frame wipe over a cut (dissolve in/out 4–10 frames),
or screen/add blend over footage. Never place bare over footage expecting
transparency — the plate is opaque and will black out the footage under it.

## 4. M03 — kinetic bursts (1.5 s each, 45 frames)

All three are opaque full-frame plates on the same warm-dark background.
They are overlays on a beat inside a 5–7 s block, never block fills.

| Variant | Behaviour | Start frame | End frame | Use |
|---|---|---|---|---|
| M03a starburst | Central flash (full at t≈0, gone by ~0.8 s); 14 stars explode outward 480–1,050 px/s, rotating ±160°/s; stars + radiating lines fade out 0.9–1.5 s | Flash on (12.33% of pixels differ from BG) — **not clean** | Clean (0.00% differ, mean L 12.2) | Cut in on the flash; ends clean, safe to cut away or dissolve out |
| M03b ring pulse | Centre glow breathing; 3 concentric rings staggered at 0 / 0.45 / 0.9 s, each expanding 50→1,030 px over 1.1 s and fading; 24 twinkling sparkles throughout | Glow + sparkles (1.12% differ) — **not clean** | Nearly clean (0.70% differ, mean L 15.6) — faint third-ring remnant + sparkles | Dissolve out over the last 4–6 frames, or cut under the next shot; do not hold the last frame |
| M03c confetti | 120 pieces (gold/red/green/cream, rect/circle/tri/diamond) fall 450–950 px/s with sway and rotation; no fade-out | Pieces already falling | **Not clean** (1.7% differ, confetti across the full frame — eye-confirmed) | Cut away before the end or fade under the next shot; never hold the last frame |

## 5. M01 — golden opening (7.0 s, 210 frames)

AI-generated video (free pipeline), conformed 1280×720 24 fps → 1920×1080
30 fps. No procedural transform exists to extract — there is no generator
code for M01. It is a background plate: warm golden bokeh, drifting 3D gold
baubles, god rays, red bows / holly / pine / poinsettia. No text, no people.
**Use:** title background only; the event title is composed locally over it
with a scrim (see `EDITABLE_PARAMETERS.md` §M01 and `DEFICIENCY_REVIEW.md`
§D1). Duration fit: S01-04 is an exact 7 s fit; S01-01+S01-02 together need
8 s — hold the last frame 30 frames (see verified manifest §5).

## 6. M04 — spotlight frame (5.0 s, 150 frames, loopable)

Opaque full-frame plate. Spotlight cone from top centre (soft-edged
trapezoid + floor ellipse, Gaussian blur 60), breathing exactly 1 cycle
over 5 s (0.85 + 0.15·sin(2πt/5)); thin double gold frame border at 26 px
and 40 px; 28 sparkles whose twinkle periods divide 5 s exactly, so
first == last frame (loop verified: mean abs RGB diff 0.575/255).
**Use:** loopable hold/frame for performance and award blocks; winner
lower-third composed locally. Safe text zones are the dark sides
(x < ~500, x > ~1450); the bright centre cone needs light text with shadow
or a dark plate. S04-20 (30 s) is exactly 6 loops.

## 7. Reproducing these tables

Run `python3 probe_transforms.py` in this folder. It imports the placement
functions from `source/scripts/make_m05_m06.py` and prints the same key-frame
tables. For any other frame, evaluate `m05_center(slot, t)` /
`m06_center_scale(slot, t)` / `m05_alpha` / `m06_alpha` directly — the
functions are the transform; the tables are samples of them.
