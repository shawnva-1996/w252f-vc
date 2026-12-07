# W252F SDE — Integration Guide for Claude (Phase 5 delivery)

**Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Package date:** 5 Dec 2026 · **Branch:** `planning/sde-2026-12-06`
**What this is:** everything Muse prepared for the Same-Day Edit, in one
place, so a fresh Claude session can stage it, verify it, and build the
final edit without the original cloud workspace. **Nothing here is a claim
that the edit is done** — the edit itself is Claude's, on event day, from
real footage. This package is the intelligence, the assets, and the
compositions. Read it end to end before touching any media.

## 0. Read order

1. This guide (overview + order of operations).
2. `library/REFERENCE_LIBRARY_INDEX.md` + `library/calibration_filled.csv`
   (what good/bad looks like; PROPOSED ratings only — see §1).
3. `animations/VERIFIED_ASSET_MANIFEST.md` (what the motion assets are,
   with hashes) + `animations/TRANSFORMS_AND_MASKS.md` (how photos ride
   the slots).
4. `compositions/MODULAR_COMPOSITIONS.md` (the unified composition spec) +
   `compositions/COMPOSITIONS.md` (per-segment plate spec).
5. `delivery/QC_REPORT_CONSOLIDATED.md` (what was actually verified, what
   was not) + `delivery/LESSONS_LEARNED.md` (mistakes already made once —
   do not repeat them).
6. The repo's own preflight docs: `Same Day Edit/preflight/MASTER_SDE_HANDOFF.md`,
   `FAST_LANE_20MIN.md`, `ADAPTIVE_EDITORIAL_POLICY.md`,
   `adaptive_policy.json`, `PORTABLE_EXECUTION_CONTRACT.md`,
   `SDE_INTELLIGENCE_V1.md`, `EXISTING_ASSET_REUSE.md`, `timeline.json`,
   and the frontier standard `video-standard/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md`.

## 1. What is in this package

```
Same Day Edit/preflight/muse-v2-delivery/
  MANIFEST.md                    # every staged file, byte counts, sha256
  library/
    calibration_filled.csv       # 52 rows: 40 development + 12 held-out
    REFERENCE_LIBRARY_INDEX.md   # sanitized index, PROPOSED ratings, matched pairs
    LIBRARY_NOTES.md             # sources actually used, gaps, Gemini FAIL
  animations/
    VERIFIED_ASSET_MANIFEST.md   # M01–M06 + bokeh base: sha256, specs, slots, Drive IDs
    AUDIT_NOTES.md               # probed-vs-claimed, findings, duration-fit notes
    SOURCE_INVENTORY.md          # recovered source bundle (generators + inputs + hashes)
    TRANSFORMS_AND_MASKS.md      # per-slot transform tables, Method R / Method P
    EDITABLE_PARAMETERS.md       # what changes without/with re-render, title spec
    DEFICIENCY_REVIEW.md         # D1–D8 vs the birthday frontier, evidence + disposition
    PHASE2_NOTES.md              # Phase 2 summary + endcard build + blockers
  compositions/
    MODULAR_COMPOSITIONS.md      # unified spec: titles, transitions, holds, slots,
                                 #   video slots, award titles, closing, fallbacks,
                                 #   safe trims + duration ranges
    COMPOSITIONS.md              # per-segment plate spec (S01–S06)
    PROOF_NOTES.md               # cinematic proof notes + what Claude must replace
    QC_REPORT.md                 # plate/proof QC (ffprobe + eye-checks + defects fixed)
  delivery/
    INTEGRATION_GUIDE.md         # this file
    QC_REPORT_CONSOLIDATED.md    # all verification across all phases + NOT verified
    LESSONS_LEARNED.md           # verified lessons only
  scripts/
    build_plates.py              # builds the six plates + cinematic proof (ffmpeg/PIL)
    build_overlays.py            # builds blank cards + title PNGs (PIL)
    rotate_m06_cards.py          # pre-rotates M06 slot cards to ledger angles
    qc.py                        # ffprobe + QC-frame extraction for plates/proof
    build_endcard.py             # builds M06 endcard hold + ping-pong loop + proof
    probe_transforms.py          # prints slot transform tables from the generators
    make_assets.py               # generator: M02, M03a/b/c, M04 (byte-identical)
    make_m05_m06.py              # generator: M05, M06 + slot ledger (byte-identical)
    verify_slots.py              # checks the slot ledger against the rendered videos
```

**What is NOT in this package (and where it lives):**

- **Media.** No MP4/PNG media is committed to the repo. The motion assets
  (8 MP4s + 8 PNG fallbacks) live in the canonical Drive folder below and in
  the local workspace. The six plates, the cinematic proof, the three endcard
  files, and the 52 library windows + 52 contact sheets live in the local
  workspace only — see `DRIVE_UPLOAD_MANIFEST.md` (kept outside the staged
  tree, in the push folder) for the upload list with sizes and hashes. The
  delivery media needs its own Drive folder decision from the owner; the
  motion-asset folder is canonical for M01–M06 only.
- **Private source index.** `SOURCE_INDEX_PRIVATE.md` (library source
  file/Drive IDs) stays local, never committed.
- **The source bundle's media inputs.** `make_m05_m06.py` needs
  `assets/bokeh_base.mp4` beside it and the 14 PNG layers in `scripts/layers/`
  to re-render M05/M06; those are media, not code, and are not in this
  package. `animations/SOURCE_INVENTORY.md` records their hashes and layout
  so the bundle can be restored from the local workspace.
- **Event footage.** Not here. It arrives on the day (see §5).

## 2. File locations

### 2.1 Canonical locations

| Item | Location |
|---|---|
| This package (repo) | `Same Day Edit/preflight/muse-v2-delivery/` on branch `planning/sde-2026-12-06` |
| Motion assets (Drive, canonical) | Folder "W252F SDE 2026-12-06 — Muse Motion Assets M01-M06", folder ID `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A` — 8 MP4s + 8 PNGs, all MD5-verified against local on 4 Dec 2026 |
| Event footage (Drive, owner-supplied) | Folder ID `1IsiMbLofDYOiSCPv5ChVlF25DsPzY3kR` — subfolders `PHOTOS/` and `VIDEOS/` (empty at package time; phone shooters upload originals there in small batches during each program block). Folder ID only is recorded here — no file URLs, no attendee media in the repo. Do not change the folder's sharing. |
| Local workspace (build machine) | `w252f-sde/` (assets + scripts + QC), `w252f-sde-audit/` (verified manifest + audit notes + frames), `w252f-sde-proof/` (plates + proof + builders + QC), `w252f-sde-phase2/` (source bundle + endcard files), `w252f-sde-library/` (windows + CSV + index + notes). Local paths are caches, not canonical storage — Drive is canonical for media, GitHub is canonical for specs/code. |
| Frontier standard | `video-standard/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md` (main branch) — working baseline, management approval unverified |
| Timeline (draft) | `Same Day Edit/preflight/timeline.json` v2026-12-04-draft — 36 blocks, 7650 frames @ 30 fps, 255 s, post-awards recap. **Not final approved design.** Re-map against the locked timeline before the event. |
| Adaptive policy | `Same Day Edit/preflight/ADAPTIVE_EDITORIAL_POLICY.md` + `adaptive_policy.json` v1.0 |

### 2.2 Environment (verified 4 Dec 2026, build VM)

Python 3.12.3, Pillow 10.2.0, NumPy 1.26.4, ffmpeg/ffprobe 8.1.2, Linux
x86-64. All staged scripts pass `python3 -m py_compile`. The generators
need stdlib + PIL + NumPy only — no network, no credentials, no paid
services. **Fonts:** Anton and Poppins ExtraBold are NOT installed on the
build VM. The event-day compositor must have them (see §6 blockers).

### 2.3 Script paths (portable)

The staged scripts were made portable for the repo: no hardcoded home
directory (per the portable execution contract). Asset locations are set
via environment variables, with defaults relative to the script's own
directory:

| Variable | Meaning | Default (relative to `scripts/`) |
|---|---|---|
| `SDE_ASSETS` | Folder with the verified M01–M06 finals + `bokeh_base.mp4` + `M05_M06_slots.json` | `scripts/assets/` |
| `SDE_OVERLAY` | Folder for generated overlay PNGs | `scripts/overlay/` |
| `SDE_PROOF` | Proof working folder (plates land in `<SDE_PROOF>/segment_plates/`) | `scripts/` (the script's own directory) |

On the build machine the originals pointed at the local workspace
(`w252f-sde/assets`, `w252f-sde-proof/`); set the variables to those
locations to reproduce the exact builds. `probe_transforms.py` imports
`make_m05_m06.py` from its own directory (it sits beside it in `scripts/`).
`make_assets.py` / `make_m05_m06.py` / `verify_slots.py` resolve inputs
relative to their own location — restore the source-bundle layout
(`scripts/` + `assets/bokeh_base.mp4` + `scripts/layers/`, per
`animations/SOURCE_INVENTORY.md`) before running them.

## 3. Order of operations (event day)

### Step 1 — Stage and verify assets (before doors)

1. Download the 8 MP4s + 8 PNGs from the motion-asset Drive folder.
2. Verify against `animations/VERIFIED_ASSET_MANIFEST.md`: ffprobe every
   file (1920×1080, 30 fps CFR, H.264 yuv420p, video-only, faststart) and
   compare SHA-256 (local) / MD5 (Drive). **Do not proceed on a hash
   mismatch** — re-download; if the mismatch persists, use the PNG
   fallback for that asset and flag it.
3. Stage the delivery media from the Drive delivery folder (6 plates,
   cinematic proof, 3 endcard files) if the owner has uploaded them; the
   plates are reference/composition proofs, not final footage — they show
   the fit decisions, they do not go into the final edit as-is.
4. Confirm fonts (Anton, Poppins ExtraBold) and the Three.js title
   pipeline (`drive_full.js` + headless Chromium) on the event host. If
   either is missing, the fallback is the flat-gold PIL treatment
   demonstrated in the proof — honestly marked, not frontier 3D type.

### Step 2 — Ingest (continuous, from doors)

Per `FAST_LANE_20MIN.md`: two lanes feed one manifest (phone → Drive
`PHOTOS/`/`VIDEOS/` in small batches; camera → USB/SD direct to the
workstation). Dedup by hash, wait for complete files (atomic promote),
probe then cache. Preserve originals; never reformat until backed up.
A human media runner flags stage teams and the critical last shot — **do
not infer team identity** from footage. One authoritative EDL writer.

### Step 3 — Select (continuous, per program block)

Claude ranks new candidates in small batches, using the library as the
calibration reference (`library/REFERENCE_LIBRARY_INDEX.md` +
`library/calibration_filled.csv`):

- Score candidate windows (not whole clips), 0–5 per dimension:
  Technical 25, Composition 20, Narrative 25, Emotion/Action 20,
  Editability 10. Bands: **85+ shortlist, 70–84 review, below 70 reject**
  unless a director-approved indispensable moment. **Hard gates always take
  precedence over score:** consent, decodable source, authenticity,
  correct segment, verified team for team-specific slots, usable duration,
  no severe defect, no private scorecards, no unverified winner.
- **PROPOSED ratings in the library are not final.** Claude re-scores
  against real footage; the director owns final labels. All 52 library
  rows carry `director_label` PENDING — the director must confirm labels
  before any calibration measurement is taken.
- **Irreplaceable moments are never silently auto-rejected.** A
  technically imperfect but irreplaceable moment goes to human review
  (see the library index's adaptive cases: REF-004 stage dance, REF-032
  closing duo).
- Gemini is perception only (observations, timestamps, limitations) —
  never final ratings, EDL, or approval. If Gemini is unavailable, use
  cached/manual approved selections with the same gates. **Gemini
  perception is unproven on the build VM** (smoke test FAIL, 4 Dec — see
  `delivery/QC_REPORT_CONSOLIDATED.md`); fix the helper (save the full
  response envelope) and re-run the smoke test before relying on it.
- Rank per slot, not globally. Stable tie-breaking; no duplicate media or
  near-duplicates in the final. Preserve natural action handles, clean full
  words, genuine audio.

### Step 4 — Composite photos into slots

Per `compositions/MODULAR_COMPOSITIONS.md` §4 and
`animations/TRANSFORMS_AND_MASKS.md`:

1. Pick open-eye, well-exposed photos (frontier rules 1–3).
2. Cover-crop to the inner-box aspect (~1.39). 16:9 loses ~22% width;
   4:3 loses ~4% top/bottom; portrait unsuitable without a deliberate crop.
3. **Photos must be fully opaque** — flatten any alpha onto black first
   (the slot plates are translucent, alpha 215; bokeh ghosts through).
4. Rotate to the slot angle (M05: 0°; M06: S1 −3°, S2 +2°, S3 −2°,
   S4 +3°, S5 −2°, S6 +2°).
5. Composite against the ledger box **at the hold moment** (M05: frame 135,
   t=4.5 s; M06: frame 165, t=5.5 s). Inside the stable range (M05 f105–149,
   M06 f120–209) a single placement is correct to within ±6 px drift.
   Outside the stable range, drive per-frame from the transform tables or
   withhold until the frame settles. **Never composite before the frame's
   entry completes, never after its fade-out starts.**
6. Method R (re-render frame layers without plate+label, photo under the
   frame) is recommended for the final; Method P (photo on top, per-frame
   tables) needs no re-render. **Never use the placeholder frames
   themselves in the final edit.**

### Step 5 — Titles (local compositor)

Per `compositions/MODULAR_COMPOSITIONS.md` §1 and
`animations/EDITABLE_PARAMETERS.md` §3–5:

- S01 event title over M01 **with the scrim** (rounded rect x 240–1680,
  y 380–720, black 60%, blur ≈60 px, +2 px outline → ~8:1 for gold text).
  M01 has no clean title zone.
- S04 winner lower-third on the dark plate (x 360–1560, y 880–1000, alpha
  205/255, gold border) or in the dark side zones (x < ~500, x > ~1450).
  Never place dark text inside the bright centre cone.
- S06 final title over the clean bokeh tail with a scrim band.
- Frontier 3D type parameters (Anton gold foil, Poppins ExtraBold candy /
  neon glass, z −2,400 to −3,600 entrance, 8–10 subframe motion blur,
  0.42 s overshoot pop, ±6 px / ±0.1 rad sway, 0.28 s whip exit, never a
  plain fade). Words never cover a face; hero word ≥92% visible.
- **Only the two confirmed texts may appear** (S01 event title, S06 final
  title). Winner/team/celebrant names go in only when confirmed on the day,
  by a human.

### Step 6 — Assemble per the adaptive EDL

Per `ADAPTIVE_EDITORIAL_POLICY.md` / `adaptive_policy.json`:

- Nominal 255 s (7650 f); fallback 210 s (6300 f); shorter only with
  director approval. Section ranges: S01 12–20 s, S02 15–40 s, S03 20–60 s,
  S04 40–90 s, S05 20–60 s, S06 25–50 s. Bounds are soft, not quotas.
- Apply the fallback chain in order (see `compositions/MODULAR_COMPOSITIONS.md`
  §9): alternate angle → different authentic moment → approved photo /
  natural audio → merge/shorten → redistribute → shorten total + notify
  director. **Never lower a hard gate to meet duration. Never invent a
  moment. Never pad.**
- Transitions consume their allocated budget (M02 0.8 s, M03 1.5 s inside
  their block). 4–10 frame dissolves between scenes; no dip-to-black.
- Integer frames at 30 fps, contiguous starts/ends, no overlaps/gaps.
  One authoritative EDL writer; preserve locked sections; adapt only
  unlocked sections before the T+5 freeze.
- Audio: modular approved score, cut at verified musical phrases, speech
  ducking, gentle ending (music fades ~3.4 s, final card holds 2 s longer,
  fades to black over 1.9 s, audio silent by the last frame). No arbitrary
  time-stretching, no abrupt cuts. **Music is unselected at package time**
  — the score is Claude's mix, not part of this package.
- **Pre-awards mode is separate** (75–90 s, no results even if verified).
  Confirm the screening mode before locking. The 4:15 recap and the
  pre-awards film are NOT interchangeable.

### Step 7 — QA, then AV (fast lane, §4)

Full playback QA of the **actual** duration before screening: no
placeholders, no wrong teams, no unverified results, correct names,
no clipped audio, 1920×1080 / 30 CFR / AAC stereo / 48 kHz, duration as
built, no black/frozen unintended frames. Director approval is required —
do not call an unreviewed file approved. Keep a local master + an
independent copy (USB / second device); Drive upload can continue after
AV-ready.

## 4. The 20-minute fast lane (T = capture of the last essential shot)

From `FAST_LANE_20MIN.md` (stretch goal, not a measured guarantee — no
rehearsal has been run yet; see §7). If the last shot is late, transfer is
slow, or full QA cannot finish, use a truthful approved fallback or delay
screening; **never skip QA**.

| Window | Work |
|---|---|
| T+0–2 | Priority local ingest + verify last clip/photo; simultaneous phone Drive pulls |
| T+2–4 | Select last footage; update finale/award slot; offline manual selection if Gemini is slow |
| T+4–5 | Director freezes the EDL |
| T+5–10 | Render changed segments, concat/mix/export, probe; use pre-rendered fallback if it misses |
| T+10–15 | Full playback QA incl. final audio, team coverage, no placeholders, final director approval |
| T+15–17 | AV playback test, local duplicate |
| T+17–20 | Contingency; any correction needs renewed relevant QA / full playback when required |

**Pre-conditions for the fast lane to be reachable at all:** ≥85% of the
timeline already rendered and reviewed (≥6503 of 7650 frames) before the
last shot; only the remaining changed section(s) rendered after cutoff; no
repeated whole-film re-render; no new 3D generation at the event; no full
frame PNG dumps; one heavy local render at a time. At T+5, unresolved
nonessential media must not block; substitute a truthful fallback.
Essential missing team or event: human decision to delay/shorten, no
fabrication.

## 5. What must be replaced on event day

Everything in this package that is not a verified asset is a placeholder,
a proof, or a proposal. On event day Claude replaces:

| Package element | Replaced by |
|---|---|
| Proof opening card (2 s) | Removed entirely (proof identification only) |
| Blank footage frames (S02 plate) | Real event footage (arrivals, hugs, greetings) |
| Blank winner lower-third plate (S04) | Winner's real name/team, only after the result is confirmed |
| Blank frames in the 3 gallery slots (M05) | Real event photos, fully opaque, 0°, frames 105–149 + hold |
| Blank frames in the 6 wall slots (M06) | Real event photos, fully opaque, rotated to ledger angles, frames 120–209 |
| Flat-gold PIL titles (S01, S06) | Real 3D kinetic type from the frontier pipeline (same confirmed words; scrim treatment stays) |
| (No kinetic text in the S03 plate) | Real 3D kinetic type, timed to the game beats |
| Bokeh beds + held last frames (S02/S03/S05) and the 1 s clean-bokeh loop (S06) | Real event footage; holds/loops are proof-only devices (the endcard hold/loop in §3 of `compositions/MODULAR_COMPOSITIONS.md` is the proper closing hold) |
| PROPOSED library ratings | Claude's re-scores against real footage + director-confirmed labels |
| Silence in all plates/proof | The approved score, mixed locally (music unselected at package time) |

**Never in the final:** unresolved placeholders, synthetic event footage,
archival footage presented as Sunday's, invented reactions, wrong teams or
winners, face swaps, AI reenactments of attendees, private scorecards,
unverified names.

## 6. Private storage locations (large media)

| Media | Local workspace (build machine) | Drive |
|---|---|---|
| M01–M06 MP4s + 8 PNG fallbacks (canonical) | `w252f-sde/assets/` | Folder `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A` |
| `bokeh_base.mp4` + `M05_M06_slots.json` | `w252f-sde/assets/` | Not uploaded (local only) |
| 6 segment plates + cinematic proof | `w252f-sde-proof/segment_plates/`, `w252f-sde-proof/cinematic_proof.mp4` | Proposed: new delivery folder (owner decision — see `DRIVE_UPLOAD_MANIFEST.md`, kept outside the staged tree) |
| 3 endcard files (hold / loop / proof) | `w252f-sde-phase2/M06_ENDCARD_HOLD.mp4`, `M06_ENDCARD_HOLD_LOOP.mp4`, `M06_ENDCARD_PROOF.mp4` | Proposed: same new delivery folder |
| 52 library windows + 52 contact sheets | `w252f-sde-library/windows/` | Proposed: same new delivery folder |
| Event footage (arrives on the day) | Workstation ingest (see §3 Step 2) | Folder `1IsiMbLofDYOiSCPv5ChVlF25DsPzY3kR` (`PHOTOS/`, `VIDEOS/`) |
| Private source index | `w252f-sde-library/SOURCE_INDEX_PRIVATE.md` | **Never uploaded, never committed** |

**Rule:** GitHub holds specs and code only. Drive holds media and private
job state. Never upload attendee faces or audio to AI services without
appropriate permission. Never commit private footage, private media URLs,
or API keys. Do not change Drive sharing. Do not move or delete source
files.

## 7. Open blockers (what this package does NOT solve)

1. **Director label approvals** — all 52 library rows are PENDING; the
   director must confirm labels before any calibration measurement.
2. **Screening mode** — recap (255 s preferred / 210 s fallback) vs
   pre-awards (75–90 s, no results). Confirm before lock; the two modes
   are not interchangeable.
3. **Music** — unselected, rights uncleared, no local file. No plate
   carries audio by design. Six Suno auditions exist
   (`Same Day Edit/preflight/SUNO_MUSIC_AUDITIONS_2026-12-02.md` — read
   from the repo); final score not selected.
4. **Fonts + 3D type pipeline on the event host** — Anton + Poppins
   ExtraBold must be installed; the birthday pipeline (`drive_full.js` +
   Three.js + headless Chromium) must be set up and tested, or hero type
   will not meet the frontier.
5. **Timeline is a draft** — `timeline.json` v2026-12-04-draft; re-map
   block IDs/frame ranges against the locked timeline.
6. **Gemini perception unproven** — smoke test FAIL (503, then truncated
   116-byte invalid JSON). Fix the helper to save the full response
   envelope and re-run the smoke test before relying on it. Manual
   fallback (ffprobe + eye checks) works and is the default.
7. **20-minute fast lane unrehearsed** — no rehearsal on the actual event
   workstation has been run (ingest from both channels, 10 late clips,
   network/Gemini failure, corrupt/duplicate media, late winners/group,
   full 255 s render + AV handoff ≤20 min). The existing 22 synthetic
   tests and 12 s smoke test reported in the master handoff do not
   establish 20-minute readiness. Rehearse Dec 5.
8. **Second-machine portability untested** — the portable contract's
   acceptance (fresh session on a second trusted computer, same two URLs,
   authorized test folder, no copied hidden config) has not been run.
9. **Venue playback untested** — no test on the actual AV machine /
   projector. The PNG fallbacks exist for exactly that failure mode.
10. **Audio never verified by listening** — no window's audio content was
    verified by ear; ffprobe track presence only (plus reused prelude
    Gemini passes for the prelude dialogue lines, with conflicts flagged).
    The closing phrase at 54.0–55.2 s (REF-032) is unverified — two passes
    conflict — and needs an owner ear-check before any captioning.
11. **Coverage gaps in the library** — no real games footage, no real
    fellowship footage, no authentic parol clip under a free licence, no
    same-scene good/bad lighting pair, missing-team and late-footage
    adaptive cases uncovered. These close only with real event-day footage
    or locally shot material.
12. **M01 conform command unrecorded** — the 24→30 fps conform used the
    `fps` filter (frame duplication); the exact command was not recorded.
    No action needed unless M01 is ever re-conformed.

## 8. If something fails on the day

- **A video asset fails on the venue machine:** hold the matching static
  PNG as a still for its block, then move on (see
  `compositions/MODULAR_COMPOSITIONS.md` §8). Never stretch a still to
  fake motion.
- **Gemini / network fails:** cached/manual approved selections, same
  gates. Do not pretend analysis succeeded.
- **A section's footage is missing:** apply the fallback chain (§3 Step 6 /
  `compositions/MODULAR_COMPOSITIONS.md` §9). Merge/omit/shorten with a
  logged reason. Never fake it.
- **A performance team is missing:** do not silently omit or substitute
  another team. Request a human decision; approved truthful shortened
  coverage if appropriate.
- **The deadline slips:** at T+42 (60-minute framing) / T+17 (fast lane)
  if the master is incomplete, render/choose the assembled simplified
  fallback. Safe playback beats a late perfect cut.
- **A render fails mid-way:** renders are resumable — resume, never
  restart from scratch; re-verify hashes and frame counts after resume.
