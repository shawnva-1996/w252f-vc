# W252F SDE — Final Creative Preflight Instructions

**Event:** Paskong Pinoy Remix, Sun 6 Dec 2026, Suntec Room 606A&B
**Date:** 5 Dec 2026 (evening, SGT)
**Companion files (same folder):** `DIRECTOR_APPROVAL_SHEET.md`,
`PREFLIGHT_FINDINGS.md` (defects + fastest fixes — read that first).
**Rule for everything below:** review only. Do not rebuild completed
engineering, do not regenerate existing animations, do not spend paid
credits, do not retry the failed Gemini connector.

## 1. Status snapshot

- **Verified and usable:** M01–M06 finals, 6 segment plates, 30.2 s cinematic
  proof, 3 endcard files, 52 library windows + 52 contact sheets — all
  hash-verified locally (114/114, SHA match). Motion assets on Drive verified.
- **Not director-ready as a drop-in set** (see findings F2, F3): the S06 loop
  seam jumps visibly, and "PHOTO SLOT N" labels appear in S05, S06 and the
  proof. Both are fixed editorially — no re-render (see §2).
- **Not on the remote as readable:** the 27-file package, the engine report
  and the 3:55 rehearsal output could not be verified on branch
  `planning/sde-2026-12-06` (see findings F1, F9). Work from local staging
  until the push lands and the head is re-verified.
- **Still owed before the event:** the 20-minute fast-lane rehearsal, the
  director's 52 labels, the music pick + rights, the screening-mode decision,
  the Drive delivery-folder decision, and the event-host setup (§5).

## 2. Usage rules — the three constraints (non-negotiable)

1. **Endcard: use `M06_ENDCARD_HOLD_LOOP.mp4` (ping-pong) only.** Never use
   the S06 plate's 1 s loop — its seam jumps every second under the final
   title. Never loop the straight 8 s hold (`M06_ENDCARD_HOLD.mp4`, seam
   25.44/255) — it is a one-shot hold only.
2. **Cut S05/S06 only inside their blank-card windows:** S05 ~4.0–8.0 s,
   S06 ~4.3–6.7 s. Keep photos/footage over the label phases. Do not screen
   the full plates or the current proof uncut to the director without
   warning — the proof shows "PHOTO SLOT" labels at 20.8–~21.5 s.
3. **Hold the S04 lower-third** to the end of its segment (it fades out by
   9.5 s as built), and **pick one final-title treatment** — recommended: the
   endcard proof's (mixed sizes + scrim band). Apply the same scrim-band
   treatment to the S01 title, which sits on a bauble with outline-only
   legibility.

**Also:** photos composited into M05/M06 slots must be fully opaque (the
placeholder plates are translucent — bokeh ghosts through during the label
phase). M03b is the weak burst — keep it brief and don't hold on the
near-black beats (S03 2.5 s, S02 9.9 s). S06 and the proof end at full
brightness with no fade to black — plan the fade in the edit. Do not use the
raw AI generations directly (they carry an AAC audio track that would collide
with the score mix) — all finals are verified single-stream video-only.

## 3. Director workflow

1. Label all 52 rows in `DIRECTOR_APPROVAL_SHEET.md` (ACCEPT / REVIEW /
   REJECT, none blank). Proposed: 4 good, 17 borderline, 31 rejected;
   held-out 1 accept / 3 review / 8 reject.
2. Decide the two human-review rows, don't auto-reject: REF-004 (only real
   stage dance) and REF-032 (only real direct-to-camera closing).
3. Confirm the duplicate gate: REF-040 rejected in favour of REF-005.
4. Ear-check before labelling: REF-032 phrase at 54.0–55.2 s (wording
   disputed), REF-002 line onset, REF-038 second-line/cut sync.
5. Strike REF-037 from the obstruction examples (no obstruction observed).
6. **No calibration measurement until every box in the sheet's decision box
   is ticked.** Proposed scores are not measurements and are not labels.
7. Nothing in the library goes into Sunday's final edit — it is reference
   material for calibration only.

## 4. Drive workflow

1. Owner creates/confirms the delivery folder "W252F SDE 2026-12-06 — Muse
   V2 Delivery" (subfolders plates/, endcard/, library/). Do NOT add delivery
   media to the motion-asset folder (canonical for M01–M06 only).
2. Upload the 114 files from `DRIVE_UPLOAD_MANIFEST.md` (249.7 MB: 6 plates,
   proof, 3 endcards, 52 windows, 52 contact sheets). Do NOT upload the
   private source index, raw AI generations, overlay PNGs, or QC frame grabs.
3. Verify after transfer by size + spot hash against the manifest. Do not
   treat an upload as complete until every file is accounted for.
4. Director and Claude access the delivery folder (private, authorized
   storage). Share links go to the director/Claude only — no public links.

## 5. Event-host setup (do before the event)

- Install **Anton + Poppins ExtraBold** on the event host (needed for frontier
  hero type; not installed on the build VM either). Until tested, the honest
  fallback is the flat-gold PIL treatment demonstrated in the proof.
- Set up the Three.js title pipeline (`drive_full.js` + Three.js + headless
  Chromium) on the event host and test it. It is absent everywhere right now
  — frontier 3D type cannot run until this is done.
- For re-render capability: copy the `w252f-sde-phase2/source/` bundle
  (generators + layers + bokeh + slots) and the `w252f-sde/assets/` finals,
  or download the finals from the motion-asset Drive folder and verify
  SHA-256/MD5 per the verified manifest. Never copy hidden config
  (`SOURCE_INDEX_PRIVATE.md` stays out).
- Toolchain: Python 3.12.3 + `pillow==10.2.0 numpy==1.26.4` + ffmpeg/ffprobe
  8.1.2; set `SDE_ASSETS` / `SDE_OVERLAY` / `SDE_PROOF` env vars.
- Use the verified 7.0 s M01 final as-is — its conform command was never
  recorded, so M01 cannot be faithfully re-conformed from the package.

## 6. Rehearsal still owed (do not claim readiness until run)

Run the 20-minute fast-lane rehearsal on the actual event workstation (or the
Mac): ingest from both channels, 10 late clips, failed network/Gemini,
corrupt/duplicate media, late winners/group, full 255 s render + AV handoff
≤20 min. The 22 synthetic tests + 12 s smoke test do not establish
readiness. The 3:55 master is described in docs but its output file was not
found in the repo or the workspace — locate it or re-run it; do not present a
test fixture as finished video. Also test venue playback on the actual AV
machine/projector (PNG fallbacks exist for exactly that failure mode) and the
second-machine portability acceptance (fresh session, same two URLs,
authorized test folder, no copied hidden config).

## 7. Decisions needed from owner / director (checklist)

- [ ] Drive delivery-folder decision + upload authorization (§4).
- [ ] All 52 director labels (§3).
- [ ] Screening mode: recap 255 s preferred / 210 s fallback vs pre-awards
      75–90 s (no results).
- [ ] Music pick + rights (six Suno auditions exist, no final pick).
- [ ] Timeline re-map (`timeline.json` is still a draft).
- [ ] Final-title treatment pick (§2, rule 3).
- [ ] GitHub push of the staged package + preflight files (owner tap —
      approval-gated; verify the head immediately after pushing).
- [ ] Missing-team / late-footage decision rule in writing: never silently
      substitute an unverified team clip; late footage goes only into a
      still-open compatible slot or is rejected, never reopens a locked
      section.

## 8. What NOT to do

- Do not re-render plates, proof or endcard to "fix" F2/F3 — the fixes are
  editorial (usage rules §2).
- Do not retry the failed Gemini connector. Manual fallback is the default;
  reuse Claude's proven Gemini route where perception is needed. Any future
  perception pass must first fix the helper (save the full response envelope)
  and re-run the smoke test.
- Do not copy hidden config, the private source index, or raw AI generations
  to the event host or Drive.
- Do not present synthetic fixtures as real event footage, and do not put any
  library window into Sunday's final edit.
- Do not claim 20-minute readiness, 3:55-master existence, or branch state
  until F1/F9 are closed with evidence in hand.

*Sources: QC_REPORT_CONSOLIDATED.md, DRIVE_UPLOAD_MANIFEST.md, approval
sheet, independent hash/ffprobe verification, frame-by-frame visual review,
Drive read-only checks. Preflight staged locally at
`~/workspace/w252f-sde-preflight/Same Day Edit/preflight/` — push is
approval-gated (owner tap).*
