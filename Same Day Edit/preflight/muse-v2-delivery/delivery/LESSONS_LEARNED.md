# W252F SDE — Lessons Learned (verified only)

**Date:** 5 Dec 2026 · **Scope:** lessons actually learned (with the
evidence) across the SDE audit, plates/proof, Phase 2, and reference-library
work. Nothing here is advice copied from a guide — each item names the
mistake or measurement that taught it. If a lesson has no evidence, it is
not in this file.

## L1 — ffmpeg `overlay` consumes its second input in lockstep from t=0

**What happened:** in the first plate build, S02's second M02 wipe
(9.2–10.0 s) and all three M03 bursts (enabled at t=1.0 / 5.0 / 9.0 s)
showed only tails or a frozen last frame. A burst trimmed to 45 frames and
enabled at t=1.0 s was already at frame 30 when it first appeared — the
window showed only the burst's fading tail (M03a at 1.7 s was near-black;
M03b at 5.7 s showed only the tail rings), and the S02 wipe showed the
frozen last dark frame of the 24-frame wipe.
**Lesson:** `overlay` consumes its second input in lockstep with the main
stream from t=0, even while `enable` is off. **`enable` alone does not
re-time the overlay input.** Any finite video overlay with a delayed
`enable` window must be timestamp-shifted to its window start
(`setpts=PTS+<start>/TB`). Static PNG overlays are unaffected — every PNG
frame is identical, so lockstep consumption cannot misalign them.
**Fix applied:** S02 + S03 re-rendered with the shift (M03a +1.0 s, M03b
+5.0 s, M03c +9.0 s, S02 second M02 copy +9.2 s); proof rebuilt;
re-verified (all three bursts at peak and distinct, second wipe at peak).
**Evidence:** `compositions/QC_REPORT.md` §3 D1.

## L2 — ffmpeg input seeking near end-of-file produces no frame

**What happened:** seeking to t=0.79 s (then 0.767 s) in the 0.8 s M02 file
produced no frame at all — with input seeking, no frame exists at/after
the target timestamp. Fixed by using t=0.766 s (the last frame).
**Lesson:** for last frames, use `-sseof` (seek from end of file) instead
of `-ss` near EOF. The same trap applies to any near-EOF grab.
**Evidence:** `animations/AUDIT_NOTES.md` (audit-process notes).

## L3 — the 31.8 s total was wrong; the correct total is 31.3 s / 939 frames

**What happened:** the old manifest (and the verified manifest §1) both
stated "31.8 s" total motion runtime. Re-measured ffprobe frame counts —
M01 210, M02 24, M03a 45, M03b 45, M03c 45, M04 150, M05 150, M06 270 —
sum to **939 frames = 31.3 s** at 30 fps. The 31.8 s figure was an
arithmetic error (the eight durations sum to 31.3, not 31.8). The reuse doc
correctly recorded 31.3 s / 939 frames.
**Lesson:** never trust a summed label — re-add the frame counts. No asset
duration is wrong; only the summed label was.
**Evidence:** `animations/DEFICIENCY_REVIEW.md` D3.

## L4 — a faulty frame probe claimed a perfect loop; a full extraction proved the opposite

**What happened:** the first Phase 2 draft claimed the 9 s bokeh base is a
perfect loop (first vs last frame 0.00/255) and that a tail crossfade would
make the 8 s hold loop seamlessly. Both claims were wrong, and both came
from one faulty probe — a `select`-filter frame extraction that returned
frame 0 twice. A full 270-frame extraction proves the base drifts fast in
its first ~15 frames (frame 1 vs frame 0 already 4.19/255; frame 15 vs
frame 0 is 26.87/255) and never returns (frame 269 vs frame 0: 24.27/255).
A straight 8 s trim has a 25.44/255 loop seam, and crossfading the tail
toward the head does **not** fix it (measured 26.55/255 — the head state is
~26 away from every later frame, so there is nothing to blend toward).
**Lesson:** a single-frame probe can lie silently. **Verify loop claims
with a full-frame extraction**, and verify a "seamless" claim by measuring
the actual join (last frame vs first frame), not by assuming a crossfade
fixes it. The ping-pong variant (base 0–119 forward, 119–0 backward) is
the correct seamless loop (seam 0.30/255, H.264 noise only).
**Fix applied:** the faulty claims were corrected in
`DEFICIENCY_REVIEW.md` D2 and `EDITABLE_PARAMETERS.md` §2 before delivery;
the crossfade build was discarded, not shipped.
**Evidence:** `animations/DEFICIENCY_REVIEW.md` D2,
`animations/PHASE2_NOTES.md` §4.

## L5 — placeholder plates are translucent; composited photos must be fully opaque

**What happened:** the audit found bokeh showing faintly through the M05/M06
dark inner plates (visible by eye in the hold frames; inner-plate
brightness 30–39 is the plate over bokeh, not a solid dark). The plate fill
is (28,14,10, alpha 215) in `make_photo_frame`.
**Lesson:** any photo composited into a slot must be **fully opaque** —
flatten any source alpha onto black first — or bokeh ghosts through it.
The proof plates demonstrate the correct treatment with fully opaque blank
cards.
**Evidence:** `animations/AUDIT_NOTES.md` finding 3,
`animations/DEFICIENCY_REVIEW.md` D8.

## L6 — there is no tracking mask; the ledger gives hold boxes only

**What happened:** the slot ledger (`M05_M06_slots.json`) supplies outer
hold-frame boxes only. During entry the slots move a long way from those
boxes (M05-S1 starts 1,150 px off-screen left; M06 slots start at 0.72×
scale, pushed 38% outward from frame centre). A photo pasted once into a
ledger box will not follow the frame while it flies in.
**Lesson:** composite photos per-frame from the transform tables
(`animations/TRANSFORMS_AND_MASKS.md`, `scripts/probe_transforms.py`), or
re-render the frame layers without plate+label and put the photo under the
frame (Method R), or withhold the photo until the frame settles (stable
ranges M05 f105–149, M06 f120–209). Never composite before entry
completes or after fade-out starts. Never use the placeholder frames in
the final edit.
**Evidence:** `animations/TRANSFORMS_AND_MASKS.md` §0.

## L7 — Gemini 503 + truncated response: bound retries, save the envelope, proceed manually

**What happened:** the Gemini smoke test (4 Dec ~23:30–23:40 SGT, model
`gemini-2.5-flash`, pre-approved prelude test clip): attempt 1 — upload
and file activation worked, then `generateContent` returned HTTP 503
(model overload); attempt 2 — HTTP 200 but a truncated 116-byte
invalid-JSON response (`JSONDecodeError` at char 116). Retry bound (max 2)
reached; no third attempt. No gemini-2..6 connectors exist on this VM, so
the 429-rotation route was unavailable. The helper only saves
`candidates[0].content.parts[0].text` and discards the full API envelope
(`finishReason`, `usageMetadata`), so the truncation cause is unconfirmed.
**Lesson:** (1) **fix the helper to save the full `generateContent`
response envelope** (raw JSON) alongside the extracted text, so a
truncated/empty output can be diagnosed via `finishReason` /
`usageMetadata` instead of guessing; (2) bound retries (max 2) with a
backoff — do not hammer; (3) if the truncation repeats, try a smaller
`maxOutputTokens` (e.g. 8192) and/or a shorter prompt, and confirm
`finishReason == "STOP"`; (4) **proceed with ffprobe + eye checks** — the
library was built on 52/52 ffprobe verification + 5-frame contact sheets
+ 20 individually viewed frames + human-written observations, with no
Gemini output claimed anywhere.
**Evidence:** `library/LIBRARY_NOTES.md` (Gemini smoke test — FAIL),
`delivery/QC_REPORT_CONSOLIDATED.md` §4.

## L8 — a VM restart mid-cut corrupts files silently; resume and re-verify everything

**What happened:** the runtime restarted mid-cut during the library window
cutting. Cutting resumed afterwards; one file (REF-031) was found corrupt
after the restart, was re-cut, and re-verified PASS. All 52 windows were
re-verified with ffprobe after the resume (duration within 0.1 s of plan,
H.264, source resolution/fps, audio present/absent as planned) — 52/52
PASS, 0 FAIL — before perception and assembly began.
**Lesson:** after any restart, **re-verify every output file** (ffprobe +
hash), not just the ones that were in flight. A corrupt file does not
announce itself.
**Evidence:** `library/LIBRARY_NOTES.md` (VM restart during cutting).

## L9 — a probe region can include the thing you are measuring against

**What happened:** the first M04 banding probe sampled rows 20–120, cols
20–200 — a region that included the gold frame border. The measured 141
step was the border, not banding. Re-probing a region inside the frame,
left of the cone, gave max step 1.0 (no banding).
**Lesson:** check what is actually inside a probe region before believing
its number. A single contaminated sample can manufacture a defect.
**Evidence:** `animations/AUDIT_NOTES.md` (audit-process notes).

## L10 — xfade needs matching timebases

**What happened:** the first cinematic-proof build failed: `xfade` requires
both inputs to share a timebase; the PNG opening card was 1/30, the plate
inputs 1/15360.
**Lesson:** set `-framerate 30` on PNG/image inputs and `settb=1/30` on
every xfade input (7 occurrences in `build_plates.py`). A build incident,
not a content defect — but it blocks the whole proof until fixed.
**Evidence:** `compositions/QC_REPORT.md` §3 D2.

## L11 — M03 burst end-states differ per variant; treat each by its own measurement

**What happened:** measured last/first-frame pixel diffs vs the warm-dark
background: M03a starts hot (flash on, 12.33% differ) and ends clean
(0.00%); M03b ends nearly clean (0.70%, faint third-ring remnant +
sparkles); M03c ends with confetti across the full frame (1.7%,
eye-confirmed). M02 starts and ends perfectly clean (0.00% / 0.00%).
**Lesson:** do not assume all bursts behave the same. M03a — cut in on
the flash, safe to cut/dissolve away at the end. M03b — dissolve out over
the last 4–6 frames or cut under the next shot; do not hold the last
frame. M03c — cut away before the end or fade under the next shot; never
hold the last frame.
**Evidence:** `animations/DEFICIENCY_REVIEW.md` D6,
`animations/TRANSFORMS_AND_MASKS.md` §4.

## L12 — raw AI generations carry audio; never use them directly

**What happened:** both `assets/raw/*.mp4` files carry an AAC audio stream
(236 frames, 10 s) alongside the video. The conforming step stripped it —
all nine finals are verified single-stream video-only.
**Lesson:** the raw files must never go directly into the edit or the score
mix will collide with generation audio. Use the conformed finals only.
**Evidence:** `animations/AUDIT_NOTES.md` finding 2.

## L13 — a 92%-scaled card inside the asset frame reads as a double gold edge (cosmetic, not a defect)

**What happened:** the proof plates composite blank cards at 92% of the
ledger box, pre-rotated to the slot angle. The asset's own gold border
peeks ~16 px around each card and reads as a double gold edge.
**Lesson:** it reads as intentional framing, not a defect — and it does not
carry forward, because real photos replace the cards wholesale in the
final edit. Do not "fix" it by scaling cards to 100% (that would hide the
border the photo must sit inside).
**Evidence:** `compositions/QC_REPORT.md` §2, §4.
