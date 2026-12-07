# NDE: next Claude Code session handoff (7 Dec 2026)

> **APPROVED 7 Dec 2026: v5 is the owner-approved baseline for future same-day edits.** Start from
> [`../Same Day Edits/README.md`](../Same%20Day%20Edits/README.md). This file is kept as the session history.

**Start here.** Repo `shawnva-1996/w252f-vc`, branch `planning/sde-2026-12-06`. The local clone is
`~/Desktop/Tools/w252f-vc/repo`; pull first. Machine: the owner's MacBook Air M4 (16 GB RAM; disk is tight, about
3 GB free; floor 5 GB).

## Goal

Render the **next-day edit (NDE)**: one 16:9 master, 1920×1080, 30 fps, H.264/AAC, −16 LUFS, on the D2 song.
Personal viewing only. **No spending.** Preserve the screened SDE and all earlier drafts.

## Read in this order

1. `NDE_D2_CLAUDE_HANDOFF_2026-12-06.md`: the director's master work order for D2.
2. `NDE_D2_CUE_SHEET_2026-12-06.md`: measured song structure, team-call audit, owner decisions.
3. `preflight/event_day_2026-12-06/POST_EVENT_V2_HANDOFF.md`: all owner decisions and rules from the event and after.
4. `preflight/MUSE_V2_HANDOFF_2026-12-06.md` and `preflight/MUSE_NDE_AI_VIDEO_HANDOFF_2026-12-06.md`: the M07–M12 and
   G01–G12 specs.
5. `preflight/event_day_2026-12-06/MATERIALS_INDEX.md` and `CLAUDE_RESUME_HERE.md`: the footage inventory and the
   engine/job rules.

## Locked decisions

| Item | Decision |
|---|---|
| Song | D2, "Iba-ibang Landas, Iisang Pamilya" (Rock Festival, Take 2). Audio is the owner-approved screen-recording extract `~/SDE/private/nde/D2_screenrec_audio.m4a` (sha256 `5fe9077c…`), 116.2 BPM, song starts 3.66 s into the file |
| Corrected edit audio (step 1, DONE) | `~/SDE/private/nde/D2_NDE_edit_v1.wav`, 309.25 s (preview `~/Desktop/NDE_D2_corrected_audio_PREVIEW_v1.m4a`). Built by `engine/tools/build_d2_edit_audio.py`. Cut list in `engine/music_maps/d2_cutlist_v1.json`. **The owner must listen and approve it before the timeline is locked** |
| Team blocks (output time) | W252F 131.48–148.03 · Hope 148.03–164.56 · Faith 164.56–181.10 · Love 181.10–197.65 · N420F 197.65–214.21. Each is 32 beats (16.53–16.56 s) |
| Song edits | Interrupting chorus (~182–198 file time) removed. N420F is **music only** (the garbled "zero eff" line and "En! En!" removed; the "Gintong pamaypay…" line kept). **Bridge drums kept.** |
| Look | **B. Fiesta Pop** on a **Warm Pasko Gold** base. Per-camera shot match: iPhone saturation trim; Sony light denoise and cooler balance (starting values in `preflight/event_day_2026-12-06/looks/make_looks.py`) |
| Team colours | W252F red `#C8312B` · Hope blue `#2F5FB3` · Faith yellow `#F2C230` · Love orange `#E8762C` · N420F green `#2E8B57` with gold `#E7B75A` |
| Lyrics | **Style 6, Stacked Type Wall** (mix in 4 or 5 where useful). Team colour in its own block. Chorus words cycle all 5 colours. Intro, verses and worship in gold and white. Prayer bridge in soft white and gold, calm fade. Word timing from `engine/music_maps/d2_iba_ibang_landas_DRAFT.json` (hydrogen lyrics), **re-timed to the edited audio via the cut list**. Renderers: `preflight/event_day_2026-12-06/lyrics/make_kinetic.py` and `make_samples.py` (PIL; ffmpeg here has no fontconfig, so do NOT use drawtext) |
| Team cards | Muse's gold M11 cards **over each team's colour weave** (G04 red · G05 blue · G06 yellow · G07 orange · G08 green/gold), on each block's first downbeat. Equal coverage, cards included |
| Winner | **Group Love · Dayang Dayang** (owner-verified). M10 reveal **plus a "WINNER" label** (Claude adds it) at the "Dayang Dayang!" call. Find the output time via the cut list: file 215.5 maps to about output time 218. Use real award footage (Sony C0373–C0380, 16:21–16:26) |
| Closing | M12 as delivered ("Iisang Pasko, Iisang Pamilya / 6 December 2026"); the owner keeps it. Natural resolution, no fade |
| Hero photo | The strongest verified sustained female belt (about file 287.2–290.2, so about output 294–297). Check on the edited audio |
| AI inserts | Muse G01–G12 per `MUSE_NDE_AI_VIDEO_HANDOFF`. **Never over the prayer bridge.** No generated people |

## Muse assets (all delivered and QC'd from proofs, 7 Dec)

- **Drive folder:** `1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A` (the same folder as M01–M06). Download with
  `rclone copy sde-gdrive: <dest> --drive-root-folder-id 1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A --include "G*.mp4" --include "M0[7-9]*" --include "M1[0-2]*"`
  (about 650 MB; check disk first).
- **Proofs** are already in `~/SDE/nde_assets/proofs/`; the contact sheet is `sheet.png`.
- **QC notes:**
  - M11 cards are gold (team colour comes from the weave behind them).
  - M09 is a style sample using old C2 words (superseded by stacked lyrics).
  - M10 needs the WINNER label.
  - M12 carries the old title (accepted).

## Next steps

1. **Wait for the owner's OK on the corrected audio.** Fix any join they flag: re-run `build_d2_edit_audio.py` with
   adjusted bar choices.
2. **Build the NDE timeline.** Use a **separate NDE job or folder**; never overwrite `~/SDE/job/edl.json` history
   without a checkpoint (`sde checkpoint`). The engine's S01–S06 layout is C2-specific, so the recommended route is a
   dedicated D2 conform script (EDL JSON, then ffmpeg segment renders), reusing the engine's
   `render.video_filter`/`hdrlut` for HDR sources and the existing selections and approvals. Shot order follows the
   event:
   1. arrival fast-forward (`c1b6980b`) and entrance photo;
   2. welcome and registration;
   3. worship;
   4. sermon and **candlelight (Sony C0350–C0364; the pastor is solemn; `job/solemn.json`)**;
   5. five team blocks (fair: 4 approved shots each, from `review/fair_s04.csv`; Sisiwit `f98fc617` upscaled
      lanczos and grade-matched);
   6. winner;
   7. gifts and birthdays;
   8. celebration;
   9. hero group photo;
   10. closing.

   Owner rules: no empty-chair shots, no repeats or look-alike neighbours, pastor only in calm sections, Fiesta Pop
   split screens allowed in festive sections only.
3. **Render a 30 s test** (the showcase: two team blocks with cards, weave, stacked coloured lyrics and grade). Send it
   to the owner for approval.
4. **Full render**, then automated QA (duration, black frames, loudness −16 LUFS, audio sync), then the owner's full
   playback. Commit the verified results.

## Rules

- One writer.
- No `rm` with wildcards; delete exact files only, with a reason.
- The watcher stays STOPPED unless needed.
- Disk floor 5 GB.
- Gemini allowed (flash models; Pro models are free-tier 429).
- Never drive the Chrome that runs VizPresenter.
- **Archive:** 69 of 70 Sony originals are verified on Drive. C0386 is blocked by a 15 GiB quota (the rclone
  `sde-gdrive` account is full). **Do NOT delete from the camera or the Mac** until the owner resolves C0386.

## 7 Dec 01:20: steps 2–4 done (draft, awaiting owner)

- Owner approved the D2 song/corrected audio.
- **Timeline + renderer:** `engine/tools/nde_d2.py` (run with `~/SDE/venv/bin/python`; `edl` prints the timeline, `render [--from --to] --out`). EDL copy: `engine/music_maps/nde_d2_edl_v1.json`. Work folder `~/SDE/nde_job` (live SDE job read-only). Muse assets in `~/SDE/nde_assets/muse`.
- **Test:** `~/Desktop/NDE_TEST_showcase_v1.mp4` (+ `_720p`), W252F + Hope, 33.1 s. Awaiting owner OK.
- **Master draft:** `~/Desktop/NDE_D2_MASTER_v2.mp4`, 309.23 s, 9277 frames, 1080p30 H.264/AAC, −16.0 LUFS, peak −4.0 dBFS, no black/silence except the natural end (dark parol + gong decay). Blocks 497/496/496/497/496 frames (32 beats each).
- **Open items for the owner:** (1) no clip clearly shows the Group Love winner being announced: winner = M10 + WINNER over G10, then Love's own dance footage, then the 16:49 all-performers stage photo (`0d69b757`); (2) ear-check output ~170.6 s: Faith's 3rd bar and Love's call share one source beat (cut list), so a "Da-" fragment may be audible; (3) stacked lyrics sometimes cross faces (frontier standard item 6 not yet enforced); (4) G09 gongs unused; (5) full owner playback.
- Disk: ~2.2 GB free (below the 5 GB floor). Deleted only regenerable files: `job/out/bed.wav`, `nat.wav`, `video_only.mp4` (assemble intermediates of the preserved 21:41 draft) and my unshown NDE master v1.

## 7 Dec ~01:45: owner switched to the ORIGINAL song flow (no audio cuts)

- Owner: "U could have kept the original flow" → "unequal screen time is ok". The equal-8-bar edit (v2 master, `~/Desktop/NDE_D2_MASTER_v2.mp4`) is kept as the alternative only.
- Audio: `~/SDE/private/nde/D2_NDE_orig_v1.wav` = the approved extract from the song start (file 3.664 s), 298.40 s, nothing removed. Map: `engine/music_maps/d2_cutlist_v2_original.json` (output = file − 3.664). `nde_d2.py` now points at v2; v1 constants are noted in comments.
- Team blocks run from each team's sung call to the next call: W252F 20.2 s, Hope 8.3, Faith 5.7, Love 12.9, N420F 8.8. Card bar on each call's downbeat (N420F's card covers the garbled "…zero eff" call; garbled line and "En! En!" are not shown as lyrics). The chorus interruption (file 182.2–198.3) is an all-teams montage: W252F|Hope, Faith|Love, N420F|crowd splits, then crowd cheering.
- **Master v3:** `~/Desktop/NDE_D2_MASTER_v3_original_flow.mp4`, 298.40 s, 8952 frames, −16.0 LUFS, peak −3.7 dBFS, natural end. Showcase preview: `~/Desktop/NDE_v3_showcase_preview_720p.mp4`. EDL: `engine/music_maps/nde_d2_edl_v3_original_flow.json`.
- Still open: owner full playback; no announcement clip of the winner found (M10 + WINNER, then Love footage, then the all-performers stage photo); lyrics can cross faces; G09 unused.

## 7 Dec ~09:45: v5 (owner review of v3: glitches + transitions)

- **Glitch root cause:** the event-day working copies in `~/SDE/job/originals` (camera loop, `hevc_videotoolbox` 6 Mbps) contain broken, blocky frames during camera moves (first seen at 2:10.9, C0362). Decoders report no error; the damage is baked in. **Never trust these copies on moving shots.**
- Owner: remove the M08 light-wash transitions (hard cuts now) and **avoid panning shots**.
- `engine/tools/nde_shot_qc.py` measures every footage shot (pan = phase-correlation px/frame@1920, limit 6; blockiness on a 16/32 px grid, limit 1.30), decoding each clip from frame 0 (an `-ss` decode shifted times by ~0.4 s). `solve` picks the nearest steady, clean window in the same clip, else listed same-moment alternatives, never reusing a window; `BAN` holds by-eye exclusions (empty chairs, blur, look-alikes). Result: `engine/music_maps/nde_d2_shot_overrides.json` (36 shots), applied by `nde_d2.py`.
- Hero on the birit is now the whole-event group photo video `a8752e93` (the old still `d17ff2e7` was mostly W252F). "Pero bawat grupo" uses the all-performers still `ea498f51`.
- **Master v5:** `~/Desktop/NDE_D2_MASTER_v5.mp4`, 298.40 s, 8952 frames, −16.0 LUFS, peak −3.7, 0 decode errors, `block_scan.py` 0 hits, keyframe every 1 s. Preview: `~/Desktop/NDE_v5_showcase_preview_720p.mp4`. EDL: `engine/music_maps/nde_d2_edl_v5.json`.
- Resources: heavy jobs run niced under `tools/watchdog.sh` (stops the job below 25% free memory); x264 at 4 threads. On 7 Dec the Mac ran out of memory with ChatGPT, VS Code, Firefox, Claude, 2 Chromes and Muse open; the owner had them closed.
- Superseded files the owner may delete: `~/Desktop/NDE_D2_MASTER_v3_original_flow.mp4` and `NDE_v3_showcase_preview_720p.mp4` (glitches + washes), `NDE_D2_MASTER_v2.mp4` (equal-blocks alternative).
