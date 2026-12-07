# W252F Paskong Pinoy Remix SDE — Segment Compositions S01–S06

**Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Timeline:** `timeline.json` version `2026-12-04-draft`, mode `post_awards_recap`
(36 blocks, 7650 frames @ 30 fps, 255 s) — **nominal reference, NOT a mandatory
final EDL** (see § Adaptive timeline below).
**Standard:** birthday frontier spec `FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md`
(1920×1080, 30 fps, SDR, H.264 CRF 17, 4–10 frame dissolves, soft ending, no jarring cuts).
**Assets:** M01–M06 finals, verified PASS, no defects
(`w252f-sde-audit/VERIFIED_ASSET_MANIFEST.md` — SHA-256 baseline;
all nine source hashes re-checked before this build and matched exactly).
**No asset was regenerated.** Plates are built ONLY from the verified finals +
clean placeholder overlays (PIL-drawn blank gold-bordered frames, no text).
**V2 clean rule (Master Mission):** no placeholder labels are burned into any
plate. Slot positions are documented in this file, not labelled on screen. The
only texts rendered in the plates are the two CONFIRMED texts — the S01 event
title and the S06 final title — pre-rendered as title treatments. Everything
else (photo slots, footage slots, winner lower-third) is a blank frame or plate.
**Audio:** none anywhere. All plates and the proof are silent; the score is mixed
separately on event day.

## Common plate properties

| Property | Value |
|---|---|
| Frame size / fps | 1920×1080, 30 fps CFR |
| Codec | H.264 (libx264), CRF 17, yuv420p, SDR, faststart, video-only |
| Placeholder cards | Blank dark frames, gold border, no text. Obviously placeholder by context (empty frames where photos/footage go), not by a label. No photorealistic people, no faces. |
| Text in plates | Only the two confirmed texts (S01 title, S06 final title). All other text fields are blank scrimmed zones / blank plates. |
| Text rendering | PIL-baked DejaVu Sans Bold (gold #D4AF37 / cream #FFF6DC, dark stroke). Real 3D kinetic type comes from the frontier pipeline on event day; the plates show placement and wording only. |
| Fallbacks | Per-segment PNG in `w252f-sde/assets/` (same Drive folder). If a video fails on the venue machine, hold the PNG as a still. |

## Adaptive timeline (Master Mission V2 — supersedes the 255 s mandate)

The 255 s timeline is nominal. The final edit adapts to the footage actually
available: no padding to fill a target, no invented moments, no lowering hard
gates to meet duration. Preferred total **255 s**; fallback **210 s** (shorter
only with director approval). Bounds are soft, not quotas; an absent optional
section may be merged or omitted with a logged reason, even below its soft min.
Preserve the opening and a meaningful closing, fair coverage of all confirmed
teams, and factual context.

| Segment | Range | Nominal | What sets the duration |
|---|---|---|---|
| S01 Opening | 12–20 s | 20 s | M01 (7 s) + M02 wipe + title block |
| S02 Fellowship | 15–40 s | 35 s | Real arrivals/greetings footage available |
| S03 Games | 20–60 s | 50 s | Real game footage available |
| S04 Performance | 40–90 s | 55 s | Real performance footage; M04 loops cleanly |
| S05 Gallery / gifts / birthdays | 20–60 s | 45 s | Real photos + food/gift footage available |
| S06 Finale | 25–50 s | 50 s | Real group photos + endcard hold |

Safe trim points and holds are listed per segment below. "Short hold" = the
minimum hold that still reads; "long hold" = how far a hold can stretch before
it goes stale (prefer real material over frozen frames — frozen frames are never
filler).

## S01 — Opening (plate 13.8 s, 414 f) — timeline f0–600 (S01-01…S01-04)

**Look:** magical Filipino Christmas opening — warm golden bokeh, drifting 3D gold
baubles, god rays, red bows / holly / pine / poinsettia (M01).

| Plate time | Source asset window | Timeline blocks | What is shown |
|---|---|---|---|
| 0.0–7.0 s | M01 t=0.0–7.0 s (frames 0–209) | S01-01 Ornament macro (f0–120) + start of S01-02 Tree reveal (f120–240) | M01 full motion |
| 7.0–8.0 s | M01 last frame held 30 f | S01-02 tail (f210–240) | **Audit fit decision applied:** the 7 s asset is 1.0 s short across S01-01+S01-02; the last frame is held 30 frames. No visible jump (M01 end frame is a bright bauble field). |
| 8.0–8.8 s | M02 t=0.0–0.8 s (24 f) | S01-03 Venue arrival reveal (f240–390), transition only | Gold parol starburst wipe, full frame. M02 starts/ends on a clean dark frame so it sits over the cut. The remaining 4.2 s of S01-03 is real footage on event day. |
| 8.8–13.8 s | M01 t=0.0–5.0 s (frames 0–149) | S01-04 Event title (f390–600), first 5 s of the 7 s block | M01 with scrimmed title. Title fades in 8.8–9.6 s. |

**Text fields:** event title "PASKONG PINOY / REMIX / CHRISTMAS PARTY 2026"
(the confirmed event name — the only text in this plate). **Safe zone: none
clean in M01** (audit finding). The title sits over a vertical-gradient dark
scrim band (y 360–760, peak alpha 175/255) plus a 4 px dark stroke on the
letters. Do not place bare text on M01. In the final edit the full S01-04 block
is 7 s; this plate shows the first 5 s.

**Masks / transforms:** none. M01 plays straight; no scaling, no crop.
**Fallback PNG:** `M01_gold_opening.png` (mid frame, byte-identical to extracted t=3.5 s).
**Fit notes:** S01-04 is an exact 7 s fit in the timeline (asset 7.0 s = block 7 s).
The 1 s hold is the only S01 fit decision, and it is applied here.
**Adaptive (12–20 s):** short — drop the 1 s hold, cut S01-03 to the 0.8 s wipe
only, title block 4 s (12 s). Long — nominal 20 s as mapped. The title block
can hold its last frame +2 s (short hold); beyond that, extend with real decor
footage, not a frozen frame.

## S02 — Fellowship (plate 10.0 s, 300 f) — timeline f600–1650 (S02-05…S02-10)

**Look:** warm golden bokeh base (the verified base under M05/M06) with parol
wipes at both ends and blank footage frames where real arrivals go.
S02 has no dedicated fill asset — most of its blocks are real footage on the day.

| Plate time | Source asset window | Timeline blocks | What is shown |
|---|---|---|---|
| 0.0–0.8 s | M02 t=0.0–0.8 s | S02-05 Guests entering (f600–780), transition in | Parol wipe over bokeh |
| 0.0–10.0 s | bokeh_base t=0.0–9.0 s + last frame held 30 f | Whole segment bed | Warm bokeh, continuous |
| 1.0–9.0 s | Blank footage frames (640×360) at (200,380) and (1080,380) | S02-05 / S02-10 | Two blank gold-bordered frames. Fade in 1.0–1.5 s, fade out 8.5–9.0 s. No text — positions are documented here, not labelled on screen. |
| 9.2–10.0 s | M02 t=0.0–0.8 s | S02-10 Fellowship montage (f1470–1650), transition out into S03 | Parol wipe |

**Text fields:** none.
**Safe zone:** full-frame bokeh; any text needs a scrim (brightest top-right).
**Masks / transforms:** none. Frames are opaque, flat, unrotated.
**Fallback PNG:** `bokeh_base.png` (local only, NOT on Drive — upload if the
venue machine needs it; otherwise `M02_parol_transition.png`).
**Fit notes:** bokeh_base is 9.0 s; the plate holds its last frame 1 s to reach
10 s. On event day the S02 bed is real footage, not this hold — the hold is a
proof-only device.
**Adaptive (15–40 s):** duration is driven entirely by real footage available.
Short — wipes + minimal greetings (15 s). Long — full fellowship coverage
(40 s). Trim by dropping/merging greeting blocks; never pad with frozen bokeh.

## S03 — Games (plate 12.0 s, 360 f) — timeline f1650–3150 (S03-11…S03-18)

**Look:** bokeh bed with alternating kinetic bursts. M03 variants are overlays
on a beat, never block fills. No kinetic text in the plate — real 3D kinetic
type comes from the frontier pipeline on event day.

| Plate time | Source asset window | Timeline blocks | What is shown |
|---|---|---|---|
| 0.0–12.0 s | bokeh_base t=0.0–9.0 s + last frame held 90 f | Whole segment bed | Warm bokeh, continuous |
| 1.0–2.5 s | M03a starburst t=0.0–1.5 s | S03-11 Game setup (f1650–1800) | 14 gold stars exploding along radiating lines |
| 5.0–6.5 s | M03b ring pulse t=0.0–1.5 s | S03-14 Funny reaction (f2220–2400) | Expanding concentric gold rings + sparkles |
| 9.0–10.5 s | M03c confetti t=0.0–1.5 s | S03-16 Game climax (f2580–2790) | 120 gold/red/green/cream confetti pieces |

**Text fields:** none in the plate.
**Safe zone:** none for M03 (1.5 s bursts over footage).
**Masks / transforms:** none. Bursts play full-frame, straight.
**Fallback PNGs:** `M03a_starburst.png`, `M03b_ring_pulse.png`, `M03c_confetti.png`.
**Fit notes:** the timeline says "M03" generically for three blocks — the audit
decision is applied here: **alternate variants (a/b/c) so adjacent blocks never
repeat the same burst**. M03 bursts are 1.5 s; the rest of each 5–7 s block is real
footage on event day. The bokeh hold (last frame held 3 s) is proof-only.
**Adaptive (20–60 s):** short — setup + one action + climax (20 s). Long — all
game blocks (60 s). Trim by dropping/merging action blocks; never repeat a burst
in adjacent blocks; if games footage is sparse, shrink to 20 s and shift the
time to performances (per the adaptive policy's required test).

## S04 — Performance (plate 10.0 s, 300 f) — timeline f3150–4800 (S04-19…S04-23)

**Look:** spotlight cone from top centre, thin double gold frame, twinkling
glints, dark warm edges (M04, looped). Blank winner lower-third plate — the
winner text is composed locally only after the result is confirmed.

| Plate time | Source asset window | Timeline blocks | What is shown |
|---|---|---|---|
| 0.0–10.0 s | M04 t=0.0–5.0 s, looped exactly 2× (300 f) | S04-19 Performance introduction (f3150–3300, exact 5 s fit) + start of S04-20 (f3300–4200) | Spotlight frame, continuous |
| 2.0–10.0 s | Blank lower-third plate | S04-22 Winner announcement (f4440–4620) treatment demo | Dark plate (x 360–1560, y 880–1000) with gold border, no text. Fade in 2.0–2.5 s, fade out 9.0–9.5 s. |

**Text fields:** none in the plate. The winner's name/team goes on this plate
only when confirmed on the day.
**Safe zones (audit):** dark sides x < ~500 and x > ~1450, any y. The centre
spotlight cone is bright and NOT safe for dark text — the lower-third therefore
sits on its own dark plate (alpha 205/255) with a gold border, which is the
sanctioned treatment for text inside the cone.
**Masks / transforms:** none. M04 loop point verified clean (first-vs-last mean
abs RGB diff 0.575/255); no visible seam at the 5 s loop point in this plate.
**Fallback PNG:** `M04_spotlight_frame.png`.
**Fit notes:** S04-20 (30 s) is exactly 6 loops of the 5 s asset in the timeline.
S04-22/23 (6 s each) need +1 s in the final edit (loop the first 1 s again or
hold the last frame 30 f) — this plate shows 2 loops (10 s) and does not
demonstrate the +1 s; the decision is recorded here for Claude.
**Adaptive (40–90 s):** M04 loops cleanly, so duration extends by adding 5 s
loops — short hold is one loop, long hold is as many loops as the performance
footage needs. Short — intro + 2 performance blocks + winner (40 s). Long —
full 30 s performance block + all (90 s). Trim performance blocks per team with
fair coverage — never cut a whole team silently; a missing team needs a human
decision, not a silent omission.

## S05 — Gallery (plate 8.0 s, 240 f) — timeline f4800–6150 (S05-24…S05-30)

**Look:** warm gallery transition — three gold-bordered frames drifting in
staggered over bokeh, settling by 3.5 s (M05), with blank frames in the slots.

| Plate time | Source asset window | Timeline blocks | What is shown |
|---|---|---|---|
| 0.0–5.0 s | M05 t=0.0–5.0 s (frames 0–149) | S05-24 Food and fellowship (f4800–4980) | Frames drift in (S1 from left, S2 from below, S3 from right); clean bokeh only at t=0.3 s |
| 5.0–8.0 s | M05 frame 149 held 90 f | S05-27 Birthday celebrants (f5340–5580, 8 s block) | **Audit fit decision applied:** hold frame 149 (+3 s). Frame 149 is fully settled, so holding it keeps photos visible. |
| 3.5–8.0 s | Blank frames in the 3 slots | S05-24 / S05-27 / S05-30 | Blank gold-bordered frames fade in 3.5–3.9 s and stay. See slot table below. Positions are documented here, not labelled on screen. |

**Slot usage (ledger `assets/M05_M06_slots.json`, verified):**

| Slot | Box (x, y, w, h) | Rotation | Stable frames | Frame in this plate |
|---|---|---|---|---|
| M05-S1 | 143, 346, 520×390 | 0° | 105–149 (3.50–5.00 s) | `card_M05_S1.png` at (143,346) |
| M05-S2 | 700, 343, 520×390 | 0° | 105–149 | `card_M05_S2.png` at (700,343) |
| M05-S3 | 1257, 346, 520×390 | 0° | 105–149 | `card_M05_S3.png` at (1257,346) |

**Text fields:** none. Bokeh bands above the frames (y 0–~300) and below
(y ~780–1080) are the safe text zones if a caption is ever needed.
**Masks / transforms:** none; slots are 0° so frames sit straight in the boxes.
**Critical compositing rule (audit):** the M05 placeholder plates are
**translucent** — bokeh shows faintly through them. Any photo composited into a
slot must be **fully opaque** or the bokeh will ghost through it. The blank
frames in this plate are fully opaque, demonstrating the correct treatment. Do
not composite photos before frame 105 (frames not yet settled).
**Fallback PNG:** `M05_gallery_transition.png` (= hold frame 135, t=4.5 s).
**Fit notes:** S05-24 and S05-30 (6 s) need +1 s hold; S05-27 (8 s) needs +3 s
hold. This plate demonstrates the +3 s case (the longest). Same hold-frame
technique covers the +1 s cases.
**Adaptive (20–60 s):** short — one gallery block + food (20 s). Long — all
three gallery blocks + gifts/birthdays (60 s). Hold frame 149 is the short/long
hold mechanism: +1 s (short) to +3 s (long) per block; beyond ~5 s of frozen
hold, prefer more photos/footage. If gifts/birthdays are absent: no claims or
titles, use actual fellowship if available; if the whole section is absent,
merge/omit and shorten rather than fake.

## S06 — Finale (plate 14.0 s, 420 f) — timeline f6150–7650 (S06-31…S06-36)

**Look:** 3D photo wall — six slots in staggered depths/rotations over bokeh,
fading out 7→8 s to a clean bokeh plate, then the final title over a looped
clean-bokeh endcard.

| Plate time | Source asset window | Timeline blocks | What is shown |
|---|---|---|---|
| 0.0–9.0 s | M06 t=0.0–9.0 s (frames 0–269) | S06-31…S06-34 (8 s blocks) | Wall entry (0–4 s), stable wall (4–7 s), fade-out (7–8 s), clean bokeh (8–9 s) |
| 9.0–14.0 s | M06 last 1 s (frames 240–269) looped 5× | S06-35 Grand group reveal (f7110–7410, 10 s) + S06-36 Final message (f7410–7650, 8 s) | Clean bokeh loop under the final title. Title fades in 10.5–11.3 s and holds to the end. |
| 4.0–7.0 s | Blank frames in the 6 slots | S06-31…S06-34 | Rotated blank frames, fade in 4.0–4.4 s, fade out 6.6–7.0 s. See slot table. |

**Slot usage (ledger verified):**

| Slot | Box (x, y, w, h) | Rotation | Depth | Stable frames | Frame in this plate |
|---|---|---|---|---|---|
| M06-S1 | 115, 110, 394×304 | −3° | far | 120–209 (4.00–7.00 s) | `card_M06_S1_rot.png` at (123,112) |
| M06-S2 | 556, 78, 574×439 | +2° | near | 120–209 | `card_M06_S2_rot.png` at (572,86) |
| M06-S3 | 1231, 100, 472×361 | −2° | mid | 120–209 | `card_M06_S3_rot.png` at (1244,106) |
| M06-S4 | 168, 608, 477×369 | +3° | mid | 120–209 | `card_M06_S4_rot.png` at (178,611) |
| M06-S5 | 756, 654, 390×298 | −2° | far | 120–209 | `card_M06_S5_rot.png` at (767,659) |
| M06-S6 | 1278, 590, 574×439 | +2° | near | 120–209 | `card_M06_S6_rot.png` at (1294,598) |

Frames are scaled to 92% of the ledger box, pre-rotated to the slot angle in
PIL, and centred on the box centre — so each frame sits inside its gold border
with a small margin. Real photos must be rotated to the same angles before placing.

**Text fields:** final title only — "The best gift of Christmas is being
together. / Merry Christmas 2026!" (the confirmed final title from
timeline.json). It sits over a vertical-gradient dark scrim band (y 340–780,
peak alpha 165/255) on the clean bokeh loop. No other text.
**Safe zones (audit):** inter-frame gaps during the wall (centre band y ~450–600);
**full frame clean 8.0–9.0 s** — the final message goes over this clean tail.
**Masks / transforms:** frame rotation (see table); no other transforms.
**Critical compositing rules (audit):** M06 placeholder plates are translucent —
photos must be fully opaque. Do not composite photos before frame 120 or after
frame 209 (frames fade/scale away 7→8 s).
**Fallback PNG:** `M06_photo_wall.png` (= hold frame 165, t=5.5 s).
**Fit notes:** 8 s blocks play the asset 0–8 s (entry + stable + fade-out as the
transition into the next block). S06-35 (10 s): asset 9 s + hold final frame 269
for 1 s. **S06-36 (8 s, final message): the audit's deliberate fit decision is
to use asset window t=1.0–9.0 s (trim the first 1 s) so the block ends on the
clean plate; playing 0–8 s would end mid-fade with frames still visible.**
**M06 endcard — KNOWN GAP (V2):** M06's clean last second is NOT an eight-second
endcard on its own. This plate loops the last 1 s (frames 240–269) under the
final title as the interim endcard treatment — the loop seam is checked in QC
(see QC_REPORT.md). **Phase 2/3 must build a proper looping clean-bokeh endcard**
(e.g. a dedicated 8 s clean-bokeh loop from the bokeh base, or a slow push-in on
the clean plate) so the final 8 s is living motion, not a repeated 1 s loop.
Until then, the 1 s loop in this plate is the approved interim treatment.
**Adaptive (25–50 s):** short — two wall blocks + reveal + endcard (25 s).
Long — all wall blocks with different photo sets, no repetition of the same
photos (50 s). The endcard hold/loop is the long-hold mechanism: minimum ~4 s
under the title, nominal 8 s (S06-36). If group photos are scarce, shorten the
wall and keep the endcard — preserve the opening and a meaningful closing.

## Files

- Plates: `w252f-sde-proof/segment_plates/S01_plate.mp4` …
  `S06_plate.mp4`
- Proof: `w252f-sde-proof/cinematic_proof.mp4`
- Overlays (PIL sources): `w252f-sde-proof/overlay/`
  (blank cards, two title PNGs, blank lower-third plate, proof opening card)
- Builders: `w252f-sde-proof/build_overlays.py`,
  `rotate_m06_cards.py`, `build_plates.py` (all re-runnable, no network, no cost)
- Verified assets: `w252f-sde/assets/` (local) and Drive folder
  "W252F SDE 2026-12-06 — Muse Motion Assets M01-M06"
  (folder ID `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A`)
- QC frames + report: `w252f-sde-proof/qc/`, `QC_REPORT.md`
