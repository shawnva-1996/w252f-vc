# W252F-VC Cinematic Documentary — Director's Review Package (DRAFT)

**Date:** 9–10 Dec 2026. **Agent:** Muse (exclusive; Claude unavailable). **Status:** DRAFT for owner approval. **Do NOT render the full video yet.** *(10 Dec update: the Sony creative-shot register landed and is folded into script v2.2 — see below.)*

## What the owner is being asked to approve

1. **Soundtrack selection:** **G2 — OWNER-SELECTED 10 Dec 2026 (Shawn).** G1 remains the alternate. MP3 export still missing — cue map stays provisional until it arrives, then BPM/beat grid get measured and cues re-anchored.
2. **Pastoral quotations:** Q1 (22.00–28.58) + Q2 (210.38–227.42) + Q3 (1045.48–1054.16), total 32.30 s — or swap Q2 for E7 self-worth (474.77–484.01)?
3. **AI cinematic inserts:** G13 (smoke), G14 (five rings), G15 (woven fibres) — previews staged locally; **G16 (crystal) replaced in script v2.2 by real candle footage C0363.MP4 at D01** (Sony register rank 3) and kept only as the D01 fallback; G17 not generated (real footage C0319/C0364 does the job); G18 reuses existing G02/G12. AI symbolic is now 11.0 s (3.7%), real footage ≈ 273 s (91.7%).
4. **Production script:** `PRODUCTION_SCRIPT_V2_DIRECTOR.md` + `.csv` — shot-by-shot v2.2, 37 shots, 0:00–4:57.56.
5. **Motion exceptions:** G14/G15 lateral drift; the ea498f51 group-still pan (owner to approve or reject).

## Package contents (staged under `~/workspace/w252f-vc-work/`)

| File | What it is |
|---|---|
| `PRODUCTION_SCRIPT_V2_DIRECTOR.md` | Shot-by-shot director's script v2.2 (37 shots, A01–I02), Markdown |
| `PRODUCTION_SCRIPT_V2_DIRECTOR.csv` | Same script, CSV (23 columns per shot; rebuilt from the MD table 10 Dec 2026 after a truncated write — verified 37 rows, 297.56 s, 8,927 frames) |
| `cue-map-option-g.json` | **PROVISIONAL** musical cue map for G2 (G1 shape included) — listening estimates, not measured |
| `PASTORAL_QUOTATIONS_VERIFIED.md` | Q1/Q2/Q3 + E7 alternate, verbatim, with Gemini 2nd-opinion transcripts |
| `AI_ASSET_REGISTER_G13-G18.md` | G13–G16 prompts, hashes, QC windows; G16/G17 replacement verdicts; G17/G18 decisions; existing-asset reuse table |
| `REAL_SHOT_SHORTLIST.md` | Real-footage shortlist from the 66 v5 windows (documented, not motion-verified) + **final Sony register §5 (21 ranked shots, all dense-verified)** |
| `REFERENCE_COMPARISON.md` | Frame-by-frame comparison with REF-SDE-001 (prior 8 Dec analysis + this worker's own frame checks) |
| `STORYBOARD.html` | Visual storyboard (insert peak frames + reference study frames + real-footage placeholders) |
| `TECHNICAL_COST_LIMITATIONS.md` | What was checked, cost ($0), limitations, baseline compliance checklist |
| `REVIEW_PACKAGE.md` | This index |
| `MANIFEST.md` | Source manifest: every asset ID, hash and private locator |
| `ai-inserts/` | Raw G13–G16 (1280×720 24 fps 10 s) + `final/` conformed 1920×1080 30 fps + `qc/` 11-timestamp contact sheets + `sha256.txt` + `final/peak_*.jpg` |
| `sony-review/` | Sony-first creative-shot register — **COMPLETE 10 Dec 2026**: `creative-shot-register.md` + `creative-shot-register.csv` (70 rows). 61 of 69 Sony originals reviewed; 21 ranked shots dense-verified; 8 large files unreviewed; C0386 missing. Working files (originals, contact strips, dense strips, scripts, NOTES.md, Gemini cross-check) staged here. |

## What was verified by actually watching/listening (not from filenames)

- **Reference video:** key frames K01, K02, K05, K07, K08, K11, K13 + a 24-frame montage viewed; prior 8 Dec frame-by-frame analysis (177-frame contact pass, 101 verified cut candidates, RMS audio envelope) retrieved and used. Rings-on-thread, ring-drop slow motion, macro two-plane focus, intentional defocus, doors reveal and B&W opening all confirmed in the actual frames. **No smoke-in-glass shot exists in the reference** — G13 is an owner-supplied concept, not a reproduction.
- **AI inserts:** all four clips reviewed on 11-timestamp contact sheets across their full 10 s (not just opening frames). Usable windows measured; flags recorded.
- **Sermon:** Q1/Q2/Q3/E7 read in the word-timed verified transcript AND re-transcribed independently via Gemini from the actual audio. All agree except one "should/shall" ambiguity (flagged).
- **Soundtrack:** NOT verified from audio — the authorized MP3 export does not exist in the connected Drive (see blocker below). The cue map is provisional, from the 9 Dec Suno audio-listen audit.
- **Sony originals:** 61 of 69 downloaded and contact-sheet reviewed; all 21 ranked shots dense-verified at native rate (3–5 fps strips) by the register worker, plus one Gemini video cross-check (C0335). Strongest real creative work in the set: C0335/C0333 rack-focus backdrop reveals, C0363 candle-macro → singer zoom-out, C0357 two-way rack (flame ↔ singer/screen), C0364 keyboard rack, four candle-to-congregation takes (C0361/C0359/C0360/C0362), C0328 tilt-down backdrop reveal (resolves media cd0fc81e). **Corrections from the final pass:** C0355 demoted (contact-sheet read was wrong — dense check caught it); measured Sony bitrate is ~18.4 Mbps, not ~35 Mbps.

## Blockers and open items (owner action needed)

1. **Option G MP3 export missing** — searched the connected Drive thoroughly (title, "instrumental", "Suno", all audio/mpeg modified after 8 Dec 2026): no export exists. The owner must supply the authorized MP3 (or its Drive location) and confirm G2 vs G1 before a measured cue map and any 30-second proof.
2. **Team mapping provisional** — dance-block team identities (F01–F05) are inferred from the vocal-song call times; confirm by viewing before locking team cards.
3. **Media-ID → filename resolution** — no manifest maps the NDE engine's short media IDs to Drive filenames; resolve at conform via the engine clip manifest. **Partially resolved 10 Dec 2026:** media `cd0fc81e` = `C0328.MP4`; media `e94f2fc8` possibly = `C0364.MP4` (unconfirmed). All other IDs remain unresolved.
4. **C0386 missing** — confirmed absent from the inventory; do not assume it holds creative material.
5. **8 large Sony files unreviewed** — C0370/C0347/C0369/C0371 (4–5 min each, most likely to hold further creative takes), C0345/C0344 (6–7 min), C0348/C0349 (the sermon recordings). Review one at a time outside the 4 GB cap.
6. **Owner decisions owed on the Sony register** — the 30 pan-only candidates (strongest: C0352 prayer, C0350/C0353 laying-on-of-hands, C0368 folk dancers, C0354 congregation pan) and G13/G14 (keep generated or cut).

## What happens next (after owner approval)

1. Owner picks: soundtrack (G2/G1), quotations (Q1–Q3 or E7 swap), inserts (incl. G13/G14 keep-or-cut and the 30 pan candidates), motion exceptions.
2. MP3 arrives → measure BPM/beat grid/sections → re-anchor every cue to measured downbeats → cue-map v1.1.
3. Resolve media IDs to Drive originals; verify each window by viewing.
4. Cut the 30-second proof (D01–D04: candle → Q2 → silence) and show the owner.
5. Full assembly only after the proof is approved. NDE v5 master preserved untouched throughout.

## Cost

$0 additional spend. 4 of 6 video generations used for this task (2 in reserve). No Suno, vidIQ, Gemini-billing or paid-model spend. No GitHub push made by this worker (pushes are approval-gated; the parent handles them).
