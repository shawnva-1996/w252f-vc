# 16 s teaser: Claude A/B technique proofs, round 2 (3 Dec 2026)

**Round 2 (06:15 UTC):** Shawn chose to keep the total at **16.53 s**. The extra time goes into the poster hold, and the date pop moves later so the program list reads clean first. Proof 1 picture is unchanged.

**Status:** review proofs only. **No full master rendered or published.** Waiting for the director's go.
Roles: owner/director decides; **Adrian is the human master editor** and owns the final timeline; Claude made these proofs and layers.

## Proof files (media is not in git)

Full quality: project files `final-teaser-16s/proofs-r2/` (round 1, the 15.0 s version, is kept in `proofs-r1/`). Phone previews (720×1280, CRF 27) in Drive **Director Reviews**: [PROOF1_reveal_AB](https://drive.google.com/file/d/1uStA59eqlyPVz3-AvS7VpIr-rkY3vZJe/view) (`1uStA59eqlyPVz3-AvS7VpIr-rkY3vZJe`) and the round-2 [PROOF2_endcard_AB_r2](https://drive.google.com/file/d/1Ljs2DgLUKQCF2F2dt3PcGjXDb1BKMWZM/view) (`1Ljs2DgLUKQCF2F2dt3PcGjXDb1BKMWZM`). The round-1 15.0 s end card is `15rW9TxqlL73RTvpLlFNuMt_58qbC0eq8`. The 1080p files are over the 10 MB upload limit from the cloud session, so they are only in project files. Each `_AB` file plays the current version (labelled **A · CURRENT**, cyan), then the proposal (**B · PROPOSED**, gold). The `_B_clean` files have no labels, so Adrian can drop them straight into a timeline.

| File | Length | SHA-256 of the project-files copy (first 12) |
|---|---|---|
| `PROOF1_reveal_AB.mp4` | 14.49 s (A 8.20 + B 6.27) | `888499cc1154` |
| `PROOF1_reveal_B_clean.mp4` | 6.27 s | `0382f6c0d42f` |
| `PROOF2_endcard_AB.mp4` | 11.58 s (A 4.80 + B 6.77) | `57e8562ced54` |
| `PROOF2_endcard_B_clean.mp4` | 6.77 s | `728c25452e6f` |
| `proposed_16s_mix.wav` (audio only) | 16.53 s | `adc70fcaea46` |

Output specs, measured with ffprobe: 1080×1920, 30 fps CFR, H.264 High, yuv420p, BT.709 tagged, CRF 17; AAC LC 48 kHz stereo 256 kbps; faststart. Every file decodes with no errors. **Upscaled from 512×910 phone footage, not native 1080p.**

## Proof 1: envelope to live footage

| | Current (A) | Proposed (B) |
|---|---|---|
| First person on screen | 3.7 s | **2.2 s** |
| First spoken word | ~4.4 s | **~2.4 s** |
| "Christmas party na!" ends | 7.9 s | **5.95 s** |
| White-out | ~0.3 s near-white (luma up to 198) | peak luma 171, shorter |

What changed:
1. **Envelope kept, middle sped up.** The seal second is unchanged. The slow smoke section (1.0–3.07 s) runs at 2×, which saves 1.0 s. The firework burst plays at real speed.
2. **Burst sound locked to the picture.** The intro audio skips the same slow middle, so the original burst sound still lands on the burst frame.
3. **Reveal = light hit + 11-frame dissolve + landing push.** Muse V5 light hit (screen, 50%) masks a dissolve from the burst into the duo. The duo then "lands" with a 7%→0 push over 0.73 s, followed by a warm A3 light leak at 35%. There is no dip to black.
4. **The voices come in under the end of the reveal** (J-cut feel): "Mga kapatid!" starts as the sparks clear. Picture and voice stay in sync because both come from the same real take.
5. **One 3D hero moment: "CHRISTMAS / PARTY NA!"** It is the line they actually say, and it is timed to the spoken words. The letters are extruded gold foil (Anton) with a dark-red bevel and real lights, with 16-subframe motion blur, a 0.42 s fly-in with overshoot, idle sway and a 0.28 s whip-away exit. They sit at y 1220–1530, below every face (faces are at y 550–820), with M6 confetti at 42% behind them.

## Proof 2: ending card

| | Current (A) | Proposed (B) |
|---|---|---|
| Stray polaroid template frames | 2 frames (13.50–13.57 s) | **removed** |
| Near-black dip | 0.47 s | **none** |
| Audio drop-out at the cut | 13.30–13.50 s | **bridged** (sparkle SFX starts 0.18 s earlier, plus music ring-out) |
| Readable poster | ~1.0 s, 512 px | **4.9 s** clean poster, from the **941×1671 original JPEG** (program list clean for 1.7 s before the pop) |
| Date/venue on a phone | small, in the poster's green band | **3.1 s pop-out** (lands at 13.9 s): large 3D "6TH DECEMBER 2026" + "SUNTEC RM.606A&B \| 1PM - 5PM" |
| Ending | music stops at 13.3 s | music rings out over ~4 s (convolution tail, held to 13.1 s, then fades to −65 dB by 16.0 s); silent by the last frame |

The date/venue words are **copied exactly from the poster**. No day name, countdown or other wording was invented. The plate covers the poster's own date band and part of "Where tradition meets innovation" for the last 3.1 s. The Program list stays visible.

## Audio: before and after

| | Current teaser | Proposed mix (whole 16.53 s) | Proof 1 B | Proof 2 B |
|---|---|---|---|---|
| Integrated loudness | −8.0 LUFS | **−13.9 LUFS** | −14.6 | −13.5 |
| True peak | **+1.6 dBTP** | **−1.5 dBTP** | −3.7 | −2.9 |
| Loudness range | 5.0 LU | 7.9 LU (includes the fade-out) | | |
| Speech-recognition confidence on the dialogue (Whisper medium, same 9.5 s of speech) | 0.856 | **0.894** | | |

How: the voices come from the **owner's unedited, music-free footage**, aligned to the picture at +4.0412 s. They were cleaned with an 85 Hz high-pass, light FFT denoise (8 dB), −2 dB at 250 Hz, +3 dB presence at 3.2 kHz and 3:1 compression. The music bed under the voices is an MDX-Net stem of the current teaser (the music's own file was not available). It is cut 4 dB, dipped 3 dB at 1.8 kHz, and side-chain ducked 5:1 under every phrase. The result went through a limiter at −1 dBFS, then 2-pass EBU R128 normalisation. **Still to do: listen on an iPhone speaker and a projector.** Measurement is not a substitute for that.

## Length: 16.53 s (director's choice)

Speeding up the envelope saves 1.97 s, and all of it goes to the ending: the poster is on screen from 11.37 s to 16.53 s. The program list reads clean for 1.7 s, then the date/venue pop holds for 3.1 s while the music rings out. Round 1 tested a 15.0 s cut; it is still in `proofs-r1/` for comparison.

## Existing assets used (no new generation, no credits)

Muse V5/V6 library on Drive: V5_light_hit_take2, A3_light_leak, A2_border_shine, M6_confetti_burst. Original poster JPEG. **No new Muse asset is needed for these two moments.** The existing library covered the reveal and the end card.

## Not done, on purpose

- No face swap, no regenerated people, no names on screen, no retouching.
- No running subtitles (V6 rule). Only one 3D hero line, plus the factual date/venue pop.
- No full-length master render and nothing published.
- The "2 days to go" line was left exactly as spoken (see the audit, section 3).

## Rebuilding / editing the layers

Code: `scripts/`. `build_audio.py` (mix), `mdx_separate.py` (music stem), `compose_proposed.py` (V1/V2/V3 compositor), `word.html` + `drive.js` + `hero.json`/`end.json` (Three.js 3D text, headless Chromium with SwiftShader), `encode_proofs.py`. Every effect is a separate layer, with its in/out points, blend mode and gain in [`CURRENT_TEASER_16S_PROPOSED_EDL.csv`](CURRENT_TEASER_16S_PROPOSED_EDL.csv), so Adrian can rebuild it in his NLE, change it or drop any element. On request, the 3D text can also be exported as transparent PNG sequences.

## Handover to Adrian (one page)

- **Source files:** current teaser Drive `1Pmjxdeob_oGnlelcF82Ce2Y2BV7yVEp2`; unedited duo footage Drive `1g1b14z-4IrQeMrDxADA4NXVsx9K_X-fK` (teaser = unedited + 4.041 s); poster Drive `1E4eXfRAQXBx1AaqWUx0LQU1s3hrgkeF5`; Muse assets as in the EDL.
- **Treatment:** follow `CURRENT_TEASER_16S_PROPOSED_EDL.csv` row by row. Use the dialogue from the unedited file, not from the teaser mix.
- **Please check by ear:** (1) the exact words (ASR shows "Mga kapatid! 2 days to go na lang! …"); (2) any distortion or artefacts in the separated music bed; (3) whether the poster sparkle and music ring-out feel right on a phone and on a projector.
- **One question:** would a new Muse asset help? Claude's view is **no**. The existing V5/A3/A2/M6 assets covered both moments.

## Legal / release flags

1. **Music under the duo:** source not identified. Shawn confirmed on 3 Dec 2026 (14:25 SGT) that this teaser is for **personal use only, not commercial distribution**, so rights are not a release blocker. Re-check if that ever changes.
2. "2 days to go" is date-sensitive: true only on Fri 4 Dec 2026.
3. The two people should be named only if the owner confirms who they are.
4. The CITY HARVEST CHURCH backdrop and the N420F & W252F poster are the organisers' own materials. Nothing was altered.
