# W252F SDE — Modular Compositions (unified spec for Claude)

**Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Status:** pre-event package, 5 Dec 2026. All numbers below are measured, not
assumed. Sources: the 4 Dec audit (`animations/VERIFIED_ASSET_MANIFEST.md`,
`animations/AUDIT_NOTES.md`), Phase 2 (`animations/TRANSFORMS_AND_MASKS.md`,
`animations/EDITABLE_PARAMETERS.md`, `animations/DEFICIENCY_REVIEW.md`),
the proof plates (`compositions/COMPOSITIONS.md`, `compositions/QC_REPORT.md`),
`timeline.json` v2026-12-04-draft and the adaptive policy
(`Same Day Edit/preflight/ADAPTIVE_EDITORIAL_POLICY.md`, `adaptive_policy.json`).
**Timeline is a draft** — re-map block IDs and frame ranges against the locked
timeline before the event.
**Cost:** $0. No paid generation. No plate was regenerated for this spec.

**The one rule that governs this whole package:** every composition works
independently of the exact final duration. The nominal timeline is 4:15
(255 s, 7650 frames), but Claude may shorten, expand, merge or omit optional
sections. No composition depends on a section being exactly its nominal length.
Transitions consume their allocated budget — never append length. No padding
to fill a target; no frozen frames as filler.

## 1. Editable event titles

Titles are **never baked into the motion assets**. M01 is a background plate;
M04 is a blank frame. All title text is composed locally by Claude's
compositor at title time, using the frontier parameters below.

### 1.1 M01 title zone — scrim spec (measured, not guessed)

M01 mid-frame (t=3.5 s) luminance, measured from the final: overall mean L
69.2; centre title band (y 380–700) mean L **74.1**; top band (y 0–200) mean
L 97.1; bottom band (y 880–1080) mean L 40.3. There is **no clean title
zone** — baubles and foliage fill the frame and the centre is the brightest
part. Bare gold text on L≈74 fails the frontier's readable-contrast bar
(~4:1).

**Scrim (local compositor, no re-render):** rounded-rectangle scrim behind the
title block, centred (x 240–1680, y 380–720), black at **60% opacity** with a
soft edge (Gaussian blur ≈ 60 px). At 60% the centre-band background drops
from L≈74 to L≈30, giving gold hero text (#D4AF37) roughly **8:1 contrast**.
Add a 2 px dark outline (or soft drop shadow, offset 0/4 px, blur 8 px) on
the type itself. The S01 plate demonstrates this with a vertical-gradient
dark scrim band (y 360–760, peak alpha 175/255) plus a 4 px dark stroke.
Alternative: place the title as a lower-third in the darker bottom band
(L 40.3) with only a 30% scrim — use only if the director prefers the title
low. **Gold on gold is a known weak spot** — gold names over bright gold
lanterns blend in; check the title against the brightest M01 frames (one
bauble sits behind "PINOY" at 11.0 s in the S01 plate; it stays legible via
scrim + stroke).

### 1.2 Frontier title treatment (parameters for the local compositor)

From `FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md` §1.5, verbatim substance:

- **Hero words** (names, event title): gold foil, **Anton**.
- **Supporting words:** glossy candy (ivory, teal, pink, red) or neon glass
  (cyan, pink, yellow), **Poppins ExtraBold**. Studio-environment lighting so
  letters glint.
- **Entrance:** each word flies in from deep in the scene (z ≈ −2,400 to
  −3,600) along a curved path. True motion blur from averaging **8–10
  subframes** over a ¾-frame shutter. Lands with an overshoot pop
  (scale 0.6 → 1.15 → 1) and a small rotation settle, over **0.42 s**.
- **Hold:** gentle idle sway (±6 px, ±0.1 rad) to keep glints alive.
- **Exit:** **0.28 s** whip toward the camera with blur, **never a plain
  fade**.
- **Layout:** words never cover a face (reserve the face box per frame); the
  hero word may sit **behind** the person (composited under the person
  cut-out) and must stay at least 92% visible.
- **Timing:** every word timed to the sung/spoken word; left to right, top to
  bottom; each word in on its own beat; each line leaves before the next
  lands.
- **Transitions:** 4–10 frame dissolves between scenes; no dip-to-black
  flashes (they "blink" on a projector).
- **Ending:** music fades over ~3.4 s with a reverb tail; final card holds
  2 s longer and fades to black over 1.9 s with the music; audio silent by
  the last frame.
- **Master:** 1920×1080, 30 fps, H.264 CRF 17, AAC 256k, 48 kHz; loudness
  −16 to −14 LUFS integrated, ≤ −1 dBTP (venue sound check governs).

**Font gap (open blocker):** Anton and Poppins ExtraBold are **not
installed** on the build VM (`fc-list` checked 4 Dec). The Phase 2 proof and
the S01/S06 plates use flat gold PIL type (Noto Sans Bold / DejaVu Sans Bold
stand-ins) as a layout/scrim proof only. **The event-day compositor must
have Anton + Poppins ExtraBold installed**, or hero type will not match the
frontier. True extruded 3D type needs the birthday pipeline (`drive_full.js`
+ Three.js + headless Chromium), which is not set up on this VM — it is
Claude's compositor step, not a plate defect. Do not claim the proof's flat
gold title is frontier 3D type.

### 1.3 Confirmed texts (the only words that may appear)

- **S01 event title:** "PASKONG PINOY / REMIX / CHRISTMAS PARTY 2026"
  (confirmed event name).
- **S06 final title:** "The best gift of Christmas is being together.
  Merry Christmas 2026!" (confirmed final title from `timeline.json`).
- Nothing else is confirmed. No winner names, team names, or celebrant names
  go in until confirmed on the day, by a human.

## 2. Reusable transitions

All transition assets are opaque full-frame plates on the same warm-dark
background. They carry **no alpha** — use as a full-frame wipe over a cut or
a screen/add blend over footage. Never place one bare over footage expecting
transparency; the plate will black out the footage under it.

### 2.1 M02 — parol transition (0.8 s, 24 frames)

- Envelope: 0 until t=0.12 s, ignite to 1 by 0.25 s, hold, fade 0.55→0.72 s,
  0 after 0.72 s. Star scale 0.35→1.10 over 0.12→0.45 s; ring radius
  60→940 px; 16 rays, length 100→900 px; 10 sparkles at peak.
- **Starts and ends perfectly clean** (first and last frames 0.00% of pixels
  differ from the background; mean L 12.1). Safe to cut in and out, or
  dissolve in/out 4–10 frames.
- **Do not stretch to fill a block** — it is a wipe, not a fill. Place at any
  cut; it sits inside the block's budget.

### 2.2 M03 — kinetic bursts (1.5 s each, 45 frames)

Overlays on a beat inside a 5–7 s block, **never block fills**. Alternate
variants (a/b/c) so adjacent blocks never repeat the same burst. Do not use
all three variants in adjacent blocks.

| Variant | Behaviour | Start frame | End frame | Use |
|---|---|---|---|---|
| M03a starburst | Central flash (full at t≈0, gone by ~0.8 s); 14 stars explode outward 480–1,050 px/s, rotating ±160°/s; stars + radiating lines fade out 0.9–1.5 s | Flash on (12.33% of pixels differ from BG) — **not clean** | Clean (0.00% differ, mean L 12.2) | Cut in on the flash; ends clean, safe to cut away or dissolve out |
| M03b ring pulse | Centre glow breathing; 3 concentric rings staggered at 0 / 0.45 / 0.9 s, each expanding 50→1,030 px over 1.1 s and fading; 24 twinkling sparkles throughout | Glow + sparkles (1.12% differ) — **not clean** | Nearly clean (0.70% differ, mean L 15.6) — faint third-ring remnant + sparkles | Dissolve out over the last 4–6 frames, or cut under the next shot; do not hold the last frame |
| M03c confetti | 120 pieces (gold/red/green/cream, rect/circle/tri/diamond) fall 450–950 px/s with sway and rotation; no fade-out | Pieces already falling | **Not clean** (1.7% differ, confetti across the full frame — eye-confirmed) | Cut away before the end or fade under the next shot; never hold the last frame |

**Lesson (verified in proof QC):** ffmpeg's `overlay` consumes its second
input in lockstep with the main stream from t=0, even while `enable` is off.
A burst trimmed to 45 frames and enabled at t=1.0 s was already at frame 30
when it first appeared. **Any finite video overlay with a delayed `enable`
window must be timestamp-shifted to its window start** (`setpts=PTS+<start>/TB`).
`enable` alone does not re-time the overlay input. Static PNG overlays are
unaffected (every frame identical). See `delivery/LESSONS_LEARNED.md`.

## 3. Short and long holds

"Short hold" = the minimum hold that still reads. "Long hold" = how far a
hold can stretch before it goes stale. **Prefer real material over frozen
frames** — frozen frames are never filler. Holding a settled frame is safe;
holding a mid-entry frame is not.

| Asset / hold | Short hold | Long hold | Notes |
|---|---|---|---|
| M01 tail | Hold last frame 30 f (+1 s) | +2 s max (S01 title block) | Covers S01-01+S01-02 (8 s from a 7 s asset). Do not loop the whole asset — the bauble drift would visibly jump. Do not stretch. |
| M04 spotlight (5.0 s) | 1 loop (5 s) | As many loops as the performance footage needs | Loop verified clean (first-vs-last mean abs RGB diff 0.575/255). S04-20 (30 s) is exactly 6 loops. S04-22/23 (+1 s): loop the first 1 s again or hold the last frame 30 f. |
| M05 hold frame 149 | +1 s (S05-24, S05-30) | +3 s (S05-27) | Frame 149 is fully settled, so holding keeps photos visible. Beyond ~5 s of frozen hold, prefer more photos/footage. |
| M06 hold frame 269 (clean bokeh) | +1 s (S06-35, 10 s block) | See endcard below | Asset 9 s + hold final frame 269 for 1 s. |
| M06 endcard hold (8.0 s, straight trim of `bokeh_base.mp4` frames 0–239) | Trim to any shorter hold | Single play only | **Does NOT loop seamlessly** — straight-trim loop seam measured 25.44/255. For longer holds use the ping-pong loop. |
| M06 endcard hold loop (8.0 s, ping-pong) | Trim to any shorter hold | Loop freely | Seam measured 0.30/255 after encode (source frames identical; 0.30 is H.264 noise, invisible). Turnaround repeats base frame 119 once and reverses drift direction (reads as a gentle breathe). |
| S02/S03 bokeh beds | Proof-only holds (last frame +1 s / +3 s) | — | On event day the S02/S03 bed is real footage, not a hold. The holds in the plates are proof-only devices. |

## 4. Replaceable photo slots (9 slots: M05 × 3, M06 × 6)

### 4.1 The governing rule

**There is no tracking mask.** The slot ledger (`M05_M06_slots.json`)
supplies **outer hold-frame boxes only** — the axis-aligned bounding box of
the rotated gold frame at the hold moment. During entry the slots move a long
way from those boxes (M05-S1 starts 1,150 px off-screen left; M06 slots
start at 0.72× scale, pushed 38% outward from frame centre). A photo pasted
once into a ledger box will **not** follow the frame while it flies in — it
will sit static while the frame moves around it.

Two correct integration methods (pick one per asset):

- **Method R (recommended for the final): re-render the frame layers without
  the dark plate + label.** In `make_photo_frame`, skip the dark translucent
  inner plate and the "PHOTO SLOT N" label, keeping the gold border, cream
  mat and drop shadow. Then composite each real photo **under** the frame
  layer, at the inner-photo box, rotated by the slot angle, driven per-frame
  by the same functions (`m05_center` / `m06_center_scale`). The photo then
  rides the exact transform the placeholder rode. Re-render command:
  `python3 make_m05_m06.py` (see `animations/SOURCE_INVENTORY.md`).
- **Method P (no re-render fallback): photo on top.** Composite the real
  photo **over** the rendered plate, at the inner-photo box for that frame,
  rotated by the slot angle, fully opaque. The photo (opaque, exactly the
  inner-plate footprint) covers the dark translucent plate completely. This
  works only if the photo is placed per-frame using the transform tables in
  `animations/TRANSFORMS_AND_MASKS.md` — a single hold-frame placement is
  correct only inside the stable range (M05 f105–149, M06 f120–209). Outside
  the stable range the photo must follow the entry/exit tables or be
  withheld (alpha 0) until the frame settles.

**Never** composite a photo before the frame's entry is complete, and never
after its fade-out starts. **Never** use the placeholder frames themselves
(with "PHOTO SLOT N" labels) in the final edit.

### 4.2 M05 — gallery transition (5.0 s, 150 frames)

Three 520×390 frames, rotation 0°, centres y=540. Entry `ease_out_cubic`,
settled by t=3.5 s (f105). Post-settle drift x ±3 px (6 s period), y ±2 px
(7 s period), per-slot phase. **Stable frames 105–149 (3.50–5.00 s). Hold
frame 135 (t=4.5 s).** At t=0.3 s no frames are visible yet (clean bokeh
only). Entry directions: S1 from the left, S2 from below, S3 from the right.

| Slot | Hold box (x, y, w, h) | Inner photo box | Aspect |
|---|---|---|---|
| M05-S1 | 143, 346, 520×390 | 169, 372, 468×338 | 1.385 |
| M05-S2 | 700, 343, 520×390 | 726, 369, 468×338 | 1.385 |
| M05-S3 | 1257, 346, 520×390 | 1283, 372, 468×338 | 1.385 |

Inner plate = frame inset 26 px on each side (gold border 10 px + cream mat
16 px). Full per-frame tables (entry, mid-entry, settle, hold, end) are in
`animations/TRANSFORMS_AND_MASKS.md` §1; re-produce them with
`scripts/probe_transforms.py`.

### 4.3 M06 — photo wall (9.0 s, 270 frames)

Six slots, staggered depths (larger = nearer), rotations ±2–3°. Entry
`ease_out_cubic`, scale 0.72→1.00, centre pushed outward from frame centre
by `1 + 0.38 × (1 − p)`, alpha `smoothstep(delay, delay + 0.6)`. Settled by
t=4.0 s (f120). Post-settle drift scales with depth (near 6.0, mid 4.0, far
2.5). Fade-out t=7.0→8.0 s: scale ×(1 − 0.08q), alpha ×(1 − q). **Stable
frames 120–209 (4.00–7.00 s). Hold frame 165 (t=5.5 s). Clean bokeh
8.0–9.0 s** (no frames, no text).

| Slot | Hold box (x, y, w, h) | Rotation | Depth | Inner photo box (hold) | Aspect |
|---|---|---|---|---|---|
| M06-S1 | 115, 110, 394×304 | −3° | far | 148, 146, 328×233 | 1.408 |
| M06-S2 | 556, 78, 574×439 | +2° | near | 589, 113, 508×368 | 1.380 |
| M06-S3 | 1231, 100, 472×361 | −2° | mid | 1263, 133, 408×293 | 1.392 |
| M06-S4 | 168, 608, 477×369 | +3° | mid | 203, 646, 408×293 | 1.392 |
| M06-S5 | 756, 654, 390×298 | −2° | far | 787, 687, 328×233 | 1.408 |
| M06-S6 | 1278, 590, 574×439 | +2° | near | 1311, 625, 508×368 | 1.380 |

Full per-frame tables (entry, mid-entry, settle, hold, fade start, mid-fade,
end) are in `animations/TRANSFORMS_AND_MASKS.md` §2. During the fade
(7.0–8.0 s) the photo must fade and shrink with the frame — or be withheld
from f210 onward and let the wall fade to clean bokeh.

### 4.4 Photo source guidance (all slots)

- **Cover-crop to the inner-box aspect (~1.39).** A 16:9 landscape photo
  loses ~22% of its width (crop the sides, keep faces centred). A 4:3 photo
  loses ~4% top/bottom. A portrait photo loses heavily — do not use portrait
  sources in these landscape slots without a deliberate crop decision.
- **Photos must be fully opaque.** The placeholder plates are translucent
  (plate fill (28,14,10, alpha 215)); bokeh ghosts through a non-opaque
  photo. Flatten any source alpha onto black first.
- **Pick open-eye, well-exposed photos** (frontier rules 1–3: likeness, no
  closed eyes, per-person exposure lift where needed).
- **Composite against the ledger box at the hold moment** (M05: frame 135,
  t=4.5 s; M06: frame 165, t=5.5 s). Small parallax drift (≤6 px) applies
  inside the stable range — composite at the hold frame and hold the photo
  still; do not track the drift.
- The proof plates use blank opaque cards at 92% of the ledger box
  (pre-rotated to the slot angle in PIL, centred on the box centre) — a real
  photo replaces each card wholesale. The asset's own gold border peeks
  ~16 px around each 92%-scaled card and reads as a double gold edge, not a
  defect; it does not carry forward to real photos.

## 5. Replaceable video slots

Most timeline blocks are real footage on the day — the motion assets only
cover the graphic moments. Blocks whose asset is "none" in `timeline.json`
take video (or photo, per the adaptive fallback chain):

- **S02-06…S02-09** (hugs, smiles, outfits, group greetings) — real
  arrivals/greetings footage. The S02 plate's bokeh bed + two blank footage
  frames (640×360 at (200,380) and (1080,380)) are position markers only.
- **S03-12/13/15/17** (action sequences, crowd laughter, high fives) — real
  game footage. M03 bursts sit on a beat inside these blocks; the rest of
  each 5–7 s block is footage.
- **S04-21** (audience and judges) — real reactions; no scorecards visible.
- **S05-25/26/28/29** (gift exchange, gift reactions, birthday singing,
  faith/candlelight) — real footage; M05 covers the gallery blocks only.
- **Non-asset portions of M02/M03 blocks** (e.g. the remaining 4.2 s of
  S01-03 after the 0.8 s wipe; the footage around each 1.5 s burst).

**Safe trim windows:** filming brief is 5–12 s per clip with 1 s handles
before and after the action (`Same Day Edit/2026-12-06_FILMING_AND_PRE_AWARDS_PLAN.md`).
Trim to the action, keep clean full words, never cut mid-word, preserve
natural action handles. Long editorial blocks split into 2–4 s internal shots
where appropriate. No out-of-bounds trims (source trim in seconds, timeline
in integer frames; reject any trim outside the source).

## 6. Editable performance and award titles (M04)

M04 is a 5.0 s loopable spotlight frame (spotlight cone from top centre,
thin double gold frame border at 26 px and 40 px, 28 sparkles; loop verified
clean, first-vs-last mean abs RGB diff 0.575/255). It carries **no text**.

- **Safe for dark text:** the dark sides, x < ~500 and x > ~1450, any y.
- **Centre cone (bright, widening downward from top centre):** light text
  only, with shadow, or a dark plate behind the text. A winner lower-third
  inside the cone needs a dark plate (black 55–65%, rounded rect, soft edge)
  or it will wash out. The S04 plate demonstrates the sanctioned treatment:
  a blank dark lower-third plate (x 360–1560, y 880–1000, alpha 205/255)
  with a gold border, no text.
- **No text baked into M04** — all award/winner text is composed locally,
  after the winner is verified. Never bake an unconfirmed name.
- **Fit:** S04-20 (30 s) is exactly 6 loops. S04-22/23 (6 s each) need +1 s
  (loop the first 1 s again or hold the last frame 30 f). S04-19 (5 s) is an
  exact 1-loop fit.

## 7. Flexible closing compositions (S06)

The closing is a three-stage composition, all from verified assets:

1. **Wall (0–8 s of the block):** M06 0–8 s — entry (0–4 s), stable wall
   (4–7 s, photos in the 6 slots per §4.3), fade-out (7–8 s) as the
   transition into the next block. 8 s blocks play the asset 0–8 s.
2. **Reveal (S06-35, 10 s):** asset 9 s + hold final frame 269 (clean bokeh)
   for 1 s.
3. **Final message (S06-36, 8 s):** **use asset window t=1.0–9.0 s** (trim
   the first 1 s) so the block ends on the clean plate. Playing 0–8 s would
   end mid-fade with frames still visible. The final title sits over the
   clean bokeh tail with a scrim band (S06 plate: vertical-gradient dark
   scrim y 340–780, peak alpha 165/255; Phase 2 proof: 60% black
   rounded-rect scrim, three lines — "The best gift of Christmas is"
   cream 62 px, "being together." gold 118 px, "Merry Christmas 2026!"
   gold 96 px, scale-in 0.85→1.03→1.0 over 0.42 s, idle sway ±4/±3 px,
   1.9 s fade to black).
4. **Endcard (if the closing needs more than the M06 tail):** the M06
   endcard hold (8.0 s straight trim) or the ping-pong loop (seam 0.30/255)
   — see §3. The endcard is the long-hold mechanism: minimum ~4 s under
   the title, nominal 8 s (S06-36). If group photos are scarce, shorten the
   wall and keep the endcard — preserve the opening and a meaningful
   closing.
5. **Soft ending (frontier §1.12):** music fades over ~3.4 s with a reverb
   tail; final card holds 2 s longer and fades to black over 1.9 s with the
   music; audio silent by the last frame. **Never end abruptly.**

## 8. Static fallbacks

If a video fails to play on the venue machine, hold the matching static PNG
(1920×1080) as a still. All eight are in the motion-asset Drive folder
(folder ID `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A`); hashes in
`animations/VERIFIED_ASSET_MANIFEST.md`.

| PNG | Content | Use when |
|---|---|---|
| `M01_gold_opening.png` | Mid frame (t=3.5 s), byte-identical to extracted frame | M01 video fails; hold as the opening still under the title (with the §1.1 scrim) |
| `M02_parol_transition.png` | Parol star at peak | M02 video fails; a still star frame is a poor substitute for a wipe — prefer cutting directly, or hold briefly as a transition card |
| `M03a_starburst.png` | Starburst at peak | M03a video fails; hold as a 1–2 s accent still, then cut |
| `M03b_ring_pulse.png` | Ring pulse mid-burst | M03b video fails; hold as a 1–2 s accent still, then cut |
| `M03c_confetti.png` | Confetti mid-fall | M03c video fails; hold as a 1–2 s accent still, then cut |
| `M04_spotlight_frame.png` | Spotlight frame (mid) | M04 video fails; hold as the performance/award still under the lower-third |
| `M05_gallery_transition.png` | Hold frame 135 (t=4.5 s) | M05 video fails; hold as the gallery still (photos already composited at the hold moment stay correct) |
| `M06_photo_wall.png` | Hold frame 165 (t=5.5 s) | M06 video fails; hold as the photo-wall still (photos already composited at the hold moment stay correct) |
| `bokeh_base.png` | Warm golden bokeh (mid frame) | S02/S03 bed fails; **local only, NOT on Drive** — upload to the delivery folder if the venue machine needs it |

**Fallback rule:** a still is a still — never stretch a fallback PNG into a
long hold to fake motion. If the video fails, use the still for its block,
then move on.

## 9. Safe trim points and duration ranges (adaptive policy)

From `adaptive_policy.json` v1.0 (post-awards recap). Bounds are **soft, not
quotas**; an absent optional section may be merged or omitted with a logged
reason, even below its soft minimum. Preferred total **255 s** (7650 f);
fallback **210 s** (6300 f); shorter only with director approval. Preserve
the opening and a meaningful closing, fair coverage of all confirmed teams,
and factual context. Never increase a confirmed locked section without
explicit director unlock and a deadline check.

| Segment | Range | Nominal | What sets the duration |
|---|---|---|---|
| S01 Opening | 12–20 s | 20 s | M01 (7 s) + M02 wipe + title block |
| S02 Fellowship | 15–40 s | 35 s | Real arrivals/greetings footage available |
| S03 Games | 20–60 s | 50 s | Real game footage available |
| S04 Performance | 40–90 s | 55 s | Real performance footage; M04 loops cleanly |
| S05 Gallery / gifts / birthdays | 20–60 s | 45 s | Real photos + food/gift footage available |
| S06 Finale | 25–50 s | 50 s | Real group photos + endcard hold |

**Per-segment safe trims (no re-render):**

- **S01 (12–20 s):** short — drop the 1 s M01 tail hold, cut S01-03 to the
  0.8 s wipe only, title block 4 s (12 s). Long — nominal 20 s as mapped.
  The title block can hold its last frame +2 s; beyond that, extend with
  real decor footage, not a frozen frame.
- **S02 (15–40 s):** duration driven entirely by real footage. Short — wipes
  + minimal greetings (15 s). Long — full fellowship coverage (40 s). Trim by
  dropping/merging greeting blocks; never pad with frozen bokeh.
- **S03 (20–60 s):** short — setup + one action + climax (20 s). Long — all
  game blocks (60 s). Trim by dropping/merging action blocks; never repeat a
  burst in adjacent blocks; if games footage is sparse, shrink to 20 s and
  shift the time to performances (per the adaptive policy's required test).
- **S04 (40–90 s):** M04 loops cleanly, so duration extends by adding 5 s
  loops — short hold is one loop, long hold is as many loops as the
  performance footage needs. Short — intro + 2 performance blocks + winner
  (40 s). Long — full 30 s performance block + all (90 s). Trim performance
  blocks per team with fair coverage — never cut a whole team silently; a
  missing team needs a human decision, not a silent omission.
- **S05 (20–60 s):** short — one gallery block + food (20 s). Long — all
  three gallery blocks + gifts/birthdays (60 s). Hold frame 149 is the
  short/long hold mechanism: +1 s (short) to +3 s (long) per block; beyond
  ~5 s of frozen hold, prefer more photos/footage. If gifts/birthdays are
  absent: no claims or titles, use actual fellowship if available; if the
  whole section is absent, merge/omit and shorten rather than fake.
- **S06 (25–50 s):** short — two wall blocks + reveal + endcard (25 s).
  Long — all wall blocks with different photo sets, no repetition of the
  same photos (50 s). The endcard hold/loop is the long-hold mechanism:
  minimum ~4 s under the title, nominal 8 s (S06-36).

**Fallback chain (adaptive policy, in order):** (1) alternate approved angle
of the same moment; (2) different authentic moment serving the same
editorial intent; (3) approved event photo or natural audio with a truthful
visual; (4) merge or shorten an optional block; (5) redistribute unlocked
duration to stronger relevant material; (6) shorten the total and notify
the director. **Hard constraints (never lowered to meet duration):**
consent and privacy; authentic event and correct context; verified team and
winner facts; fair coverage of confirmed performance teams; no winner reveal
in pre-awards mode; no unresolved placeholders; no fabrication or misleading
reaction pairing; no out-of-bounds trims; no duplicate padding; director
final approval.

## 10. How the plates prove this spec

The six segment plates (`compositions/COMPOSITIONS.md`) demonstrate every
fit decision in this document against the draft timeline: the M01 30-frame
tail hold, the M02 wipe placement, the M03 a/b/c alternation, the M04
2-loop demo (S04-20 is exactly 6 loops in the final), the M05 hold-frame-149
extensions (+1 s / +3 s), the M06 0–8 s block play, the S06-36 t=1.0–9.0 s
window, and the 1 s clean-bokeh loop as the interim endcard (superseded by
the Phase 2 endcard hold/loop — see §3 and §7). The cinematic proof stitches
one 5 s excerpt per segment with 9-frame dissolves (inside the frontier's
4–10 frame rule). **Fit decisions already applied in the plates are not to
be re-decided; verify them against the locked timeline instead.**
