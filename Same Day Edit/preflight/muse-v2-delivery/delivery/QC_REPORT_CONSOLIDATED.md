# W252F SDE — Consolidated QC Report (all phases, 5 Dec 2026)

**Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Scope:** everything Muse verified across the SDE workstreams — the M01–M06
audit (Workstream B audit), the segment plates + cinematic proof (Workstream
B part 2), the Phase 2 source recovery + transforms + deficiency review +
endcard build, and the visual intelligence reference library (Workstream A).
**Cost:** $0 throughout. No paid generation, no paid API calls.
**Verdict in one line:** every asset and deliverable that was probed passed;
the package is usable as specified — but Gemini perception, audio-by-ear,
real event footage, the 20-minute rehearsal, venue playback, and
second-machine portability were **not** verified, and the director labels are
all still pending. See §5 and §6 before relying on anything here.

## 1. What was verified — audit (M01–M06, 4 Dec 2026)

Auditor: independent verification — probed, never trusted the manifest.
Nothing regenerated, nothing spent, nothing pushed. Full detail:
`animations/VERIFIED_ASSET_MANIFEST.md`, `animations/AUDIT_NOTES.md`.

| Claim (old manifest / QC notes) | How it was checked | Result |
|---|---|---|
| All files 1920×1080, 30 fps CFR, H.264 yuv420p, video-only | ffprobe on all 9 videos (stream list, r_frame_rate, avg_frame_rate, nb_frames, duration) + explicit stream count (1 stream, 0 audio) | CONFIRMED, every file exact |
| Durations exact (7.0 / 0.8 / 1.5 / 5.0 / 5.0 / 9.0 s) | ffprobe format + stream duration, frame counts 210 / 24 / 45 / 150 / 150 / 270 | CONFIRMED to the frame |
| Faststart (moov before mdat) | Byte-search for `moov`/`mdat` in the first 64 KB of each file | CONFIRMED all 9 (moov @ offset 36) |
| "All eight video files + eight PNGs verified on Drive (names/sizes match)" | Drive listing + **MD5 comparison** of all 16 files, not just names/sizes | CONFIRMED, stronger: all 16 MD5s match; Drive IDs match the manifest table |
| Slot ledger verified (gold-border 0.34–0.65, inner plate 30–39, all 9 OK) | Re-ran `scripts/verify_slots.py` (exit 0) + eye-checked both red-box overlays + eye-checked hold frames | CONFIRMED: M05 0.34/39,35,35; M06 0.54/31, 0.52/35, 0.65/37, 0.51/30, 0.64/31, 0.53/31 |
| RGBA blending defect fixed (rays stayed bright at 0.70 s) | Re-measured M02 luminance curve from the final: 12.96 → 17.08 → 35.27 → 13.81 → 12.97 | CONFIRMED FIXED (matches old QC 13.0/35.3/13.8/13.0) |
| Gradient banding fixed (±3 dither) | Numeric probe of clean dark areas (row-median steps, distinct gray values) + eye-check of every dark frame | CONFIRMED FIXED: steps ≤1.0, 88–108 distinct values, no visible banding |
| M04 loops cleanly (first-vs-last diff 0.58) | Re-measured first vs last frame | CONFIRMED: 0.575/255 |
| M06 last ~1 s clean bokeh (verified at 8.7 s) | Eye-checked frames at 7.5 s (fading), 8.0 s and 8.7 s (clean) | CONFIRMED |
| M05 PNG = hold frame 135; M06 PNG = hold frame 165 | Pixel-diff of each PNG against extracted frames at t±0.2 s | CONFIRMED: minimum diff at exactly t=4.5 s (1.665) and t=5.5 s (1.954); residual is CRF-18 decode vs pre-encode PIL save |
| M01 PNG = mid frame; bokeh PNG = mid frame | SHA-256 comparison with freshly extracted frames | CONFIRMED: byte-identical (diff 0.0) |
| Generators deterministic and re-runnable | `py_compile` all three scripts; checked inputs (layers, `bokeh_base.mp4` path), deps (PIL 10.2.0, ffmpeg 8.1.2, Python 3.12.3) | CONFIRMED re-runnable in principle — **no full re-render was run** (per brief) |
| M01 raw 1280×720, 24 fps, 10.0 s | ffprobe on both raw files | CONFIRMED — plus a new finding: the raws contain an AAC audio track |

**New findings from the audit (not in the old records):**

- **No hashes existed before this audit.** Neither the old manifest nor the
  QC notes recorded a single SHA-256 or MD5. All hashes in the verified
  manifest are new baseline measurements (local SHA-256 for 19 files, Drive
  MD5 for 16 files).
- **Raw AI generations contain audio.** Both `assets/raw/*.mp4` files carry
  an AAC audio stream (236 frames, 10 s). The conforming step stripped it —
  all nine finals are verified single-stream video-only. Do not use the raw
  files directly in the edit or the score mix will collide with generation
  audio.
- **M05/M06 placeholder plates are translucent.** Bokeh shows faintly
  through the dark plates. Composited photos must be fully opaque.
- **M01 has no clean title zone.** Baubles/foliage fill the frame; the
  centre is the brightest part. The event title needs a local dark scrim.
- **M04's safe text zones are the dark sides** (x < ~500, x > ~1450).
- **Duration-fit decisions** (full table in the verified manifest §5):
  M01 is 1.0 s short across S01-01+S01-02 (hold last frame 30 f); M02/M03
  are transitions/bursts, not fills; M03 variants alternate a/b/c; M04
  S04-20 (30 s) is exactly 6 loops, S04-22/23 need +1 s each; M05 blocks
  hold frame 149 (+1 s / +3 s); M06 8 s blocks play 0–8 s, S06-35 holds
  frame 269 +1 s, **S06-36 uses asset window t=1.0–9.0 s** so the block ends
  on the clean plate.
- **Total motion runtime corrected:** 31.8 s (old manifest) → **31.3 s /
  939 frames** (ffprobe frame counts 210+24+45+45+45+150+150+270). The old
  figure was an arithmetic error; no asset duration is wrong.

**Audit verdict: all six assets PASS as render-ready finals. No defects
found in any final.**

## 2. What was verified — plates + cinematic proof (Workstream B part 2)

Built 4 Dec, QC 5 Dec ~00:30 SGT. Procedural ffmpeg/PIL only. Full detail:
`compositions/QC_REPORT.md`, `compositions/PROOF_NOTES.md`.

- **ffprobe — all 7 outputs PASS:** exact duration/frame count (S01 13.800 s
  / 414 f, S02 10.000 / 300, S03 12.000 / 360, S04 10.000 / 300, S05 8.000 /
  240, S06 14.000 / 420, proof 30.200 / 906), 1920×1080, 30 fps CFR, H.264
  CRF 17, yuv420p, SDR, faststart, single video stream, **no audio**.
  Full probe data: `qc/probe_results.json` in the proof working folder.
- **Eye-check — 25 grabs documented, 29 QC frames in `qc/`: PASS.**
  Titles legible, blank cards text-free and inside slots, all three M03
  bursts at peak and distinct, S02 second wipe at peak, S06 loop seam
  invisible (frames 8.97 s vs 9.03 s near-identical), dissolves clean 50/50
  blends, proof ends on the final title over looped bokeh. No text on any
  blank card. No real faces, no names/winners/teams anywhere. Only texts in
  the whole deliverable: the two confirmed titles (S01 event title, S06
  final title) and the proof's opening card.
- **Defects found and fixed in QC:**
  - **D1 — finite video overlays misaligned with their `enable` windows
    (S02, S03).** ffmpeg's `overlay` consumes its second input in lockstep
    with the main stream from t=0, even while `enable` is off. Fixed by
    timestamp-shifting each overlay input to its window start
    (`setpts=PTS+<start>/TB`); S02 + S03 re-rendered, proof rebuilt,
    re-verified (all three bursts at peak and distinct, second wipe at
    peak). See `delivery/LESSONS_LEARNED.md`.
  - **D2 — proof xfade timebase mismatch (build incident).** First proof
    build failed: `xfade` requires both inputs to share a timebase; the
    PNG opening card was 1/30, the plate inputs 1/15360. Fixed with
    `-framerate 30` on the PNG input + `settb=1/30` on every xfade input.
    Rebuilt proof verified 30.200 s / 906 f.
- **Known gaps carried (not defects):** the S06 plate loops M06's last 1 s
  (frames 240–269, 5×) under the final title as the **interim** endcard —
  superseded by the Phase 2 endcard hold/loop (see §3). S05/S06 blank cards
  are 92% scale inside the asset frames; the asset's own gold border shows
  ~16 px around each card (double gold edge, cosmetic, reads as intentional
  framing; real photos replace the cards wholesale). One bauble sits behind
  "PINOY" at 11.0 s in the S01 plate; legible via scrim + stroke.

## 3. What was verified — Phase 2 (source recovery, transforms, endcard)

Full detail: `animations/SOURCE_INVENTORY.md`,
`animations/TRANSFORMS_AND_MASKS.md`, `animations/EDITABLE_PARAMETERS.md`,
`animations/DEFICIENCY_REVIEW.md`, `animations/PHASE2_NOTES.md`.

- **Source recovery:** byte-identical copies of the three generators
  (SHA-256 matches the audit's recorded hashes exactly), all 14 static PNG
  layers, `bokeh_base.mp4` (SHA-256 `69697258…`), `M05_M06_slots.json`
  (SHA-256 `70fc509f…`). All three scripts pass `python3 -m py_compile`.
  Environment verified: Python 3.12.3, PIL 10.2.0, NumPy 1.26.4, ffmpeg
  8.1.2. No network, credentials or paid services needed to re-render.
  **M01 has no procedural generator** — its recoverable source is the raw
  AI file (1280×720, 24 fps, SHA-256 `a782ffa7…`).
- **Transform probing:** `probe_transforms.py` evaluates the generators' own
  placement functions (`m05_center`, `m05_alpha`, `m06_center_scale`,
  `m06_alpha`) at key frames — the tables are samples of the functions, not
  estimates from stills. M05: all three slots at entry, mid-entry, settle
  (f105), hold (f135), end (f149). M06: all six slots at entry, mid-entry,
  settle (f120), hold (f165), fade start (f210), mid-fade (f225), end (f240).
  **The governing rule is established: there is no tracking mask** — the
  ledger supplies outer hold-frame boxes only; Method R / Method P are the
  two correct integration methods.
- **Deficiency review D1–D8 vs the birthday frontier** (each with evidence):
  D1 M01 no clean title zone (scrim spec written, applied by the
  compositor); D2 M06 clean last second is not an 8 s endcard (**fixed in
  this phase** — see below); D3 runtime label 31.8 s → 31.3 s (corrected);
  D4 M03 bursts are procedural 2D, not true 3D (no upgrade — the frontier's
  true-3D bar governs hero type, not 1.5 s bursts); D5 M01 conform command
  unrecorded, 24→30 fps by frame duplication (no fix for this asset); D6
  M03b/M03c don't end clean, M03a doesn't start clean (usage guidance);
  D7 no true extruded 3D type in any plate (compositor gap, not a plate
  defect — the proof uses flat gold and marks the gap honestly); D8
  placeholder plates translucent (photos must be opaque). Checked and NOT
  deficient: RGBA blending fix, banding fix, M04 loop, all 9 slots, Drive
  MD5 parity, all specs, palette (gold/deep red/pine/cream — matches the
  Filipino Christmas brief; no generic caricatures or faux ceremonial
  imagery).
- **Endcard build (the one upgrade built):** `M06_ENDCARD_HOLD.mp4` — 8.0 s
  clean warm-golden-bokeh plate, straight trim of the verified
  `bokeh_base.mp4` (frames 0–239), 1920×1080, 30 fps, H.264 CRF 17,
  yuv420p, silent, faststart, SHA-256 `e2253779…`, ffprobe exact.
  `M06_ENDCARD_HOLD_LOOP.mp4` — ping-pong variant (base frames 0–119
  forward, 119–0 backward), SHA-256 `5398b713…`, loop seam **0.30/255**
  after encode (source frames identical; 0.30 is H.264 noise, invisible),
  turnaround f119 vs f120 **0.08/255**. `M06_ENDCARD_PROOF.mp4` — 8 s,
  confirmed final title over the straight hold, SHA-256 `96deec71…`,
  eye-checked start (t=0.5 s, entrance done), mid (t=4.0 s, title settled,
  legible), end (t=7.5 s, ~74% faded toward black — soft ending works);
  proof corners match the straight hold's corners to ~1.2/255 (re-encode
  noise). **The straight 8 s trim does NOT loop** (seam 25.44/255) — use
  the ping-pong loop for looping holds.
- **Measurement correction, owned (Phase 2):** the first draft claimed the
  9 s base is a perfect loop (first vs last frame 0.00/255) and that a tail
  crossfade would make the 8 s hold loop seamlessly. Both claims were wrong
  — both came from one faulty probe (a `select`-filter frame extraction
  that returned frame 0 twice). A full 270-frame extraction proves the base
  drifts fast in its first ~15 frames (frame 1 vs frame 0 already 4.19/255;
  frame 15 vs frame 0 is 26.87/255) and never returns (frame 269 vs frame 0:
  24.27/255). Crossfading the tail toward the head does **not** fix it
  (measured 26.55/255). The ping-pong variant is the correct seamless loop.
  The faulty claims were corrected in `DEFICIENCY_REVIEW.md` D2 and
  `EDITABLE_PARAMETERS.md` §2 before delivery; the crossfade build was
  discarded, not shipped.

## 4. What was verified — reference library (Workstream A)

Full detail: `library/REFERENCE_LIBRARY_INDEX.md`,
`library/LIBRARY_NOTES.md`, `library/calibration_filled.csv`.

- **52/52 windows ffprobe-verified PASS** (duration within 0.1 s of plan,
  H.264, source resolution/fps, audio present/absent as planned) after a
  resume — the VM restarted mid-cut; one file (REF-031) was found corrupt
  after the restart, was re-cut, and re-verified PASS. All 52 re-verified
  after the resume, 0 FAIL, before perception and assembly began.
- **CSV verified:** exactly 52 data rows (40 development + 12 held-out),
  categories details 11 / people 11 / games 10 / stage 10 / fellowship 10,
  no empty cells in any column, every `director_label` = PENDING.
- **Index verified:** 52 entries, PROPOSED ratings derived from
  human-written observations (weights Technical 25, Composition 20,
  Narrative 25, Emotion/Action 20, Editability 10; bands 85+ shortlist,
  70–84 review, below 70 reject). PROPOSED outcomes: accept (85+) 4,
  review (70–84) 17, reject (<70, incl. the REF-040 duplicate gate) 31.
  Matched pairs documented (attractive wrong-context loses to appropriate
  simple shot). No celebrant names, no private file paths, no Drive IDs, no
  personal data in the index.
- **Perception basis:** 5-frame contact sheets for all 52 windows viewed by
  a human + 20 individually viewed frames + human-written observations in
  `observations.json` + reused prelude Gemini passes (pass 1 visual, pass
  2/2b audio) as evidence only, with conflicts flagged. Planned-defect
  windows: 22; confirmed as planned: 21; not observed: 1 (REF-037 —
  planned camera-obstruction not observed; recorded as `none` with the
  discrepancy noted); new observed defect in a planned-'none' window: 1
  (REF-046 — severely underexposed, recorded as
  `bad-lighting/underexposed`).
- **Gemini smoke test — FAIL (4 Dec 2026 ~23:30–23:40 SGT, model
  `gemini-2.5-flash` via the custom.gemini-1 connector, pre-approved
  prelude test clip only, sha256 `44d601ad…`, 3.43 s, 512×910 vertical):**
  attempt 1 — upload and file activation worked, then `generateContent`
  returned HTTP 503 (model overload); attempt 2 — HTTP 200 but a truncated
  116-byte invalid-JSON response (`JSONDecodeError` at char 116). Retry
  bound (max 2) reached; no third attempt. No gemini-2..6 connectors exist
  on this VM, so the 429-rotation route was unavailable (no 429 was hit).
  The helper only saves `candidates[0].content.parts[0].text` and discards
  the full API envelope, so the truncation cause is unconfirmed. **No
  perception output was obtained; no Gemini analysis is claimed anywhere
  in this package.** See `delivery/LESSONS_LEARNED.md` for the fix-first
  re-run procedure.
- **Coverage gaps (honest):** no real games footage, no real fellowship
  footage, no authentic parol clip under a free licence, no same-scene
  good/bad lighting pair, missing-team and late-footage adaptive cases
  uncovered. Sources actually used: W252F prelude archive 14 windows
  (provenance UNKNOWN except the two verified-real shots), AI-generated
  celebrant clips 11 windows (clearly labelled AI-generated, never a
  stand-in for a real person), licensed Pexels stock 21 windows (authors
  recorded), synthetic-procedural fixtures 6 windows (clearly marked;
  prove software behaviour, not editorial competence; proposed reject as
  candidate shots). **No historical/archive footage from this library goes
  into Sunday's final edit.**

## 5. What was NOT verified

- **Gemini perception** — smoke test FAIL (see §4). No perception output
  exists for any window. Any future perception pass must first fix the
  helper (save the full response envelope) and re-run the smoke test.
- **Audio by listening** — no window's audio content was verified by ear;
  ffprobe track presence only (plus reused prelude Gemini passes for the
  prelude dialogue lines, with conflicts flagged). The closing phrase at
  54.0–55.2 s (REF-032) is unverified — two reused passes conflict — and
  needs an owner ear-check before any captioning. REF-002 line onset
  (Whisper ~2.3 s vs Gemini pass 2 ~1.0 s) and REF-038 S10 line onset
  (starts just before its visual cut) are flagged, not re-verified.
- **Safari / mobile / physical devices** — playback compatibility was not
  tested on any of these (the Canva workstream tested Chromium desktop
  only; the SDE plates were verified by ffprobe + frame grabs on this VM).
- **Real event footage** — none exists yet. Nothing in this package has
  been tested against actual Sunday footage.
- **20-minute fast-lane rehearsal** — not run. No rehearsal on the actual
  event workstation (ingest from both channels, 10 late clips,
  network/Gemini failure, corrupt/duplicate media, late winners/group,
  full 255 s render + AV handoff ≤20 min). The 22 synthetic tests and 12 s
  smoke test reported in the master handoff are prior-repo claims, not
  re-verified here, and do not establish 20-minute readiness.
- **Second-machine portability** — the portable contract's acceptance
  (fresh session on a second trusted computer, same two URLs, authorized
  test folder, no copied hidden config) has not been run.
- **Venue playback** — no test on the actual AV machine / projector. The
  PNG fallbacks exist for exactly that failure mode.
- **Birthday frontier comparison** — the audit explicitly did not verify
  the birthday frontier standard (comparison baseline out of scope for the
  asset audit). Phase 2 reviewed the assets against the frontier on paper
  (D1–D8) and the proof demonstrates layout/scrim — but no side-by-side
  screening against the actual birthday v5 master was done, and the
  frontier itself is a working baseline (management approval unverified).
- **Music** — unselected, rights uncleared, no local file. No plate
  carries audio by design.

## 6. Open blockers

1. **Director label approvals** — all 52 library rows PENDING; the director
   must confirm labels before any calibration measurement is taken.
2. **Screening mode** — recap (255 s preferred / 210 s fallback) vs
   pre-awards (75–90 s, no results). Confirm before lock.
3. **Music pick + rights** — unselected; six Suno auditions exist, final
   score not selected.
4. **Anton/Poppins fonts + Three.js pipeline on the event host** — not
   installed / not set up on the build VM; the event-day compositor must
   have them, or hero type will not match the frontier.
5. **Timeline still a draft** — `timeline.json` v2026-12-04-draft ("timing
   draft; not final approved design"). Re-map before the event.
6. **Gemini perception unproven** — see §4. Manual fallback works and is
   the default.
7. **20-minute fast lane unrehearsed** — see §5. Rehearse Dec 5.
8. **Second-machine portability untested** — see §5.
9. **Venue playback untested** — see §5.
10. **M01 conform command unrecorded** — minor provenance gap; no action
    unless M01 is ever re-conformed.
11. **Library coverage gaps** — no real games/fellowship/parol footage
    (see §4); closable only with real event-day footage or locally shot
    material.
12. **Delivery media folder decision** — the motion-asset folder is
    canonical for M01–M06 only; the 6 plates, cinematic proof, 3 endcard
    files, and 52 windows + 52 contact sheets need their own Drive folder
    decision from the owner (see `DRIVE_UPLOAD_MANIFEST.md`, kept outside
    the staged tree).
