# W252F Paskong Pinoy Remix SDE — Cinematic Proof Notes

**Proof file:** `w252f-sde-proof/cinematic_proof.mp4`
**Plates:** `w252f-sde-proof/segment_plates/S01_plate.mp4` … `S06_plate.mp4`
**Built:** 4 Dec 2026, procedural ffmpeg/PIL only. $0 spent, no paid credits,
no Flow/Veo/iMini/Suno, no regeneration of M01–M06.
**Spec:** 1920×1080, 30 fps CFR, H.264 CRF 17, yuv420p, SDR, faststart, **silent**
(no audio track — the score is mixed separately on event day).
**Timeline:** `timeline.json` v2026-12-04-draft — nominal reference, NOT a
mandatory final EDL (adaptive policy: preferred total 255 s, 210 s fallback;
per-segment ranges in `COMPOSITIONS.md`).

## Proof identification

The proof is identified as temporary material by **ONE opening title card**
(2 s, full frame): "CINEMATIC PROOF — TEMPORARY PLACEHOLDER MATERIAL —
NOT EVENT FOOTAGE". There are **no labels burned into the plates or into any
placeholder frame** — the plates are clean modular compositions, and this
document is the record of what is placeholder. The two title texts visible in
the proof (S01 event title, S06 final title) are the confirmed texts, not
placeholder labels.

## What the proof shows (30.2 s, 906 frames)

A 2-second opening card, then six 5-second excerpts, one per segment, in
timeline order, joined by 9-frame (0.3 s) cross-dissolves — inside the frontier
rule of 4–10 frame dissolves, with no dip-to-black.

| # | Proof time | Source excerpt | What you see |
|---|---|---|---|
| 0 | 0.0–2.0 s | Opening card | "CINEMATIC PROOF — TEMPORARY PLACEHOLDER MATERIAL — NOT EVENT FOOTAGE" |
| 1 | 1.7–6.7 s | S01_plate t=8.8–13.8 s | M01 gold opening with the scrimmed event title "PASKONG PINOY / REMIX / CHRISTMAS PARTY 2026" fading in |
| 2 | 6.4–11.4 s | S02_plate t=2.5–7.5 s | Warm bokeh with two blank gold-bordered footage frames |
| 3 | 11.1–16.1 s | S03_plate t=0.8–5.8 s | M03a starburst at the beat over bokeh |
| 4 | 15.8–20.8 s | S04_plate t=2.0–7.0 s | M04 spotlight loop with the blank winner lower-third plate |
| 5 | 20.5–25.5 s | S05_plate t=3.0–8.0 s | M05 gallery with three blank frames settled in their slots |
| 6 | 25.2–30.2 s | S06_plate t=9.0–14.0 s | M06 clean-bokeh loop with the final title fading in: "The best gift of Christmas is being together. Merry Christmas 2026!" |

Dissolve midpoints (for QC): 1.85 s, 6.55 s, 11.25 s, 15.95 s, 20.65 s, 25.35 s.
The proof opens on the M01 title zone and ends on the clean bokeh with the
final title — exactly the arc of the full edit.

## What is placeholder (everything that is not a verified asset)

| Placeholder element | Where | What replaces it on event day |
|---|---|---|
| Opening title card | Proof §0, 0.0–2.0 s | Removed entirely (proof identification only) |
| Event title "PASKONG PINOY REMIX / CHRISTMAS PARTY 2026" | S01 plate + proof §1 | Real 3D kinetic title from the frontier pipeline (same words — the confirmed event name; scrim treatment stays) |
| Blank footage frames | S02 plate + proof §2 | Real event footage (arrivals, hugs, greetings). Frames are position markers only. |
| (No kinetic text in the plate) | S03 plate + proof §3 | Real 3D kinetic type, timed to the game beats, per the frontier pipeline |
| Blank winner lower-third plate | S04 plate + proof §4 | Winner's real name/team, composed locally on the dark plate, only after the result is confirmed |
| Blank frames in the 3 gallery slots | S05 plate + proof §5 | Real event photos, fully opaque, 0° rotation, composited frames 105–149+hold |
| Blank frames in the 6 wall slots | S06 plate | Real event photos, fully opaque, rotated to the ledger angles, composited frames 120–209 |
| Final title text | S06 plate + proof §6 | Same confirmed words, rendered as real 3D type (scrim treatment stays) |
| Bokeh beds + held last frames (S02/S03/S05) and the 1 s clean-bokeh loop (S06) | Plates only | Real event footage; holds/loops are proof-only devices to show the fit decisions (see M06 endcard gap below) |

**No real attendee faces appear anywhere.** No generated faces posed as
attendees. No names, winners, teams, or fabricated event footage are baked in.
The blank frames are flat, obviously-placeholder graphics — they are not
photographs of people.

## M06 endcard — known gap

M06's clean last second is **not** an eight-second endcard on its own. The S06
plate loops the last 1 s of M06 (frames 240–269) under the final title as the
interim endcard treatment; the loop seam is checked in QC (see QC_REPORT.md).
**Phase 2/3 must build a proper looping clean-bokeh endcard** (e.g. a dedicated
8 s clean-bokeh loop from the bokeh base, or a slow push-in on the clean plate)
so the final 8 s is living motion, not a repeated 1 s loop. Until then, the 1 s
loop in this plate is the approved interim treatment.

## What Claude must replace on event day

1. **Real footage** into every block whose asset is "none" in timeline.json
   (S02-06…S02-09, S03-12/13/15/17, S04-21, S05-25/26/28/29) and into the
   non-asset portions of the M02/M03 blocks. Follow the per-block fallbacks in
   timeline.json and the framing notes.
2. **Real photos** into the M05 (3) and M06 (6) slots — see
   `COMPOSITIONS.md` for the ledger boxes, rotations, stable frames, and the
   opaque-only rule (the slot plates are translucent; a non-opaque photo lets
   bokeh ghost through).
3. **Real 3D type** for the S01 title, the S03 kinetic words, the S04 winner
   lower-third, and the S06 final title — via the frontier pipeline
   (`FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md` §1 rules 5–8). Keep the scrim and
   dark-plate treatments demonstrated here; gold-on-gold is a known weak spot,
   so check the title against the brightest M01 frames.
4. **The score** — all plates are silent by design. Mix the music separately;
   apply the frontier soft ending (music fades ~3.4 s, final card holds 2 s
   longer, fades to black over 1.9 s) to the final render, not to these proofs.
5. **Fit decisions already applied in the plates** (do not re-decide; verify
   against the locked timeline): M01 last-frame hold +30 f across S01-01+02;
   M05 hold frame 149 (+1 s / +3 s); M06 hold/loop of the clean tail; S06-36
   uses asset window t=1.0–9.0 s so the block ends on the clean plate; M03
   variants alternate a/b/c; S04-20 is exactly 6 loops; S04-22/23 need +1 s each.
6. **Remove the proof opening card** — it exists only to identify this file as
   temporary material. The plates carry no identification at all.
7. **Adapt, don't pad.** The 255 s timeline is nominal. Apply the adaptive
   ranges in `COMPOSITIONS.md` (preferred 255 s, 210 s fallback): shrink
   unavailable sections, redistribute only to eligible unlocked sections, merge
   or omit absent optional sections with a logged reason, never invent moments
   or lower hard gates to meet duration. Re-map if the timeline version moves —
   everything here is tied to `timeline.json` 2026-12-04-draft ("timing draft;
   not final approved design").

## Integration instructions

### File locations
- Plates: `w252f-sde-proof/segment_plates/S01_plate.mp4` … `S06_plate.mp4`
- Proof: `w252f-sde-proof/cinematic_proof.mp4`
- Overlay PNGs (blank cards, two title PNGs, blank lower-third plate, proof
  opening card): `w252f-sde-proof/overlay/`
- Builders (re-runnable, no network, no cost): `build_overlays.py`,
  `rotate_m06_cards.py`, `build_plates.py` in `w252f-sde-proof/`
- Per-segment spec + adaptive ranges: `w252f-sde-proof/COMPOSITIONS.md`
- QC frames + report: `w252f-sde-proof/qc/`, `QC_REPORT.md`
- Verified assets (local): `w252f-sde/assets/`
  (M01–M06 mp4 + PNG fallbacks + `M05_M06_slots.json` + `bokeh_base.mp4`)
- Verified assets (Drive): folder "W252F SDE 2026-12-06 — Muse Motion Assets M01-M06",
  folder ID `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A`
  (all 16 files MD5-verified against local on 4 Dec 2026)
- Asset baseline + audit: `w252f-sde-audit/VERIFIED_ASSET_MANIFEST.md`,
  `w252f-sde-audit/AUDIT_NOTES.md`
- Original manifest (how Claude uses the assets):
  `Same Day Edit/SDE_ASSET_MANIFEST.md`
- Timeline: `Same Day Edit/preflight/timeline.json`
- Adaptive policy: `Same Day Edit/preflight/ADAPTIVE_EDITORIAL_POLICY.md`
- Asset reuse: `Same Day Edit/preflight/EXISTING_ASSET_REUSE.md`
- Frontier standard: `Same Day Edit/preflight/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md`

### How to composite real photos into the slots
1. Pick open-eye, well-exposed photos (frontier rules 1–3: likeness, no closed
   eyes, per-person exposure lift where needed).
2. Crop to the slot's aspect (M05: 520×390 = 4:3; M06: per-slot box, see
   `COMPOSITIONS.md`), scale to the ledger box size, and **rotate to the slot's
   angle** (M05: 0°; M06: S1 −3°, S2 +2°, S3 −2°, S4 +3°, S5 −2°, S6 +2°).
3. The photo must be **fully opaque** — flatten onto a solid background first.
   The slot plates are translucent; any alpha lets bokeh ghost through.
4. Composite against the ledger box **at the hold moment** (M05: frame 135,
   t=4.5 s; M06: frame 165, t=5.5 s). Small parallax drift (≤6 px) applies
   inside the stable range — composite at the hold frame and hold the photo
   still; do not track the drift.
5. Photos go in only inside the stable ranges: M05 frames 105–149 (and the
   hold extension), M06 frames 120–209. Never before the frames settle, never
   after the fade-out starts.
6. The blank frames in these plates are position markers only — a real photo
   replaces each frame wholesale.

### How to swap the title text
- Titles are PIL-baked PNGs in this proof only. In the final edit, titles are
  composed locally (frontier 3D type), never baked into the motion assets.
- Keep the treatments: S01 title over a dark scrim band (M01 has no clean title
  zone); S04 winner text on the dark lower-third plate (the spotlight cone is
  not safe for dark text); S06 final title over the clean bokeh tail with a
  scrim band.
- Words: S01 "PASKONG PINOY REMIX — CHRISTMAS PARTY 2026" (confirmed event
  name); S06 "The best gift of Christmas is being together. Merry Christmas
  2026!" (confirmed final title from timeline.json). Nothing else is confirmed
  — no winner names, team names, or celebrant names go in until confirmed on
  the day.

### Fallbacks
- If a video fails on the venue machine, hold the matching static PNG
  (1920×1080, same Drive folder) as a still. Per-segment fallback PNGs are
  listed in `COMPOSITIONS.md`.
- If the timeline version moves, re-map block IDs/frame ranges before
  re-using any fit decision in this document.

## Verification (QC 5 Dec 2026 ~00:30 SGT — see QC_REPORT.md)

**PASS — all 7 outputs verified.** ffprobe: every file exact duration/frame
count (S01 13.800 s/414 f, S02 10.000/300, S03 12.000/360, S04 10.000/300,
S05 8.000/240, S06 14.000/420, proof 30.200/906), 1920×1080, 30 fps CFR,
H.264 CRF 17, single video stream, no audio. Eye-check of 25 QC frames
(`qc/`): titles legible, blank cards text-free and inside slots, all three
M03 bursts at peak and distinct, S02 second wipe at peak, S06 loop seam
invisible (frames 8.97 s vs 9.03 s near-identical), dissolves clean 50/50
blends, proof ends on the final title over looped bokeh.

Two defects found in QC and fixed: (D1) finite video overlays misaligned with
their `enable` windows — S02's second M02 wipe and all three M03 bursts showed
only tails/frozen last frames; fixed by timestamp-shifting each overlay input
to its window start (`setpts=PTS+<start>/TB`) and re-rendering S02+S03, then
rebuilding the proof. (D2) proof xfade timebase mismatch (PNG card 1/30 vs
plates 1/15360); fixed with `-framerate 30` + `settb=1/30` on every xfade
input. Known gap carried: M06's last-1 s loop is the interim endcard, not a
proper eight-second endcard (Phase 2/3).
