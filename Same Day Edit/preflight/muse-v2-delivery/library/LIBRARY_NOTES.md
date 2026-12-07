# W252F SDE Visual Intelligence Reference Library — Notes

Assembly date: 5 Dec 2026. Workstream A final assembly. No new paid generation, no API calls, no new windows cut in this step.

## What sources were actually used

- **52 windows** (40 development + 12 held-out), all cut and ffprobe-verified 52/52 PASS before this assembly.
- **Archive — W252F prelude source: 14 windows.** Provenance UNKNOWN except the two verified-real shots (stage dance and closing duo). Low-resolution vertical (512x910, 30 fps) reference only; never final/event footage.
- **Archive — AI-generated celebrant clips: 11 windows.** Single-person festive shots (1280x720, 24 fps), clearly labelled AI-generated, not real event footage, never a stand-in for a real person. Clean slices where QC passed; flagged clips (no clean slice) used only as obstruction examples.
- **Licensed stock (Pexels License): 21 windows.** 18 clips sourced 4 Dec 2026 from Pexels' public CDN, all 1920x1080 H.264, verified with ffprobe and full decode; authors recorded in the stock licence log and in `calibration_filled.csv`. 10 of the 18 stock clips are silent (no audio track) — noted per window.
- **Synthetic-procedural fixtures: 6 windows** (REF-023, REF-028, REF-033, REF-036, REF-039, REF-051). ffmpeg transforms of licensed stock, clearly marked; they prove software behaviour, not editorial competence, and are proposed reject as candidate shots.

## What could NOT be covered

- **No real games footage.** No game, game reaction, team, score or award moment exists in any source. Games slots use silent stock game nights, a silent archive fist-pump that is not a game, or synthetic fixtures.
- **No real fellowship footage.** No candid fellowship, mingling, food-sharing or group interaction. Fellowship slots use posed archive shots, silent stock meals/gifts, AI-generated portraits, or fixtures.
- **No authentic parol clip under a free licence.** No free-licensed parol (Filipino star lantern) video was found on Pexels or Pixabay; the closest Pexels lantern clip could not be downloaded, so it was not included. Ornament detail is generic Christmas baubles/tree lights, not parol. A real parol shot still needs to be captured at the event or shot locally.
- **No same-scene lighting pair.** REF-026 (warm well-exposed dinner) vs REF-046 (dark party, faces lost) are different scenes; no free stock contains the same scene shot well and badly.
- **Missing-team and late-footage adaptive cases uncovered.** Both are workflow states, not shot properties, and no source can demonstrate them (see the adaptive-cases section of the index).
- **No real food/gift/detail footage in the archive itself** — detail slots from the archive are poster graphics only; filmed detail comes from stock.

## Gemini smoke test — FAIL

4 Dec 2026 ~23:30–23:40 SGT, model gemini-2.5-flash via the custom.gemini-1 connector, on the pre-approved prelude test clip only. Attempt 1: upload and file activation worked, then `generateContent` returned HTTP 503 (model overload). Attempt 2: HTTP 200 but a truncated 116-byte invalid-JSON response. Retry bound (max 2) reached; no third attempt. No gemini-2..6 connectors exist on this VM, so the 429-rotation route was unavailable (no 429 was hit). Fallback used for this library: ffprobe verification of all 52 windows + 5-frame contact sheets viewed by a human + 20 individually viewed frames + human-written observations in `observations.json` + reused prelude Gemini passes (pass 1 visual, pass 2/2b audio) as evidence only, with conflicts flagged. Audio content was not verified by listening for any window.

## Perception corrections (planned vs observed)

- **REF-037 — planned camera-obstruction NOT observed.** The window (1.0–5.0 s) is a clean fragment; the face is clear in all five sheet frames, and source spot-checks at t5.8 and t6.3 also show the face clear (an out-of-focus orange balloon passes through the lower foreground but does not cover the face). Recorded as defect_codes `none` in the CSV, with the discrepancy noted in the observations text. The window is usable as a clean example, not as an obstruction example.
- **REF-046 — bad-lighting observed though the plan said none.** The window is severely underexposed (nearly black frames, faces lost). Recorded as `bad-lighting/underexposed` in the CSV; bad lighting has no code in the plan's defect list, so it is recorded as an uncoded observed defect, per the plan's own note that REF-046 is the bad-lighting example vs REF-026.
- **REF-030 — camera-obstruction confirmed, with a timecode caveat.** The obstruction observed in-window is the background crowd. The forehead confetti streak cited in the plan/QC is at t6.0, outside the 0–5 s window (confirmed by a source frame check at t6.0); no confetti crosses the face inside the window. Noted in the observations text.
- **REF-027 — no closed-eye defect claimed.** The contact sheet's first frame suggested closed eyes, but individual frames at window-relative 0.0, 0.1 and 1.0 s all show eyes open — likely a blink at the sheet sample instant.
- Planned-defect windows: 22; confirmed as planned: 21; not observed: 1 (REF-037); new observed defect in a planned-'none' window: 1 (REF-046).

## VM restart during cutting

The runtime restarted mid-cut. Cutting resumed afterwards; one file (REF-031) was found corrupt after the restart, was re-cut, and re-verified PASS. All 52 windows were re-verified with ffprobe after the resume (duration within 0.1 s of plan, H.264, source resolution/fps, audio present/absent as planned) — 52/52 PASS, 0 FAIL — before perception and assembly began.

## Rights summary

- Pexels stock: Pexels License (free use incl. commercial; modification allowed; no endorsement implied; do not sell/redistribute unaltered copies). Authors recorded per file in the stock licence log and in the CSV.
- W252F archive (prelude + celebrant clips): authorized W252F archive, reference only. Prelude provenance UNKNOWN except the two verified-real shots; celebrant clips are AI-generated people, never event footage.
- Synthetic fixtures: no third-party rights beyond the underlying licensed stock they transform; clearly marked, never event footage.
- No historical/archive footage from this library goes into Sunday's final edit.

## Blockers / open items

- **Director labels are all PENDING.** Every row in `calibration_filled.csv` carries director_label PENDING with a PROPOSED accept/review/reject rationale; the director must confirm before any calibration measurement is taken.
- **PROPOSED ratings in the index are not final.** Claude owns final scoring against real footage; these proposals exist so Claude has a starting point and the calibration negatives are explicit.
- **Unverified speech:** the closing phrase at 54.0–55.2 s (REF-032) is unverified — two reused passes conflict — and needs an owner ear-check before any captioning. REF-002 line onset (Whisper ~2.3 s vs Gemini pass 2 ~1.0 s) and REF-038 S10 line onset (starts just before its visual cut) are flagged, not re-verified by listening.
- **No real games/fellowship/parol coverage** (see above) — these gaps can only be closed with real event-day footage or locally shot material.
- **Gemini perception is unproven on this VM** (smoke test FAIL, see above); any future perception pass must first fix the helper to save the full API response envelope and re-run the smoke test.
