# W252F SDE — Editable parameters (change without re-rendering the plates)

**Rule:** everything in §1–§6 changes in Claude's local compositor or EDL —
no plate re-render. Everything in §7 needs a re-render, with the exact
command given. Plates are 1920×1080, 30 fps, SDR, silent, opaque (yuv420p,
no alpha). The final score is mixed locally; no plate carries audio.

## 1. Photo slots (M05, M06) — replaceable without re-render

- **Photo choice:** any real event photo, per slot, at any time before lock.
  Cover-crop to the inner-box aspect (~1.39; see `TRANSFORMS_AND_MASKS.md`
  §1–2). Photos must be **fully opaque** — flatten any alpha onto black
  first (the placeholder plates are translucent; bokeh ghosts through a
  non-opaque photo).
- **Placement:** hold-moment ledger boxes in `M05_M06_slots.json` (verified).
  Inside the stable range (M05 f105–149, M06 f120–209) a single placement
  per slot is correct to within ±6 px drift. Outside the stable range, drive
  the photo per-frame from the transform tables (`TRANSFORMS_AND_MASKS.md`)
  or withhold it until the frame settles.
- **Method choice:** Method R (re-render frame layers without plate+label,
  photo under the frame) or Method P (photo on top of the rendered plate) —
  see `TRANSFORMS_AND_MASKS.md` §0. Method P needs no re-render; Method R
  needs one `make_m05_m06.py` run (§7).
- **Hold extensions:** M05 blocks longer than 5 s — hold frame 149 (+1 s for
  S05-24/S05-30, +3 s for S05-27). M06 S06-35 (10 s) — hold final frame 269
  (clean bokeh) +1 s. Holding a settled frame is safe; holding a mid-entry
  frame is not.

## 2. Trim windows and safe trim points (per asset)

| Asset | Safe trims (no re-render) | Do not |
|---|---|---|
| M01 (7.0 s) | Trim the head (start at any t ≥ 0); hold the last frame +30 f to cover S01-01+S01-02 (8 s from a 7 s asset) | Do not stretch; do not loop the whole asset (the bauble drift would visibly jump) |
| M02 (0.8 s) | Place at any cut; dissolve in/out 4–10 f | Do not stretch to fill a block; it is a wipe, not a fill |
| M03a/b/c (1.5 s) | Place on any beat inside a block; trim the tail (M03a ends clean; M03b nearly clean — dissolve the last 4–6 f; M03c — cut away before the end, never hold the last frame) | Do not use all three variants in adjacent blocks; alternate a/b/c per block |
| M04 (5.0 s) | Loop freely (first == last, verified 0.575/255); S04-20 is exactly 6 loops; S04-22/23 (+1 s) — loop the first 1 s again or hold the last frame 30 f | Do not stretch; do not place dark text inside the bright centre cone |
| M05 (5.0 s) | Hold frame 149 for overruns (see §1) | Do not composite photos before f105 |
| M06 (9.0 s) | 8 s blocks play 0–8 s (entry + stable + fade as the out-transition); S06-35 hold frame 269 +1 s; **S06-36 (final message) use window t=1.0–9.0 s** so the block ends on the clean plate | Do not play 0–8 s for S06-36 — it ends mid-fade with frames visible |
| M06_ENDCARD_HOLD (8.0 s, new) | Single play for the 8 s block; trim to any shorter hold | Does not loop seamlessly (seam 25.44/255, measured) — for longer holds use M06_ENDCARD_HOLD_LOOP.mp4 (ping-pong, seam 0.00 by construction) or loop this file with a 30-frame cross-dissolve at the join | Do not stretch; do not place text outside the scrimmed title zone (§4) |
| M06_ENDCARD_HOLD_LOOP (8.0 s, new) | Loop freely (seam measured 0.30/255 after encode — source frames identical, the 0.30 is H.264 noise, invisible); trim to any shorter hold | Turnaround repeats base frame 119 once and reverses drift direction (reads as a gentle breathe) | Do not stretch |

## 3. M01 title zone — scrim (measured, not guessed)

M01 mid-frame (t=3.5 s) luminance, measured from the final: overall mean
L 69.2; centre title band (y 380–700) mean L **74.1**; top band (y 0–200)
mean L 97.1; bottom band (y 880–1080) mean L 40.3; darkest 10% of the
centre band L 13.2. There is **no clean title zone** — baubles and foliage
fill the frame and the centre is the brightest part.

**Scrim spec (local compositor, no re-render):** rounded-rectangle scrim
behind the title block, centred (x 240–1680, y 380–720), black at **60%
opacity** with a soft edge (Gaussian blur ≈ 60 px). At 60% the centre-band
background drops from L≈74 to L≈30, giving gold hero text (#D4AF37) roughly
8:1 contrast (vs ~4:1 bare). Add a 2 px dark outline (or soft drop shadow,
offset 0/4 px, blur 8 px) on the type itself. Alternative: place the title
as a lower-third in the darker bottom band (L 40.3) with only a 30% scrim —
use only if the director prefers the title low.

## 4. M04 text zones

- **Safe for dark text:** the dark sides, x < ~500 and x > ~1450, any y.
- **Centre cone (bright, widening downward from top centre):** light text
  only, with shadow, or a dark plate behind the text. A winner lower-third
  inside the cone needs a dark plate (black 55–65%, rounded rect, soft edge)
  or it will wash out.
- **No text baked into M04** — all award/winner text is composed locally,
  after the winner is verified. Never bake an unconfirmed name.

## 5. Title treatment — frontier parameters for Claude's local compositor

The plates carry **no 3D type** (by design — M01 is a background, M04 a
blank frame). The frontier standard (frontier §1.5) must be met by the
local compositor. Parameters, verbatim from the frontier spec:

- **Hero words (names, event title):** gold foil, Anton. **Supporting
  words:** glossy candy (ivory, teal, pink, red) or neon glass (cyan, pink,
  yellow), Poppins ExtraBold. Studio-environment lighting so letters glint.
- **Entrance:** each word flies in from deep in the scene (z ≈ −2,400 to
  −3,600) along a curved path. True motion blur from averaging **8–10
  subframes** over a ¾-frame shutter. Lands with an overshoot pop
  (scale 0.6 → 1.15 → 1) and a small rotation settle, over **0.42 s**.
- **Hold:** gentle idle sway (±6 px, ±0.1 rad) to keep glints alive.
- **Exit:** **0.28 s** whip toward the camera with blur, **never a plain
  fade**.
- **Layout:** words never cover a face (reserve the face box per frame);
  the hero word may sit **behind** the person (composited under the person
  cut-out) and must stay at least 92% visible. **Gold on gold is a known
  weak spot** — gold names over bright gold lanterns blend in; add a darker
  edge or move the word.
- **Timing:** every word timed to the sung/spoken word; left to right, top
  to bottom; each word in on its own beat; each line leaves before the next
  lands.
- **Transitions:** 4–10 frame dissolves between scenes; no dip-to-black
  flashes (they "blink" on a projector). **Ending:** music fades over
  ~3.4 s with a reverb tail; final card holds 2 s longer and fades to black
  over 1.9 s with the music; audio silent by the last frame.
- **Master:** 1920×1080, 30 fps, H.264 CRF 17, AAC 256k, 48 kHz; loudness
  −16 to −14 LUFS integrated, ≤ −1 dBTP (venue sound check governs).

**Font availability note (this VM):** Anton and Poppins are **not
installed** here (checked with `fc-list`, 4 Dec). The Phase 2 proof uses
Noto Sans Bold as the closest available stand-in and marks the gap. The
event-day compositor must have Anton + Poppins ExtraBold installed, or the
hero type will not match the frontier. DejaVu Sans Bold is also available
as a fallback.

## 6. Section budgets and duration independence (adaptive policy)

Nominal timeline 255 s (7650 f); 210 s fallback (6300 f); shorter only with
director approval. Soft section budgets — S01 12–20 s (nominal 20),
S02 15–40 (35), S03 20–60 (50), S04 40–90 (55), S05 20–60 (45),
S06 25–50 (50). All assets above support independent use, short/long holds
and safe trims (§2), so Claude may shorten, expand, merge or omit optional
sections without re-rendering graphics. Transitions consume their allocated
budget (M02 0.8 s, M03 1.5 s sit *inside* their block's budget — never
append length). No padding to fill a target; no frozen frames as filler.

## 7. What requires a re-render (and the exact command)

| Change | Command (from `source/scripts/`) | Notes |
|---|---|---|
| Slot geometry, rotation, delays, drift, entry paths (M05/M06) | Edit `M05_SLOTS` / `M06_SLOTS` in `make_m05_m06.py`, then `python3 make_m05_m06.py` | Rebuilds M05, M06, PNGs and the slot ledger. ~5 min. Re-run `verify_slots.py` after. |
| Frame art without plate+label (Method R) | Edit `make_photo_frame` in `make_m05_m06.py` (skip the dark plate + label), then `python3 make_m05_m06.py` | Keeps border, mat, shadow. Photos go under the frame layer. |
| Burst / transition behaviour (M02/M03) or spotlight frame (M04) | Edit `make_assets.py`, then `python3 make_assets.py [m02 m03a m03b m03c m04]` | Deterministic seed 42 — same inputs give the same outputs. Budget ~5 min, measure. |
| Bokeh base replacement | Replace `source/assets/bokeh_base.mp4` (must be 1920×1080, 30 fps), then `python3 make_m05_m06.py` | Base frames re-extract to `/tmp/w252f_base_frames/` automatically. |
| Slot ledger only | `python3 make_m05_m06.py ledger` | Rebuilds `M05_M06_slots.json` from the placement functions. |
| M01 | **Cannot be re-rendered procedurally.** Its source is the raw AI file (see `SOURCE_INVENTORY.md`). A new M01 needs a new AI generation (not authorized in this phase) or a different opening plate. | — |
| Endcard hold | Re-derive from `bokeh_base.mp4` (see `PHASE2_NOTES.md` §build) — no generator change needed. | The hold is a straight 8.0 s trim, not a render. |
