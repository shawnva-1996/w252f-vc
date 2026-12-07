# W252F SDE — Final Creative Preflight Findings

**Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Date:** 5 Dec 2026 (evening, SGT)
**Scope:** SDE engine + Muse V2 delivery. Review only — nothing rebuilt, nothing
regenerated, $0 spent, no Gemini retried.
**Status: NOT director-ready as a drop-in set. Usable with the constraints in
§2.** The plates, proof and endcard are presentable; two flagship QC claims a
director would rely on are wrong (see F2, F3).

## 1. Verified OK (brief — the rest of this file is defects only)

- **Media: 114/114 files present, sizes identical, SHA-256 match, zero
  mismatches.** All 6 plates, the 30.2 s cinematic proof, the 3 endcard files,
  all 52 library windows and all 52 contact sheets check out against
  `DRIVE_UPLOAD_MANIFEST.md` (249,747,861 bytes). ffprobe passes on all 10
  videos (1920×1080, 30 fps, durations exact). REF-005 and REF-040 are
  byte-identical duplicates in the manifest itself — a manifest-level
  duplicate, not a verification failure.
- **Motion assets on Drive confirmed:** the motion-asset Drive folder holds
  all 8 MP4s + 8 PNGs (M01–M06), IDs match the manifest.
- **Plates/proof/endcard:** S01–S04 pass by eye; the ping-pong endcard loop is
  genuinely seamless (0.30/255); the endcard proof's title is legible and its
  soft fade-to-black works.
- **Director approval sheet built:** `DIRECTOR_APPROVAL_SHEET.md` — 4 good /
  17 borderline / 31 rejected; held-out set 1 accept / 3 review / 8 reject.
  All 52 director labels still PENDING.

## 2. Remaining actionable defects (fastest fix each)

### F1 — HIGH — SDE package + engine report not verifiable on the remote
The branch `planning/sde-2026-12-06` as readable through the GitHub tools
resolves to main's content (head `43ba4c13`, 3 Dec). `Same Day Edit/engine/`,
`Same Day Edit/preflight/` and the 27-file package are absent from every
listing; commit `0f5a0205` does not appear in branch history, and the
path-filtered history for `Same Day Edit/engine/READINESS_REPORT.md` is
empty. One workstream reported the opposite (branch head `184d3df4`, report
present), but none of its claims could be reproduced on direct re-check, so
they are **not treated as verified**. The 27-file package exists only in local
staging (`~/workspace/w252f-sde-push/`).
**Fastest fix:** push the staged package to the branch from local staging
(owner tap, approval-gated) and re-verify the head immediately after. Do not
assume the branch holds it. Re-check the head at the moment the preflight
consumes it — the branch was reported as actively moving.

### F2 — HIGH — S06 plate FAILS: the 1 s loop seam visibly jumps
Frame-accurate measurement: f269→f270 = 17.18/255 mean abs diff (normal
single-frame step 2.65); the whole bokeh field teleports at every 1 s boundary
(9, 10, 11, 12, 13 s) under the final title. The QC report's "seam invisible"
claim is wrong — it compared 8.97 s vs 9.03 s, but `-ss 8.97` rounds up to
frame 270, so it compared two post-boundary frames.
**Fastest fix:** never use the S06 plate's 1 s loop as the endcard. Use
`M06_ENDCARD_HOLD_LOOP.mp4` (ping-pong, verified seamless). No re-render
needed — editorial rule only.

### F3 — HIGH — "PHOTO SLOT N" placeholder labels visible in plates and proof
Labels are on screen in S05 (0–~3.5 s), S06 (0–~4.3 s **and** ~6.7–8.0 s),
and the director-facing proof (20.8–~21.5 s, large yellow text). This falsifies
the QC report's "Only texts in the whole deliverable: the two confirmed
titles and the proof's opening card" — the QC eye-check only sampled settled
frames (4.5/5.5 s) and never saw the label phases.
**Fastest fix:** cut S05/S06 only inside their blank-card windows (S05
~4.0–8.0 s; S06 ~4.3–6.7 s); keep photos/footage over the label phases. Do not
screen the full plates or the current proof uncut to the director without
warning. No re-render needed — editorial cut only.

### F4 — MEDIUM — S04 lower-third fades out by 9.5 s
At 9.5 s the lower-third is a ghost outline only (fill and gold border gone).
A winner name placed on it would vanish ~0.5 s before the segment ends.
**Fastest fix:** hold the lower-third to the end of the segment, or time the
name reveal earlier and accept the early vanish.

### F5 — MEDIUM — Final-title treatment is inconsistent
Endcard proof: mixed sizes ("being together." much larger than line 1) plus a
visible scrim band. S06 plate: uniform-size lines, no scrim.
**Fastest fix:** pick one treatment and use it everywhere. Recommended: the
endcard proof's (with scrim) — the scrim also mitigates F7.

### F6 — MEDIUM — M03b is the weak burst; near-black beats
M03b's ring pulse is thin and dim (low-contrast gold lines on near-black) next
to the bold M03a/M03c; on a bright venue projector it may read as near-empty
dark frames. Near-black beats at S03 2.5 s (M03a tail) and S02 9.9 s (plate
ends on ~0.5 s near-black).
**Fastest fix:** don't hold on those beats; keep M03b brief. Editorial only.

### F7 — MEDIUM — S01 title sits on a bauble, no scrim
A large gold bauble sits directly behind "PINOY" at 11.0 s. The title is
legible via its dark outline only — no scrim band is visible in the S01 plate.
**Fastest fix:** apply the endcard proof's scrim-band treatment to the S01
title (see F5).

### F8 — HIGH (owner decision) — Delivery Drive folder does not exist
Nothing from the 114-file manifest has been uploaded. The motion-asset folder
is canonical for M01–M06 only — do not add delivery media there. The proposed
new folder "W252F SDE 2026-12-06 — Muse V2 Delivery" (plates/, endcard/,
library/) needs the owner's decision.
**Fastest fix:** owner creates/confirms the folder and authorizes the upload;
verify after transfer by size + spot hash against the manifest. Do NOT upload
the private source index, raw AI generations (they carry an AAC audio track),
overlay PNGs (regenerable), or QC frame grabs (regenerable).

### F9 — HIGH — 3:55 engine rehearsal output is missing; 20-min fast lane unrun
No rehearsal media file exists in the repo or the workspace. The rehearsal
scripts exist (`Same Day Edit/engine/rehearsal/` per one report — not verified
on the remote, see F1), but no output is committed, and the docs consistently
describe the rehearsal as still outstanding ("do not confuse documentation
with completed production"). The 20-minute fast-lane rehearsal on the actual
workstation was never run; the 22 synthetic tests + 12 s smoke test are
prior-repo claims, not re-verified here. The 30.2 s cinematic proof IS
verified locally (SHA `b983c931…`, 30.200 s).
**Fastest fix:** run the rehearsal on the actual event workstation (or the
Mac) before the event — ingest from both channels, 10 late clips, failed
network/Gemini, corrupt/duplicate media, late winners/group, full 255 s
render + AV handoff ≤20 min. If it cannot run, do not claim 20-minute
readiness. The engine READINESS_REPORT.md itself could not be verified on the
remote (see F1); treat any 3:55-master claim as unconfirmed until the report
and the output are both in hand.

### F10 — MEDIUM — All 52 director labels PENDING
No calibration measurement may be taken until every row is labelled. Two rows
need human judgement, not auto-rejection: REF-004 (only real stage dance) and
REF-032 (only real direct-to-camera closing; its 54.0–55.2 s phrase needs an
owner ear-check before any captioning — two earlier passes disagree on the
wording). REF-040 is a duplicate of REF-005 (duplicate gate). REF-037 must be
struck from the obstruction examples (no obstruction observed).
**Fastest fix:** director labels via `DIRECTOR_APPROVAL_SHEET.md` (decision
box lists exactly what must be ticked). Ear-checks: REF-032 phrase, REF-002
line onset, REF-038 second-line/cut sync.

### F11 — MEDIUM — Music, screening mode, timeline undecided
Music unselected, rights uncleared (six Suno auditions exist, no final pick).
Screening mode undecided: recap 255 s preferred / 210 s fallback vs
pre-awards 75–90 s (no results). `timeline.json` is still a draft
(v2026-12-04-draft). S06 plate and the proof both end at full brightness with
no fade to black — plan the fade in the edit.
**Fastest fix:** owner/director decisions before lock; re-map the timeline.

### F12 — MEDIUM — Fresh-machine portability fails
The staged package alone (26 files, 396,589 bytes) contains specs + code only
— it does not re-render or run on a fresh machine. Missing: all media
(`bokeh_base.mp4`, `M05_M06_slots.json`, 14 layers, 8 finals + 8 PNGs, raw AI
files, 52 windows + sheets, 6 plates, proof, 3 endcards); Anton + Poppins
ExtraBold fonts (not installed on this VM either — `fc-list` finds neither);
the entire Three.js title pipeline (no `drive_full.js`, no Three.js file, no
HTML entry point, no Chromium/Chrome binary on this VM). The staged scripts
use Noto/DejaVu, so they don't need Anton/Poppins — frontier hero type does.
**Fastest fix:** on the event host, install the two font files and set up
`drive_full.js` + Three.js + headless Chromium and test it; until then the
honest fallback is the flat-gold PIL treatment demonstrated in the proof.
For re-render capability, copy the `w252f-sde-phase2/source/` bundle
(generators + layers + bokeh + slots) and the `w252f-sde/assets/` finals, or
download the finals from the motion-asset Drive folder and verify SHA-256/MD5
per the verified manifest. Fresh machine also needs Python 3.12.3 +
`pillow==10.2.0 numpy==1.26.4` + ffmpeg/ffprobe 8.1.2, and the `SDE_ASSETS` /
`SDE_OVERLAY` / `SDE_PROOF` env vars set. Never copy hidden config
(`SOURCE_INDEX_PRIVATE.md` stays out).

### F13 — LOW — M01 conform command unrecorded
M01 cannot be faithfully re-conformed from the package alone (24→30 fps
method undecided). **Fastest fix:** use the verified 7.0 s final as-is; no
action unless M01 is ever re-conformed.

### F14 — LOW — Calibration gaps that cannot close before the event
No real games footage, no real fellowship footage, no authentic parol clip
under a free licence. No fix before the event — capture real footage at the
event for future calibration. One gap is closable for $0: the same-scene
good/bad lighting pair can be built as a fixture by applying a procedural
underexposure transform (ffmpeg) to the clean REF-026 (or REF-006) source
stock clip — the exact method already used for the REF-036 and REF-051
fixtures. Label it a fixture (it proves scoring behaviour, not editorial
competence). Missing-team / late-footage cases are workflow states, not shot
properties — they close procedurally via a written director decision rule
(never silently substitute an unverified team clip; late footage goes only
into a still-open compatible slot or is rejected, never reopens a locked
section) plus rehearsing both branches in the fast-lane rehearsal (see F9).

### F15 — LOW — Gemini perception unproven
Muse's smoke test failed 4 Dec (HTTP 503, then a truncated 116-byte JSON
response; model `gemini-2.5-flash` via custom.gemini-1). Claude's live Gemini
test succeeded per the handoff, but that was not re-verified in this
preflight. **Fastest fix:** manual fallback is the default; reuse Claude's
proven route where perception is needed; do not repeatedly attempt the failed
connector. Any future perception pass must first fix the helper (save the full
response envelope) and re-run the smoke test.

## 3. What the director must NOT rely on

- The QC report's "no placeholder text" claim (falsified by F3) and "S06 seam
  invisible" claim (falsified by F2). Both came from sampling settled
  frames / timestamp-rounded probes.
- Any 3:55-master or 20-minute-readiness claim until F9 is closed.
- The branch holding the package or the engine report until F1 is closed.
- Proposed scores as labels — they are a starting point only (see F10).
- The S06 plate's 1 s loop as an endcard (see F2); the straight 8 s hold as a
  loop (seam 25.44/255 — use the ping-pong loop for looping holds).

*Sources: QC_REPORT_CONSOLIDATED.md (baseline), DRIVE_UPLOAD_MANIFEST.md,
REFERENCE_LIBRARY_INDEX.md / calibration_filled.csv, independent hash + ffprobe
verification (114/114), frame-by-frame visual review (~55 frames + full-res
crops), Drive read-only checks. Workstream reports: A (branch/repo — claims
not reproduced, see F1), B (media + Drive), C (visual), D (approval sheet +
gaps + portability).*
