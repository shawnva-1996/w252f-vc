# Approved record: Paskong Pinoy NDE v5 (event 6 Dec 2026, approved 7 Dec 2026)

**Status:** approved by the owner on 7 Dec 2026 as the baseline for future same-day edits. Personal viewing only (not
for public posting).

## Files

| File | Size | sha256 | Where |
|---|---|---|---|
| 1080p master (`NDE_D2_MASTER_v5.mp4`) | 385,514,277 B | `3ee86a0ea481a91a508a922ec8cc10d1898260e6b224e02e22f8c3aad2681d1a` | Owner's Mac Desktop; owner's OneDrive `W252F/` as "Paskong Pinoy NDE v5 - 1080p master.mp4" |
| 720p phone copy | 114,715,414 B | `36b60856036bdf18e3218b62124f5d3476819f8083df7746a123c67150cf0c00` | `~/SDE/nde_job/`; OneDrive `W252F/` as "Paskong Pinoy NDE v5 - phone 720p.mp4" |

Reproduce it with the timeline [`nde_d2_edl_v5.json`](../Same%20Day%20Edit/engine/music_maps/nde_d2_edl_v5.json),
the shot overrides [`nde_d2_shot_overrides.json`](../Same%20Day%20Edit/engine/music_maps/nde_d2_shot_overrides.json),
the cut list [`d2_cutlist_v2_original.json`](../Same%20Day%20Edit/engine/music_maps/d2_cutlist_v2_original.json) and
`tools/nde_d2.py` at the commit that added this file.

## Technical QA (measured)

- 298.40 s, 8,952 frames, 1920×1080, 30 fps, H.264 High, keyframe every 1.0 s; AAC 48 kHz stereo 256 kbps.
- −16.0 LUFS integrated, −3.7 dBFS peak.
- 0 decode errors; `block_scan.py` 0 groups; `nde_shot_qc.py report` flagged 0.
- The only dark or quiet stretch is the natural ending (the parol dims and the gong decays under the closing title).

## Song

"Iba-ibang Landas, Iisang Pamilya" (Rock Festival, Take 2; Suno), 116.2 BPM. The audio is the owner-approved
screen-recording extract, used **uncut** from the song start (file time 3.664 s; output = file − 3.664 s). Known limits:
it is a 63 kbps extract, not an authorised export, and the generated song includes a garbled N420F line ("…zero eff
ang Singkil"), which is heard but never shown.

## Structure

| Time | Section | Picture |
|---|---|---|
| 0:00–0:24 | Intro | Suntec entrance photo, arrival fast-forward (LED wall, escalators to 606), M07 parol ignition, 3D title "Paskong Pinoy Remix · 6 December 2026" over the G02 capiz parol |
| 0:24–0:55 | Rap verse | Backdrop, decorating, registration, arrivals and greetings, gifts, backstage, the 606 doors |
| 0:55–1:47 | Chorus 1 and worship | Greetings and hugs on the drop (G03 burst), raised hands, band, worship leaders, one split screen |
| 1:47–2:11 | Prayer bridge | Candle, the Word, the pastor praying over people, candlelight singing, the congregation praying. Calm lyrics |
| 2:11–2:31 | W252F · Sisiwit | Card over the red weave, 4 shots (1024×576 source, Lanczos upscale) |
| 2:31–2:39 | Group Hope · Kuratsa Pantomina | Card over the blue weave, 2 shots |
| 2:39–2:45 | Group Faith · Itik-Itik | Card over the yellow and purple weave, 1 shot |
| 2:45–2:58 | Group Love · Dayang Dayang | Card over the orange weave, 3 shots |
| 2:58–3:14 | Chorus interlude | All-teams montage: W252F and Hope, Faith and Love, N420F and crowd (split screens), then the crowd cheering |
| 3:14–3:23 | N420F · Singkil | Card over the green and gold weave (covers the garbled call), 2 shots |
| 3:23–3:50 | Rap build and winner | All-five strip, G01 islands, **M10 "Dayang Dayang · Group Love" with a WINNER label** over G10 gold rain, the winners dancing, an all-performers still, applause with live sound |
| 3:50–4:33 | Final chorus | Dance circle (G03 burst), cheering, raffle and gift lines, birthday cakes, the group photo forming, a split screen |
| 4:33–4:58 | Birit and close | G11 parol fireworks, M06 photo wall, **whole-event group photo** (hero) on the belt, M12 "Iisang Pasko, Iisang Pamilya · 6 December 2026" over G12, natural resolution |

Team screen time follows the song (owner OK): W252F 20.2 s, Hope 8.3 s, Faith 5.7 s, Love 12.9 s, N420F 8.8 s. All
five teams also appear in the interlude montage and the all-five strip.

## Look

Fiesta Pop on a Warm Pasko Gold base. Per-camera normalisation: iPhone HDR tone mapped through the engine's `hdrlut`,
then a saturation trim; Sony gets a light denoise and cooler balance. Then the creative look (colour balance, curve,
saturation 1.14, contrast 1.03, vignette), light temporal grain, and hard cuts. Graphics come from Muse: M07, M10,
M11, M12, G01, G02, G03, G04–G08, G10, G11 and G12 (G09 unused; M08 light washes removed by the owner).

## Owner decision log (6–7 Dec 2026)

- **Song:** D2 approved. The original flow, uncut, replaced the equal-8-bar edit (v2), and unequal team time was
  accepted.
- **Winner:** Group Love · Dayang Dayang (verified by the owner).
- **Cards:** gold M11 cards over each team's colour weave. **Closing:** M12 as delivered. No credits card.
- **v3 review:** blocky glitches and moving light-wash transitions were rejected. Remove the transitions and avoid
  panning shots.
- **v5:** approved, and set as the baseline for future same-day edits.

## Versions (for history)

| Version | What changed | Status |
|---|---|---|
| v1/v2 | Equal 8-bar team blocks on an edited song | Superseded (kept as `NDE_D2_MASTER_v2.mp4`) |
| v3 | Original song flow | Rejected: broken frames, light-wash transitions |
| v4 | Washes removed, 1 s keyframes | Not delivered: 5 broken-frame spots found by `block_scan.py` |
| **v5** | 36 shots replaced (no pans, no broken frames), whole-event hero, all-performers still | **Approved** |
